"""Atomic material-upgrade & M2TW `.texture` auto-exporter driven strictly by SHA-256."""

from __future__ import annotations

import math
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect

_NORMAL_REL_TYPES = ("uses_normal", "uses_att_normal", "uses_mount_normal")
_DIFFUSE_REL_TYPES = ("uses_diffuse", "uses_att_diffuse", "uses_mount_diffuse")


def _require_pil_filters():
    from PIL import Image, ImageEnhance, ImageFilter

    return Image, ImageEnhance, ImageFilter


def upgrade_diffuse_image(
    img: Any,
    *,
    target_size: int | None = None,
    sharpen_amount: float = 1.25,
    contrast_boost: float = 1.08,
) -> Any:
    """Enhance diffuse texture detail and contrast while preserving original alpha channel."""
    Image, ImageEnhance, ImageFilter = _require_pil_filters()
    rgba = img.convert("RGBA")
    r, g, b, a = rgba.split()
    rgb = Image.merge("RGB", (r, g, b))

    if target_size and target_size > 0 and (rgb.width != target_size or rgb.height != target_size):
        rgb = rgb.resize((target_size, target_size), Image.Resampling.LANCZOS)
        a = a.resize((target_size, target_size), Image.Resampling.LANCZOS)

    if sharpen_amount > 0:
        rgb = rgb.filter(ImageFilter.DETAIL)
        pct = max(40, min(250, int(round(sharpen_amount * 100))))
        rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.2, percent=pct, threshold=2))
    if contrast_boost and contrast_boost != 1.0:
        rgb = ImageEnhance.Contrast(rgb).enhance(contrast_boost)

    rr, gg, bb = rgb.split()
    return Image.merge("RGBA", (rr, gg, bb, a))


def upgrade_normal_image(
    img: Any,
    *,
    target_size: int | None = None,
    normal_strength: float = 1.35,
    specular_boost: float = 1.35,
) -> Any:
    """Enhance normal-map slope & specular alpha while re-normalizing RGB unit vectors."""
    Image, _, _ = _require_pil_filters()
    rgba = img.convert("RGBA")
    r, g, b, a = rgba.split()
    rgb = Image.merge("RGB", (r, g, b))

    if target_size and target_size > 0 and (rgb.width != target_size or rgb.height != target_size):
        rgb = rgb.resize((target_size, target_size), Image.Resampling.LANCZOS)
        a = a.resize((target_size, target_size), Image.Resampling.LANCZOS)

    # Boost normal XY slope and re-normalize unit vector (nx, ny, nz)
    if normal_strength != 1.0 or (target_size and target_size > 0):
        px = list(rgb.getdata())
        out_px: list[tuple[int, int, int]] = []
        for rv, gv, bv in px:
            nx = ((rv / 255.0) * 2.0 - 1.0) * normal_strength
            ny = ((gv / 255.0) * 2.0 - 1.0) * normal_strength
            nz = max(0.05, (bv / 255.0) * 2.0 - 1.0)
            mag = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
            nx /= mag
            ny /= mag
            nz /= mag
            out_px.append((
                max(0, min(255, int(round((nx * 0.5 + 0.5) * 255.0)))),
                max(0, min(255, int(round((ny * 0.5 + 0.5) * 255.0)))),
                max(0, min(255, int(round((nz * 0.5 + 0.5) * 255.0)))),
            ))
        rgb = Image.new("RGB", rgb.size)
        rgb.putdata(out_px)

    if specular_boost and specular_boost != 1.0:
        a = a.point(lambda v: max(0, min(255, int(round(v * specular_boost)))))

    rr, gg, bb = rgb.split()
    return Image.merge("RGBA", (rr, gg, bb, a))


def collect_texture_targets(
    config: FactoryConfig,
    *,
    scope: str = "unit_relations",
    mod_id: str = "vanilla@m2tw",
) -> list[dict[str, Any]]:
    """Collect unique SHA-256 `.texture` targets and their export paths strictly from DB SHA edges."""
    conn = connect(config=config)
    try:
        if scope == "unit_relations":
            rows = conn.execute(
                """
                SELECT r.child_sha256, r.relation_type, f.rel_path
                FROM asset_relations r
                JOIN files f ON f.sha256 = r.child_sha256
                WHERE f.mod_id = ?
                  AND r.relation_type IN (?, ?, ?, ?, ?, ?)
                  AND LOWER(f.rel_path) LIKE '%.texture'
                ORDER BY r.child_sha256, f.rel_path
                """,
                (mod_id, *_DIFFUSE_REL_TYPES, *_NORMAL_REL_TYPES),
            ).fetchall()
        elif scope == "all_vanilla":
            rows = conn.execute(
                """
                SELECT f.sha256,
                       CASE
                         WHEN LOWER(f.rel_path) LIKE '%norm%' OR LOWER(f.rel_path) LIKE '%_n.%'
                         THEN 'uses_normal'
                         ELSE 'uses_diffuse'
                       END AS rel_type,
                       f.rel_path
                FROM files f
                WHERE f.mod_id = ?
                  AND LOWER(f.rel_path) LIKE '%.texture'
                ORDER BY f.sha256, f.rel_path
                """,
                (mod_id,),
            ).fetchall()
        else:
            raise ValueError(f"Unsupported scope: {scope!r}; expected 'unit_relations' or 'all_vanilla'")
    finally:
        conn.close()

    by_sha: dict[str, dict[str, Any]] = {}
    for sha, rel_type, rel_path in rows:
        entry = by_sha.get(sha)
        if entry is None:
            entry = {
                "sha256": sha,
                "is_normal": rel_type in _NORMAL_REL_TYPES,
                "rel_paths": [],
            }
            by_sha[sha] = entry
        elif rel_type in _NORMAL_REL_TYPES:
            entry["is_normal"] = True
        norm_rp = rel_path.replace("\\", "/")
        if norm_rp not in entry["rel_paths"]:
            entry["rel_paths"].append(norm_rp)
    return list(by_sha.values())


