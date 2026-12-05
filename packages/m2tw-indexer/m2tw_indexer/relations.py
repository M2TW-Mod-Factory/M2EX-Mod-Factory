"""Pure SHA-256 asset relation graph builder for ``asset_relations``."""

from __future__ import annotations

import json
import re
import sqlite3
from typing import Any

from m2tw_core.config import FactoryConfig
from m2tw_indexer.voice_semantics import normalize_vocal_key

TIER_RANK = {"vanilla": 0, "official_dlc": 1, "third_party_mod": 2}
_BUILDING_REQ_RE = re.compile(r"\bbuilding_present(?:_min_level)?\s+([a-z0-9_]+)", re.I)
_OFFICER_RE = re.compile(r"^\s*officer\s+([^\r\n;]+)", re.M | re.I)


def normalize_source_tier(tier: str | None) -> str:
    t = (tier or "").strip().lower()
    if t in ("vanilla", "official_base"):
        return "vanilla"
    if t in ("official_dlc", "dlc"):
        return "official_dlc"
    return "third_party_mod"


def resolve_rel_sha(
    path_str: str,
    mod_lookup: dict[str, str],
    fallback_lookup: dict[str, str],
) -> str | None:
    p = path_str.strip().replace("\\", "/").lstrip("/").lower()
    if not p:
        return None
    for lookup in (mod_lookup, fallback_lookup):
        hit = lookup.get(p)
        if hit:
            return hit
        if not p.startswith("data/"):
            hit = lookup.get(f"data/{p}")
            if hit:
                return hit
    return None


class _RelationCollector:
    def __init__(self) -> None:
        self.rows: list[tuple[str, str, str, str, str]] = []
        self._seen: set[tuple[str, str, str, str, str]] = set()

    def add(self, parent: str | None, child: str | None, rtype: str, faction: str, mid: str) -> None:
        if not parent or not child or len(parent) != 64 or len(child) != 64:
            return
        key = (parent, child, rtype, faction, mid)
        if key not in self._seen:
            self._seen.add(key)
            self.rows.append(key)


def _collect_mod_file_indexes(
    conn: sqlite3.Connection,
    ordered_mods: list[sqlite3.Row],
) -> tuple[
    dict[str, dict[str, str]],
    dict[str, dict[str, list[str]]],
    dict[str, dict[str, list[str]]],
    dict[str, dict[str, list[tuple[str, str]]]],
    dict[str, list[tuple[str, str]]],
]:
    mod_lookups: dict[str, dict[str, str]] = {}
    unit_cards_by_mod: dict[str, dict[str, list[str]]] = {}
    info_cards_by_mod: dict[str, dict[str, list[str]]] = {}
    building_icons_by_mod: dict[str, dict[str, list[tuple[str, str]]]] = {}
    global_building_icons: dict[str, list[tuple[str, str]]] = {}

    for m_row in ordered_mods:
        mid = m_row["mod_id"]
        lkp: dict[str, str] = {}
        ucards: dict[str, list[str]] = {}
        icards: dict[str, list[str]] = {}
        bcards: dict[str, list[tuple[str, str]]] = {}
        for f_row in conn.execute("SELECT rel_path, sha256 FROM files WHERE mod_id=?", (mid,)).fetchall():
            rel = f_row["rel_path"].replace("\\", "/").lstrip("/").lower()
            sha = f_row["sha256"]
            lkp.setdefault(rel, sha)
            if rel.startswith("data/"):
                lkp.setdefault(rel[5:], sha)
            if rel.endswith(".tga"):
                parts = rel.split("/")
                fname = parts[-1]
                if fname.startswith("#") and "/ui/units/" in f"/{rel}":
                    ucards.setdefault(fname[1:-4], []).append(sha)
                elif fname.endswith("_info.tga") and "/ui/unit_info/" in f"/{rel}":
                    icards.setdefault(fname[:-9], []).append(sha)
                elif len(parts) >= 4 and parts[-2] == "buildings" and parts[-4] == "ui":
                    culture = parts[-3]
                    if fname.startswith(f"#{culture}_"):
                        bkey = fname[len(culture) + 2 : -4]
                    elif fname.startswith("#"):
                        bkey = fname[1:-4]
                    else:
                        bkey = fname[:-4]
                    if bkey:
                        bcards.setdefault(bkey, []).append((culture, sha))
                        global_building_icons.setdefault(bkey, []).append((culture, sha))
        mod_lookups[mid] = lkp
        unit_cards_by_mod[mid] = ucards
        info_cards_by_mod[mid] = icards
        building_icons_by_mod[mid] = bcards

    return mod_lookups, unit_cards_by_mod, info_cards_by_mod, building_icons_by_mod, global_building_icons