def _process_single_blob(
    vault_root: Path,
    target: dict[str, Any],
    *,
    out_dir: Path,
    target_size: int | None,
    sharpen_amount: float,
    contrast_boost: float,
    normal_strength: float,
    specular_boost: float,
    dry_run: bool,
) -> dict[str, Any]:
    sha = target["sha256"]
    blob_path = object_path(vault_root, sha)
    raw = blob_path.read_bytes()
    img, hdr = decode_texture_bytes(raw)
    if target["is_normal"]:
        upgraded = upgrade_normal_image(
            img,
            target_size=target_size,
            normal_strength=normal_strength,
            specular_boost=specular_boost,
        )
    else:
        upgraded = upgrade_diffuse_image(
            img,
            target_size=target_size,
            sharpen_amount=sharpen_amount,
            contrast_boost=contrast_boost,
        )
    out_bytes = encode_image_to_m2tw_texture(upgraded, header_48=hdr)
    written_files = 0
    if not dry_run:
        for rp in target["rel_paths"]:
            dst = out_dir / rp
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(out_bytes)
            written_files += 1
    return {
        "sha256": sha,
        "is_normal": target["is_normal"],
        "src_size": f"{img.width}x{img.height}",
        "dst_size": f"{upgraded.width}x{upgraded.height}",
        "out_bytes": len(out_bytes),
        "written_files": written_files,
    }


def export_upgraded_textures(
    config: FactoryConfig,
    out_dir: Path | str,
    *,
    scope: str = "unit_relations",
    mod_id: str = "vanilla@m2tw",
    target_size: int | None = None,
    sharpen_amount: float = 1.25,
    contrast_boost: float = 1.08,
    normal_strength: float = 1.35,
    specular_boost: float = 1.35,
    limit: int | None = None,
    workers: int = 1,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Upgrade and export `.texture` blobs from CAS vault by SHA-256 with timing estimates."""
    all_targets = collect_texture_targets(config, scope=scope, mod_id=mod_id)
    total_unique_blobs = len(all_targets)
    total_rel_paths = sum(len(t["rel_paths"]) for t in all_targets)
    selected = all_targets[:limit] if (limit is not None and limit > 0) else all_targets

    out_root = Path(out_dir)
    objects_root = config.media_vault / "objects"
    t0 = time.perf_counter()
    results: list[dict[str, Any]] = []
    if workers > 1 and len(selected) > 1:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futs = [
                pool.submit(
                    _process_single_blob,
                    objects_root,
                    t,
                    out_dir=out_root,
                    target_size=target_size,
                    sharpen_amount=sharpen_amount,
                    contrast_boost=contrast_boost,
                    normal_strength=normal_strength,
                    specular_boost=specular_boost,
                    dry_run=dry_run,
                )
                for t in selected
            ]
            for f in futs:
                results.append(f.result())
    else:
        for t in selected:
            results.append(
                _process_single_blob(
                    objects_root,
                    t,
                    out_dir=out_root,
                    target_size=target_size,
                    sharpen_amount=sharpen_amount,
                    contrast_boost=contrast_boost,
                    normal_strength=normal_strength,
                    specular_boost=specular_boost,
                    dry_run=dry_run,
                )
            )
    elapsed = max(1e-6, time.perf_counter() - t0)
    processed = len(results)
    avg_ms = (elapsed / processed * 1000.0) if processed else 0.0
    est_scope_sec = (avg_ms / 1000.0) * total_unique_blobs if processed else 0.0
    est_all_vanilla_sec = (avg_ms / 1000.0) * 5516 if processed else 0.0

    return {
        "scope": scope,
        "mod_id": mod_id,
        "out_dir": str(out_root),
        "target_size": target_size,
        "workers": workers,
        "dry_run": dry_run,
        "total_unique_blobs_in_scope": total_unique_blobs,
        "total_rel_paths_in_scope": total_rel_paths,
        "processed_blobs": processed,
        "written_files": sum(r["written_files"] for r in results),
        "total_output_bytes": sum(r["out_bytes"] for r in results),
        "elapsed_sec": round(elapsed, 3),
        "avg_ms_per_blob": round(avg_ms, 2),
        "estimated_scope_sec": round(est_scope_sec, 1),
        "estimated_all_vanilla_5516_blobs_sec": round(est_all_vanilla_sec, 1),
    }