def _load_catalog_cards(config: FactoryConfig | None) -> dict[tuple[str, str], tuple[str | None, str | None]]:
    catalog_cards: dict[tuple[str, str], tuple[str | None, str | None]] = {}
    if config is None:
        return catalog_cards
    cat_path = config.catalog_dir / "units_catalog.json"
    if not cat_path.is_file():
        return catalog_cards
    try:
        cat = json.loads(cat_path.read_text(encoding="utf-8"))
        for entry in cat.get("units", {}).values():
            sm = str(entry.get("source_mod") or "")
            uc = entry.get("unit_card_sha256")
            ic = entry.get("info_card_sha256")
            for key_field in ("original_type", "dictionary"):
                kv = str(entry.get(key_field) or "").strip().lower()
                if sm and kv and (uc or ic):
                    catalog_cards[(sm, kv)] = (uc, ic)
    except Exception:
        pass
    return catalog_cards


def _emit_modeldb_relations(
    collector: _RelationCollector,
    mid: str,
    modeldb_by_key: dict[str, tuple[str, dict[str, Any]]],
    skeleton_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _mkey, (_msha, mdoc) in modeldb_by_key.items():
        mesh_shas = [s for mp in mdoc.get("meshes", []) if (s := resolve_rel_sha(mp, mod_lkp, fb_lkp))]
        if not mesh_shas:
            continue
        for ft in mdoc.get("faction_textures", []):
            fac = str(ft.get("faction", "")).strip().lower()
            d_sha = resolve_rel_sha(ft.get("diffuse_path", ""), mod_lkp, fb_lkp)
            n_sha = resolve_rel_sha(ft.get("normal_path", ""), mod_lkp, fb_lkp)
            s_sha = resolve_rel_sha(ft.get("sprite_path", ""), mod_lkp, fb_lkp)
            for ms in mesh_shas:
                collector.add(ms, d_sha, "uses_diffuse", fac, mid)
                collector.add(ms, n_sha, "uses_normal", fac, mid)
                collector.add(ms, s_sha, "binds_sprite", fac, mid)
            collector.add(d_sha, n_sha, "binds_normal", fac, mid)
        for fa in mdoc.get("faction_attachments", []):
            fac = str(fa.get("faction", "")).strip().lower()
            ad_sha = resolve_rel_sha(fa.get("att_diffuse_path", ""), mod_lkp, fb_lkp)
            an_sha = resolve_rel_sha(fa.get("att_normal_path", ""), mod_lkp, fb_lkp)
            for ms in mesh_shas:
                collector.add(ms, ad_sha, "uses_att_diffuse", fac, mid)
                collector.add(ms, an_sha, "uses_att_normal", fac, mid)
            collector.add(ad_sha, an_sha, "binds_normal", fac, mid)
        for sk_name in mdoc.get("skeletons", []) or []:
            sk_entry = skeleton_by_key.get(str(sk_name).strip().lower())
            if sk_entry:
                for ms in mesh_shas:
                    collector.add(ms, sk_entry[0], "uses_skeleton", "", mid)


def _emit_skeleton_relations(
    collector: _RelationCollector,
    mid: str,
    skeleton_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _skey, (sk_sha, sdoc) in skeleton_by_key.items():
        cas_list = ([sdoc["default_cas"]] if sdoc.get("default_cas") else []) + (sdoc.get("cas_paths") or [])
        for cp in cas_list:
            csha = resolve_rel_sha(str(cp), mod_lkp, fb_lkp)
            collector.add(sk_sha, csha, "uses_animation", "", mid)


def _emit_edu_relations(
    collector: _RelationCollector,
    mid: str,
    edu_by_key: dict[str, tuple[str, dict[str, Any]]],
    modeldb_by_key: dict[str, tuple[str, dict[str, Any]]],
    mount_by_key: dict[str, tuple[str, dict[str, Any]]],
    ucards: dict[str, list[str]],
    icards: dict[str, list[str]],
    catalog_cards: dict[tuple[str, str], tuple[str | None, str | None]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    def _meshes_for_model(model_name: str) -> list[str]:
        entry = modeldb_by_key.get(model_name.lower())
        if not entry:
            return []
        return [s for mp in entry[1].get("meshes", []) if (s := resolve_rel_sha(mp, mod_lkp, fb_lkp))]

    for ukey, (usha, edoc) in edu_by_key.items():
        smodel = str(edoc.get("soldier_model", "")).strip().lower()
        if smodel:
            for ms in _meshes_for_model(smodel):
                collector.add(usha, ms, "uses_soldier_mesh", "", mid)
        for am in edoc.get("armour_models", []) or []:
            am_low = str(am).strip().lower()
            if am_low and am_low != smodel:
                for ms in _meshes_for_model(am_low):
                    collector.add(usha, ms, "uses_armour_mesh", "", mid)
        mnt = str(edoc.get("mount", "")).strip().lower()
        if mnt and mnt in mount_by_key:
            collector.add(usha, mount_by_key[mnt][0], "uses_mount", "", mid)

        raw_blk = str(edoc.get("raw_block", ""))
        for off_raw in _OFFICER_RE.findall(raw_blk):
            for ms in _meshes_for_model(off_raw.strip().lower()):
                collector.add(usha, ms, "has_officer", "", mid)

        udict = str(edoc.get("dictionary", "")).strip().lower()
        for ck in [k for k in (udict, ukey, ukey.replace(" ", "_")) if k]:
            for csha in ucards.get(ck, []):
                collector.add(usha, csha, "has_unit_card", "", mid)
            for isha in icards.get(ck, []):
                collector.add(usha, isha, "has_info_card", "", mid)
            cat_pair = catalog_cards.get((mid, ck))
            if cat_pair:
                collector.add(usha, cat_pair[0], "has_unit_card", "", mid)
                collector.add(usha, cat_pair[1], "has_info_card", "", mid)


def _emit_mount_relations(
    collector: _RelationCollector,
    mid: str,
    mount_by_key: dict[str, tuple[str, dict[str, Any]]],
    modeldb_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _mkey, (mnt_sha, mnt_doc) in mount_by_key.items():
        mmodel = str(mnt_doc.get("model", "")).strip().lower()
        if not mmodel or mmodel not in modeldb_by_key:
            continue
        mdb_doc = modeldb_by_key[mmodel][1]
        for mp in mdb_doc.get("meshes", []):
            collector.add(mnt_sha, resolve_rel_sha(mp, mod_lkp, fb_lkp), "uses_mount_mesh", "", mid)
        for ft in mdb_doc.get("faction_textures", []):
            fac = str(ft.get("faction", "")).strip().lower()
            d_sha = resolve_rel_sha(ft.get("diffuse_path", ""), mod_lkp, fb_lkp)
            n_sha = resolve_rel_sha(ft.get("normal_path", ""), mod_lkp, fb_lkp)
            collector.add(mnt_sha, d_sha, "uses_mount_diffuse", fac, mid)
            collector.add(mnt_sha, n_sha, "uses_mount_normal", fac, mid)


def _emit_edb_relations(
    collector: _RelationCollector,
    mid: str,
    edb_by_key: dict[str, tuple[str, dict[str, Any]]],
    edu_by_key: dict[str, tuple[str, dict[str, Any]]],
    bcards: dict[str, list[tuple[str, str]]],
    global_bcards: dict[str, list[tuple[str, str]]],
) -> None:
    for _bkey, (bsha, bdoc) in edb_by_key.items():
        for lv_name, lv in (bdoc.get("levels") or {}).items():
            for rp in lv.get("recruit_pools", []) or []:
                uname = str(rp.get("unit", "")).strip().lower()
                if uname and uname in edu_by_key:
                    collector.add(bsha, edu_by_key[uname][0], "recruits_unit", "", mid)
            for req_b in _BUILDING_REQ_RE.findall(str(lv.get("requires", ""))):
                req_key = req_b.strip().lower()
                if req_key and req_key in edb_by_key:
                    collector.add(bsha, edb_by_key[req_key][0], "requires_building", "", mid)
            lv_key = str(lv_name).strip().lower()
            if lv_key:
                icon_hits = bcards.get(lv_key) or global_bcards.get(lv_key) or []
                for culture, icon_sha in icon_hits:
                    collector.add(bsha, icon_sha, "has_building_icon", culture, mid)


def _emit_culture_relations(
    collector: _RelationCollector,
    mid: str,
    culture_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for ckey, (csha, cdoc) in culture_by_key.items():
        for cas_path in cdoc.get("cas_paths") or []:
            cas_sha = resolve_rel_sha(str(cas_path), mod_lkp, fb_lkp)
            collector.add(csha, cas_sha, "has_building_model", ckey, mid)
        for s_doc in (cdoc.get("settlements") or {}).values():
            card_path = str(s_doc.get("card") or "")
            if card_path:
                collector.add(csha, resolve_rel_sha(card_path, mod_lkp, fb_lkp), "has_settlement_card", ckey, mid)


def _emit_faction_relations(
    collector: _RelationCollector,
    mid: str,
    faction_by_key: dict[str, tuple[str, dict[str, Any]]],
    culture_lookup: dict[str, tuple[str, dict[str, Any]]],
    belief_lookup: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for fkey, (fsha, fdoc) in faction_by_key.items():
        ckey = str(fdoc.get("culture") or "").strip().lower()
        if ckey and ckey in culture_lookup:
            collector.add(fsha, culture_lookup[ckey][0], "uses_culture", fkey, mid)
        rkey = str(fdoc.get("religion") or "").strip().lower()
        if rkey and rkey in belief_lookup:
            collector.add(fsha, belief_lookup[rkey][0], "uses_belief", fkey, mid)
        for asset_field, rtype in (
            ("symbol", "has_faction_symbol"),
            ("rebel_symbol", "has_rebel_symbol"),
            ("loading_logo", "has_loading_logo"),
        ):
            ap = str(fdoc.get(asset_field) or "")
            if ap:
                collector.add(fsha, resolve_rel_sha(ap, mod_lkp, fb_lkp), rtype, fkey, mid)


def _emit_belief_relations(
    collector: _RelationCollector,
    mid: str,
    belief_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _bkey, (bsha, bdoc) in belief_by_key.items():
        for pip_field in ("order_pip", "unrest_pip"):
            pp = str(bdoc.get(pip_field) or "")
            if pp:
                collector.add(bsha, resolve_rel_sha(pp, mod_lkp, fb_lkp), "has_belief_pip", "", mid)


def _emit_building_battle_relations(
    collector: _RelationCollector,
    mid: str,
    bb_by_key: dict[str, tuple[str, dict[str, Any]]],
    edb_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for bbkey, (bbsha, bbdoc) in bb_by_key.items():
        edb_sha = edb_by_key[bbkey][0] if bbkey in edb_by_key else None
        for cas_path in bbdoc.get("cas_paths") or []:
            cas_sha = resolve_rel_sha(str(cas_path), mod_lkp, fb_lkp)
            collector.add(bbsha, cas_sha, "has_building_model", "", mid)
            if edb_sha:
                collector.add(edb_sha, cas_sha, "has_building_model", "", mid)
        for ckey, cdoc in (bbdoc.get("cultures") or {}).items():
            c_low = str(ckey).strip().lower()
            for cas_path in cdoc.get("cas_paths") or []:
                cas_sha = resolve_rel_sha(str(cas_path), mod_lkp, fb_lkp)
                collector.add(bbsha, cas_sha, "has_building_model", c_low, mid)
                if edb_sha:
                    collector.add(edb_sha, cas_sha, "has_building_model", c_low, mid)


def _emit_settlement_world_relations(
    collector: _RelationCollector,
    mid: str,
    wpd_by_key: dict[str, tuple[str, dict[str, Any]]],
    world_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _k, (wpd_sha, wpd_doc) in wpd_by_key.items():
        wp = str(wpd_doc.get("world_path") or "").strip()
        if wp:
            w_file_sha = resolve_rel_sha(wp, mod_lkp, fb_lkp)
            collector.add(wpd_sha, w_file_sha, "has_world", str(wpd_doc.get("culture") or "").strip().lower(), mid)
            wp_low = wp.replace("\\", "/").lstrip("/").lower()
            w_rec = world_by_key.get(wp_low) or world_by_key.get(f"data/{wp_low}")
            if w_rec:
                collector.add(wpd_sha, w_rec[0], "has_world_record", str(wpd_doc.get("culture") or "").strip().lower(), mid)

    for _k, (wsha, wdoc) in world_by_key.items():
        for cp in wdoc.get("cas_refs") or []:
            collector.add(wsha, resolve_rel_sha(str(cp), mod_lkp, fb_lkp), "uses_settlement_cas", "", mid)
        for tp in wdoc.get("texture_refs") or []:
            collector.add(wsha, resolve_rel_sha(str(tp), mod_lkp, fb_lkp), "uses_settlement_texture", "", mid)
        for ap in wdoc.get("anim_refs") or []:
            collector.add(wsha, resolve_rel_sha(str(ap), mod_lkp, fb_lkp), "uses_settlement_anim", "", mid)
        for comp in wdoc.get("companion_files") or []:
            collector.add(wsha, resolve_rel_sha(str(comp), mod_lkp, fb_lkp), "has_world_companion", "", mid)


def _emit_campaign_relations(
    collector: _RelationCollector,
    mid: str,
    strat_by_key: dict[str, tuple[str, dict[str, Any]]],
    region_by_key: dict[str, tuple[str, dict[str, Any]]],
    resource_by_key: dict[str, tuple[str, dict[str, Any]]],
    climate_by_key: dict[str, tuple[str, dict[str, Any]]],
    trait_by_key: dict[str, tuple[str, dict[str, Any]]],
    ancillary_by_key: dict[str, tuple[str, dict[str, Any]]],
    faction_by_key: dict[str, tuple[str, dict[str, Any]]],
    edb_by_key: dict[str, tuple[str, dict[str, Any]]],
    edu_by_key: dict[str, tuple[str, dict[str, Any]]],
    vnv_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _rkey, (rsha, rdoc) in region_by_key.items():
        fac = str(rdoc.get("faction") or "").strip().lower()
        if fac and fac in faction_by_key:
            collector.add(rsha, faction_by_key[fac][0], "belongs_to_faction", fac, mid)
        for res in rdoc.get("resources") or []:
            rk = str(res).strip().lower()
            if rk in resource_by_key:
                collector.add(rsha, resource_by_key[rk][0], "has_resource", "", mid)

    for _rk, (rsha, rdoc) in resource_by_key.items():
        for field, rtype in (("item", "has_resource_model"), ("icon", "has_resource_icon")):
            ap = str(rdoc.get(field) or "").strip()
            if ap:
                collector.add(rsha, resolve_rel_sha(ap, mod_lkp, fb_lkp), rtype, "", mid)

    for _ck, (csha, cdoc) in climate_by_key.items():
        env_map = str(cdoc.get("env_map") or "").strip()
        if env_map:
            collector.add(csha, resolve_rel_sha(env_map, mod_lkp, fb_lkp), "has_climate_env_map", "", mid)
        for st in cdoc.get("strategy") or []:
            mp = str(st.get("model") or "").strip()
            if mp:
                collector.add(csha, resolve_rel_sha(mp, mod_lkp, fb_lkp), "has_climate_model", "", mid)

    for _tk, (tsha, tdoc) in trait_by_key.items():
        for anti in tdoc.get("anti_traits") or []:
            ak = str(anti).strip().lower()
            if ak in trait_by_key:
                collector.add(tsha, trait_by_key[ak][0], "anti_trait", "", mid)
        for lv in tdoc.get("levels") or []:
            for field in ("description", "effects_description", "gain_message", "lose_message", "epithet"):
                vk = str(lv.get(field) or "").strip().lower()
                if vk and vk in vnv_by_key:
                    collector.add(tsha, vnv_by_key[vk][0], "has_vnv_text", "", mid)

    for _ak, (asha, adoc) in ancillary_by_key.items():
        img = str(adoc.get("image") or "").strip()
        if img:
            collector.add(asha, resolve_rel_sha(img, mod_lkp, fb_lkp), "has_ancillary_image", "", mid)
        for field in ("description", "effects_description"):
            vk = str(adoc.get(field) or "").strip().lower()
            if vk and vk in vnv_by_key:
                collector.add(asha, vnv_by_key[vk][0], "has_vnv_text", "", mid)

    for _sk, (ssha, sdoc) in strat_by_key.items():
        for sp in sdoc.get("scripts") or []:
            collector.add(ssha, resolve_rel_sha(str(sp), mod_lkp, fb_lkp), "uses_campaign_script", "", mid)
        for fkey, fdoc in (sdoc.get("factions") or {}).items():
            fk = str(fkey).strip().lower()
            if fk in faction_by_key:
                collector.add(ssha, faction_by_key[fk][0], "includes_faction", fk, mid)
            for sett in fdoc.get("settlements") or []:
                reg = str(sett.get("region") or "").strip().lower()
                if reg in region_by_key:
                    collector.add(ssha, region_by_key[reg][0], "includes_region", fk, mid)
                for bld in sett.get("buildings") or []:
                    bt = str(bld.get("type") or "").strip().lower()
                    if bt in edb_by_key:
                        collector.add(ssha, edb_by_key[bt][0], "places_building", fk, mid)
            for ch in fdoc.get("characters") or []:
                for tr in ch.get("traits") or []:
                    tn = str(tr.get("trait") or "").strip().lower()
                    if tn in trait_by_key:
                        collector.add(ssha, trait_by_key[tn][0], "assigns_trait", fk, mid)
                for anc in ch.get("ancillaries") or []:
                    an = str(anc).strip().lower()
                    if an in ancillary_by_key:
                        collector.add(ssha, ancillary_by_key[an][0], "assigns_ancillary", fk, mid)
                for u in ch.get("army") or []:
                    un = str(u.get("unit") or "").strip().lower()
                    if un in edu_by_key:
                        collector.add(ssha, edu_by_key[un][0], "spawns_unit", fk, mid)


def _emit_unit_text_relations(
    collector: _RelationCollector,
    mid: str,
    edu_by_key: dict[str, tuple[str, dict[str, Any]]],
    unit_text_by_key: dict[str, tuple[str, dict[str, Any]]],
) -> None:
    for ukey, (usha, edoc) in edu_by_key.items():
        udict = str(edoc.get("dictionary") or "").strip().lower()
        for k in (udict, ukey, ukey.replace(" ", "_")):
            if k and k in unit_text_by_key:
                collector.add(usha, unit_text_by_key[k][0], "has_unit_text", "", mid)


def _emit_projectile_and_engine_relations(
    collector: _RelationCollector,
    mid: str,
    projectile_by_key: dict[str, tuple[str, dict[str, Any]]],
    engine_by_key: dict[str, tuple[str, dict[str, Any]]],
    mounted_engine_by_key: dict[str, tuple[str, dict[str, Any]]],
    skeleton_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    for _pk, (psha, pdoc) in projectile_by_key.items():
        for m in pdoc.get("models") or []:
            mp = str(m.get("path") or "").strip()
            if mp:
                collector.add(psha, resolve_rel_sha(mp, mod_lkp, fb_lkp), "uses_projectile_model", "", mid)
        tri_tex = str((pdoc.get("triangle") or {}).get("texture") or "").strip()
        if tri_tex:
            collector.add(psha, resolve_rel_sha(tri_tex, mod_lkp, fb_lkp), "uses_projectile_texture", "", mid)
        fb = str(pdoc.get("flaming_base") or "").strip().lower()
        if fb and fb in projectile_by_key:
            collector.add(psha, projectile_by_key[fb][0], "flaming_variant", "", mid)

    for bucket in (engine_by_key, mounted_engine_by_key):
        for _ek, (esha, edoc) in bucket.items():
            for grp, gdoc in (edoc.get("model_groups") or {}).items():
                skel = str(gdoc.get("skeleton") or "").strip().lower()
                if skel and skel in skeleton_by_key:
                    collector.add(esha, skeleton_by_key[skel][0], "uses_skeleton", grp, mid)
                for field, rtype in (("bone_map", "uses_engine_bone_map"), ("collision", "uses_engine_collision")):
                    ap = str(gdoc.get(field) or "").strip()
                    if ap:
                        collector.add(esha, resolve_rel_sha(ap, mod_lkp, fb_lkp), rtype, grp, mid)
                for m in gdoc.get("meshes") or []:
                    mp = str(m.get("path") or "").strip()
                    if mp:
                        collector.add(esha, resolve_rel_sha(mp, mod_lkp, fb_lkp), "uses_engine_mesh", grp, mid)
            props = edoc.get("props") or {}
            for field in ("pathfinding_data", "reference_points"):
                ap = str(props.get(field) or "").strip()
                if ap and ap.lower() != "none":
                    collector.add(esha, resolve_rel_sha(ap, mod_lkp, fb_lkp), "uses_engine_data", "", mid)


def _emit_m2ex_config_relations(
    collector: _RelationCollector,
    mid: str,
    campaign_ai_by_key: dict[str, tuple[str, dict[str, Any]]],
    water_by_key: dict[str, tuple[str, dict[str, Any]]],
    water_effects_by_key: dict[str, tuple[str, dict[str, Any]]],
    strategy_lighting_by_key: dict[str, tuple[str, dict[str, Any]]],
    faction_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    """Emit SHA-256 edges for M2EX `*_ex` config records (AI labels, water textures, lighting)."""
    for _ck, (csha, cdoc) in campaign_ai_by_key.items():
        for lbl in (cdoc.get("faction_labels") or {}):
            fk = str(lbl).strip().lower()
            if fk in faction_by_key:
                collector.add(csha, faction_by_key[fk][0], "configures_faction_ai", fk, mid)

    for bucket, rtype in (
        (water_by_key, "uses_water_texture"),
        (water_effects_by_key, "uses_water_effect_texture"),
    ):
        for _wk, (wsha, wdoc) in bucket.items():
            for tex in wdoc.get("textures") or []:
                collector.add(wsha, resolve_rel_sha(str(tex), mod_lkp, fb_lkp), rtype, "", mid)

    for _lk, (lsha, ldoc) in strategy_lighting_by_key.items():
        for val in (ldoc.get("settings") or {}).values():
            if isinstance(val, str) and ("/" in val or val.lower().endswith((".tga", ".dds", ".texture"))):
                collector.add(lsha, resolve_rel_sha(val, mod_lkp, fb_lkp), "uses_lighting_asset", "", mid)


def _emit_sound_and_voice_relations(
    collector: _RelationCollector,
    mid: str,
    sounds_by_key: dict[str, tuple[str, dict[str, Any]]],
    voice_sem_by_key: dict[str, tuple[str, dict[str, Any]]],
    faction_by_key: dict[str, tuple[str, dict[str, Any]]],
    edu_by_key: dict[str, tuple[str, dict[str, Any]]],
    mod_lkp: dict[str, str],
    fb_lkp: dict[str, str],
) -> None:
    """Emit SHA-256 edges for sound configs, audio samples, accents, units, and voice semantics."""
    for _sk, (ssha, sdoc) in sounds_by_key.items():
        for inc in sdoc.get("includes") or []:
            collector.add(ssha, resolve_rel_sha(str(inc), mod_lkp, fb_lkp), "includes_sound_config", "", mid)
        for src in sdoc.get("sources") or []:
            collector.add(ssha, resolve_rel_sha(str(src), mod_lkp, fb_lkp), "uses_sound_source", "", mid)
        for aref in sdoc.get("audio_refs") or []:
            collector.add(ssha, resolve_rel_sha(str(aref), mod_lkp, fb_lkp), "uses_audio_sample", "", mid)
        for accent, facs in (sdoc.get("accents") or {}).items():
            acc_low = str(accent).strip().lower()
            for fac in facs or []:
                fk = str(fac).strip().lower()
                if fk in faction_by_key:
                    collector.add(ssha, faction_by_key[fk][0], "maps_voice_accent", acc_low, mid)
        for ev in sdoc.get("events") or []:
            ctx = ev.get("context") or {}
            raw_vocal = ctx.get("vocal", "")
            if raw_vocal:
                vkey = normalize_vocal_key(str(raw_vocal)).lower()
                if vkey in voice_sem_by_key:
                    collector.add(ssha, voice_sem_by_key[vkey][0], "defines_vocal_event", vkey, mid)
            raw_unit = ctx.get("unit", "")
            if raw_unit:
                uk = str(raw_unit).strip().lower()
                if uk in edu_by_key:
                    collector.add(edu_by_key[uk][0], ssha, "uses_sound_event", "", mid)


def populate_asset_relations(conn: sqlite3.Connection, config: FactoryConfig | None = None) -> int:
    """Resolve modeldb, edu, mount, edb, skeleton, culture, faction, belief, world, campaign, text, projectile, engine, m2ex config, sound, voice semantic, and UI card/icon records into pure ``sha256 <-> sha256`` edges."""
    mods = conn.execute("SELECT mod_id, tier, parent_mod_id FROM mods").fetchall()
    ordered_mods = sorted(mods, key=lambda r: (TIER_RANK[normalize_source_tier(r["tier"])], r["mod_id"]))

    mod_lookups, unit_cards_by_mod, info_cards_by_mod, building_icons_by_mod, global_bcards = (
        _collect_mod_file_indexes(conn, ordered_mods)
    )
    catalog_cards = _load_catalog_cards(config)

    global_fallback: dict[str, str] = {}
    for m_row in ordered_mods:
        for k, v in mod_lookups[m_row["mod_id"]].items():
            global_fallback.setdefault(k, v)

    global_cultures: dict[str, tuple[str, dict[str, Any]]] = {}
    global_beliefs: dict[str, tuple[str, dict[str, Any]]] = {}
    collector = _RelationCollector()

    for m_row in ordered_mods:
        mid = m_row["mod_id"]
        mod_lkp = mod_lookups[mid]
        fb_lkp = dict(global_fallback)
        parent_id = m_row["parent_mod_id"]
        if parent_id and parent_id in mod_lookups:
            fb_lkp = {**global_fallback, **mod_lookups[parent_id]}

        rec_rows = conn.execute(
            """
            SELECT r.kind, r.record_key, r.record_sha256, r.rel_path, c.doc_json
            FROM mod_record_refs r
            JOIN config_records c ON r.record_sha256 = c.record_sha256
            WHERE r.mod_id = ? AND r.kind IN (
                'modeldb', 'edu', 'mount', 'edb', 'skeleton',
                'culture', 'faction', 'belief', 'building_battle',
                'worldpkgdesc', 'world', 'descr_strat', 'region',
                'resource', 'climate', 'trait', 'ancillary',
                'unit_text', 'vnv_text', 'projectile', 'engine', 'mounted_engine',
                'campaign_ai_ex', 'water_ex', 'water_effects_ex', 'strategy_lighting_ex',
                'sounds', 'voice_semantics'
            )
            """,
            (mid,),
        ).fetchall()

        buckets: dict[str, dict[str, tuple[str, dict[str, Any]]]] = {
            "modeldb": {},
            "edu": {},
            "mount": {},
            "edb": {},
            "skeleton": {},
            "culture": {},
            "faction": {},
            "belief": {},
            "building_battle": {},
            "worldpkgdesc": {},
            "world": {},
            "descr_strat": {},
            "region": {},
            "resource": {},
            "climate": {},
            "trait": {},
            "ancillary": {},
            "unit_text": {},
            "vnv_text": {},
            "projectile": {},
            "engine": {},
            "mounted_engine": {},
            "campaign_ai_ex": {},
            "water_ex": {},
            "water_effects_ex": {},
            "strategy_lighting_ex": {},
            "sounds": {},
            "voice_semantics": {},
        }
        for rr in rec_rows:
            knd = rr["kind"]
            rkey = rr["record_key"].lower()
            entry = (rr["record_sha256"], json.loads(rr["doc_json"]))
            if knd in ("unit_text", "vnv_text"):
                rp_low = str(rr["rel_path"] or "").replace("\\", "/").lower()
                if rkey not in buckets[knd] or "/english/" in rp_low or rp_low.endswith(f"text/{'export_units.txt' if knd == 'unit_text' else 'export_vnvs.txt'}"):
                    buckets[knd][rkey] = entry
            else:
                buckets[knd][rkey] = entry

        global_cultures.update(buckets["culture"])
        global_beliefs.update(buckets["belief"])

        _emit_modeldb_relations(collector, mid, buckets["modeldb"], buckets["skeleton"], mod_lkp, fb_lkp)
        _emit_skeleton_relations(collector, mid, buckets["skeleton"], mod_lkp, fb_lkp)
        _emit_edu_relations(
            collector,
            mid,
            buckets["edu"],
            buckets["modeldb"],
            buckets["mount"],
            unit_cards_by_mod[mid],
            info_cards_by_mod[mid],
            catalog_cards,
            mod_lkp,
            fb_lkp,
        )
        _emit_mount_relations(collector, mid, buckets["mount"], buckets["modeldb"], mod_lkp, fb_lkp)
        _emit_edb_relations(
            collector,
            mid,
            buckets["edb"],
            buckets["edu"],
            building_icons_by_mod[mid],
            global_bcards,
        )
        _emit_culture_relations(collector, mid, buckets["culture"], mod_lkp, fb_lkp)
        _emit_faction_relations(
            collector,
            mid,
            buckets["faction"],
            {**global_cultures, **buckets["culture"]},
            {**global_beliefs, **buckets["belief"]},
            mod_lkp,
            fb_lkp,
        )
        _emit_belief_relations(collector, mid, buckets["belief"], mod_lkp, fb_lkp)
        _emit_building_battle_relations(collector, mid, buckets["building_battle"], buckets["edb"], mod_lkp, fb_lkp)
        _emit_settlement_world_relations(collector, mid, buckets["worldpkgdesc"], buckets["world"], mod_lkp, fb_lkp)
        _emit_campaign_relations(
            collector,
            mid,
            buckets["descr_strat"],
            buckets["region"],
            buckets["resource"],
            buckets["climate"],
            buckets["trait"],
            buckets["ancillary"],
            buckets["faction"],
            buckets["edb"],
            buckets["edu"],
            buckets["vnv_text"],
            mod_lkp,
            fb_lkp,
        )
        _emit_unit_text_relations(collector, mid, buckets["edu"], buckets["unit_text"])
        _emit_projectile_and_engine_relations(
            collector,
            mid,
            buckets["projectile"],
            buckets["engine"],
            buckets["mounted_engine"],
            buckets["skeleton"],
            mod_lkp,
            fb_lkp,
        )
        _emit_m2ex_config_relations(
            collector,
            mid,
            buckets["campaign_ai_ex"],
            buckets["water_ex"],
            buckets["water_effects_ex"],
            buckets["strategy_lighting_ex"],
            buckets["faction"],
            mod_lkp,
            fb_lkp,
        )
        _emit_sound_and_voice_relations(
            collector,
            mid,
            buckets["sounds"],
            buckets["voice_semantics"],
            buckets["faction"],
            buckets["edu"],
            mod_lkp,
            fb_lkp,
        )

    if collector.rows:
        conn.executemany(
            """
            INSERT OR IGNORE INTO asset_relations(
              parent_sha256, child_sha256, relation_type, faction, source_mod_id
            ) VALUES(?,?,?,?,?)
            """,
            collector.rows,
        )
        conn.commit()
    return len(collector.rows)
