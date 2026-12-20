"""Pure text/binary format serializers for M2TW mod exports."""

from __future__ import annotations

import re
from typing import Any


def _len_str(s: str) -> str:
    return f"{len(s)} {s}" if s else "0"


def _patch_descr_sounds_accents(
    accents_txt: str,
    new_factions: list[dict[str, Any]],
    reserve_factions: list[dict[str, Any]],
) -> str:
    """Append newly added/reserve factions to their template faction's accent group."""
    lines = accents_txt.splitlines()
    existing: set[str] = set()
    faction_line_indices: list[int] = []
    for idx, raw in enumerate(lines):
        stripped = raw.strip()
        if stripped.lower().startswith("factions "):
            faction_line_indices.append(idx)
            tokens = [t.strip().lower() for t in re.split(r"[\s,]+", stripped[len("factions "):]) if t.strip()]
            existing.update(tokens)

    if not faction_line_indices:
        return accents_txt

    for item in list(new_factions) + list(reserve_factions):
        if not isinstance(item, dict):
            continue
        fname = str(item.get("faction") or "").strip().lower()
        tpl = str(item.get("template") or "hre").strip().lower()
        if not fname or fname in existing:
            continue
        target_idx = faction_line_indices[0]
        for idx in faction_line_indices:
            body = lines[idx].strip()[len("factions "):]
            tokens = {t.strip().lower() for t in re.split(r"[\s,]+", body) if t.strip()}
            if tpl in tokens:
                target_idx = idx
                break
        lines[target_idx] = f"{lines[target_idx].rstrip()}, {fname}"
        existing.add(fname)

    return "\n".join(lines) + ("\n" if accents_txt.endswith("\n") else "")


def _sanitize_descr_strat_doc(strat_doc: dict[str, Any]) -> dict[str, Any]:
    """Remove known invalid vanilla resource coordinates and non-port-region port buildings."""
    invalid_resource_coords = {(199, 57)}
    resources = strat_doc.get("resources")
    if isinstance(resources, list):
        strat_doc["resources"] = [
            r for r in resources
            if not (
                isinstance(r, dict)
                and (int(r.get("x", -1)), int(r.get("y", -1))) in invalid_resource_coords
            )
        ]

    no_port_regions = {"ragusa_province"}
    factions = strat_doc.get("factions")
    if isinstance(factions, dict):
        for fdoc in factions.values():
            if not isinstance(fdoc, dict):
                continue
            for sett in fdoc.get("settlements") or []:
                if not isinstance(sett, dict):
                    continue
                if str(sett.get("region") or "").strip().lower() in no_port_regions:
                    blds = sett.get("buildings")
                    if isinstance(blds, list):
                        sett["buildings"] = [
                            b for b in blds
                            if not (isinstance(b, dict) and str(b.get("type") or "").strip().lower() in {"port", "castle_port"})
                        ]
    return strat_doc


def _serialize_modeldb_doc(doc: dict[str, Any], *, is_first: bool = False) -> str:
    """Serialize a structured modeldb record into Boost ``serialization::archive 3`` text."""
    raw_block = str(doc.get("raw_block") or "").strip()
    if raw_block and not raw_block.startswith("22 serialization::archive"):
        return raw_block

    name = str(doc.get("name") or "")
    raw_meshes = list(doc.get("meshes") or [])
    if not raw_meshes and doc.get("lods"):
        for lod in doc.get("lods") or []:
            mp = lod.get("mesh_path") or lod.get("mesh") if isinstance(lod, dict) else lod
            if mp:
                raw_meshes.append(str(mp))
    meshes = [str(m) for m in raw_meshes if m]
    ftexs = list(doc.get("faction_textures") or doc.get("textures") or [])
    fatts = list(doc.get("faction_attachments") or doc.get("attachments") or [])
    skels = list(doc.get("skeletons") or ([doc["skeleton"]] if doc.get("skeleton") else []))

    scale = doc.get("scale", 1)
    trk = "0 0 " if is_first else ""
    parts: list[str] = [f"{_len_str(name)} {scale} {trk}{len(meshes)} {trk}".strip()]
    for idx, mpath in enumerate(meshes):
        dist = 121 * (idx + 1) * (idx + 1)
        parts.append(f"{_len_str(mpath)} {dist}")

    parts.append(f"{trk}{len(ftexs)} {trk}".strip())
    for ft in ftexs:
        fac = str(ft.get("faction") or "")
        diff = str(ft.get("diffuse") or ft.get("diffuse_path") or "")
        norm = str(ft.get("normal") or ft.get("normal_path") or "")
        spr = str(ft.get("sprite") or ft.get("sprite_path") or "")
        parts.extend([_len_str(fac), _len_str(diff), _len_str(norm), _len_str(spr)])

    parts.append(f"{trk}{len(fatts)} {trk}".strip())
    for fa in fatts:
        fac = str(fa.get("faction") or "")
        diff = str(fa.get("diffuse") or fa.get("diffuse_path") or "")
        norm = str(fa.get("normal") or fa.get("normal_path") or "")
        parts.extend([_len_str(fac), _len_str(diff), _len_str(norm), "0"])

    mount_type = str(doc.get("mount_type") or ("Horse" if any("hr_" in str(s).lower() or "horse" in str(s).lower() for s in skels) else "None"))
    if mount_type == "Horse" and any(str(s).lower().startswith("fs_heavy_horse") for s in skels):
        # Guard against accidentally assigning mount-only skeleton to humanoid rider
        skels = ["MTW2_HR_Bow", "MTW2_HR_Sword"]
    skel_pri = str(skels[0]) if skels else "MTW2_Swordsman"
    skel_sec = str(skels[1]) if len(skels) > 1 else ""
    pri_anim = str(doc.get("primary_weapon_anim") or ("MTW2_HR_Bow_Primary" if "bow" in skel_pri.lower() else "MTW2_Sword_Primary"))
    parts.append(f"{trk}1".strip())
    parts.append(_len_str(mount_type))
    if skel_sec:
        sec_anim = str(doc.get("secondary_weapon_anim") or ("MTW2_Mace_Primary" if "mace" in skel_sec.lower() else "MTW2_Sword_Primary"))
        parts.extend([
            _len_str(skel_pri), _len_str(skel_sec),
            "2", _len_str(pri_anim), _len_str("fs_test_shield"),
            "2", _len_str(sec_anim), _len_str("fs_test_shield"),
        ])
    else:
        parts.extend([_len_str(skel_pri), "0", "1", _len_str(pri_anim), "0"])
    parts.append("16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002")
    return "\n".join(parts)


def _serialize_edu_doc(doc: dict[str, Any]) -> str:
    """Serialize a structured EDU unit dict into `export_descr_unit.txt` block text."""
    if doc.get("raw_block"):
        return str(doc["raw_block"]).strip()

    u_type = doc.get("type", "")
    u_dict = doc.get("dictionary", u_type)
    cat = doc.get("category", "infantry")
    u_cls = doc.get("class", "light")
    stats = doc.get("stats") or {}
    ownership = ", ".join(doc.get("ownership") or ["england"])
    soldier_spec = doc.get("soldier")
    spec_model = soldier_spec[0] if isinstance(soldier_spec, (list, tuple)) and len(soldier_spec) >= 1 else None
    spec_count = int(soldier_spec[1]) if isinstance(soldier_spec, (list, tuple)) and len(soldier_spec) >= 2 else None
    soldier_model = doc.get("soldier_model") or spec_model or "peasant"
    soldier_count = int(stats.get("soldier_count") or spec_count or 40)
    attr_list = [str(a).strip() for a in (doc.get("attributes") or ["sea_faring", "hide_forest"]) if str(a).strip()]
    dismount_cfg = doc.get("dismount") if isinstance(doc.get("dismount"), dict) else {}
    dismount_standalone_fields = (
        "dismount_model",
        "dismount_skeleton",
        "dismount_as",
        "dismount_attack",
        "dismount_attack_sec",
        "dismount_armour",
        "dismount_health",
        "dismount_morale",
        "dismount_speed",
        "dismount_stat_pri",
        "dismount_stat_pri_attr",
        "dismount_stat_sec",
        "dismount_stat_sec_attr",
        "mount_health",
        "mount_armour",
        "mount_mass",
        "mount_speed",
        "mount_charge",
    )
    dismount_switches = ("unhorse_survives", "mount_fearless", "auto_dismount_melee")
    has_dismount = bool(
        doc.get("can_dismount")
        or dismount_cfg.get("can_dismount")
        or any((doc.get(k) or dismount_cfg.get(k)) for k in (*dismount_standalone_fields, *dismount_switches))
    )
    if has_dismount and "can_dismount" not in attr_list:
        attr_list.append("can_dismount")
    attrs = ", ".join(attr_list)
    mount_name = doc.get("mount") or ("heavy horse" if cat == "cavalry" else "")
    default_form = (
        "2, 4.4, 3, 4, 2, square"
        if cat == "cavalry"
        else "1.2, 1.2, 2.4, 2.4, 4, square"
    )
    engines_count = int(doc.get("engines_count") or (2 if cat == "siege" else 0))
    soldier_variants = [str(m).strip() for m in (doc.get("soldier_variants") or []) if str(m).strip()]
    armour_variants = doc.get("armour_variants") if isinstance(doc.get("armour_variants"), dict) else {}
    lines = [
        f"type             {u_type}",
        f"dictionary       {u_dict}",
        f"category         {cat}",
        f"class            {u_cls}",
        f"voice_type       {doc.get('voice_type', 'Heavy')}",
        f"banner faction   {doc.get('banner_faction', 'main_missile' if u_cls == 'missile' else 'main_cavalry' if cat == 'cavalry' else 'main_infantry')}",
        f"banner holy      {doc.get('banner_holy', 'crusade')}",
    ]
    uses_soldiers_block = len(soldier_variants) > 1 or bool(armour_variants)
    if uses_soldiers_block:
        pool = soldier_variants or [soldier_model]
        skel_model = str(doc.get("soldier_skeleton_model") or soldier_model).strip()
        lines.extend([
            f"soldiers         {soldier_count}, {engines_count}, 1.0",
            "{",
            f"    skeleton     {skel_model}",
            "    default",
            "    {",
            *[f"        {m}" for m in pool],
            "    }",
        ])
        for lvl in sorted(armour_variants.keys(), key=lambda x: int(x) if str(x).isdigit() else 99):
            apool = [str(m).strip() for m in (armour_variants[lvl] or []) if str(m).strip()]
            if apool:
                lines.extend([
                    f"    armour {lvl}",
                    "    {",
                    *[f"        {m}" for m in apool],
                    "    }",
                ])
        lines.append("}")
    else:
        lines.append(f"soldier          {soldier_model}, {soldier_count}, {engines_count}, 1")
    engine_name = doc.get("engine") or ("cannon" if cat == "siege" else None)
    if engine_name:
        lines.append(f"engine           {engine_name}")
    if mount_name:
        lines.append(f"mount            {mount_name}")
        lines.append(f"mount_effect     {doc.get('mount_effect', 'elephant -4, camel -4')}")
    is_missile = stats.get("pri_missile") not in (None, "", "no")
    raw_tech = str(stats.get("pri_tech_type") or ("missile_mechanical" if is_missile else "melee_simple")).strip()
    if raw_tech == "simple":
        raw_tech = "melee_simple"
    elif raw_tech == "missile":
        raw_tech = "missile_mechanical"
    pri_atk = stats.get("pri_atk", stats.get("pri_attack", 8))
    pri_chg = stats.get("pri_chg", stats.get("pri_charge", 2))
    sec_atk = stats.get("sec_atk", stats.get("sec_attack", 0))
    sec_chg = stats.get("sec_chg", stats.get("sec_charge", 0))
    has_sec = int(sec_atk or 0) > 0 or str(stats.get("sec_weapon_type") or "").lower() not in ("", "no")
    sec_line = (
        f"stat_sec         {sec_atk}, {sec_chg}, no, 0, 0, melee, melee_simple, blunt, mace, 25, 1"
        if has_sec
        else "stat_sec         0, 0, no, 0, 0, no, melee_simple, blunt, none, 25, 1"
    )
    lines.append(f"attributes       {attrs}")
    if doc.get("move_speed_mod") is not None and str(doc.get("move_speed_mod")).strip() != "":
        lines.append(f"move_speed_mod   {doc.get('move_speed_mod')}")
    if has_dismount:
        # Per M2EX_DEV_dismount_EDU_example.txt: all dismount_*/mount_*/switches sit AFTER move_speed_mod and BEFORE formation.
        emitted_pri = False
        emitted_sec = False
        for k in dismount_standalone_fields:
            val = doc.get(k) if doc.get(k) is not None else dismount_cfg.get(k)
            if k == "dismount_stat_pri_attr" and emitted_pri and (val is None or str(val).strip() == ""):
                val = "no"
            elif k == "dismount_stat_sec_attr" and emitted_sec and (val is None or str(val).strip() == ""):
                val = "no"
            if val is not None and str(val).strip() != "":
                lines.append(f"{k:<16} {val}")
                if k == "dismount_stat_pri":
                    emitted_pri = True
                elif k == "dismount_stat_sec":
                    emitted_sec = True
        for sw in dismount_switches:
            if doc.get(sw) or dismount_cfg.get(sw):
                lines.append(sw)
    lines.extend([
        f"formation        {doc.get('formation', default_form)}",
        f"stat_health      {doc.get('stat_health', '1, 0')}",
        f"stat_pri         {pri_atk}, {pri_chg}, {stats.get('pri_missile', 'no')}, {stats.get('pri_range', 0)}, {stats.get('pri_ammo', 0)}, {stats.get('pri_weapon_type', 'missile' if is_missile else 'melee')}, {raw_tech}, {stats.get('pri_damage_type', stats.get('pri_dmg_type', 'piercing' if is_missile else 'slashing'))}, {stats.get('pri_sound_type', 'none')}, 25, 1",
        f"stat_pri_attr    {doc.get('stat_pri_attr', 'no')}",
        sec_line,
        f"stat_sec_attr    {doc.get('stat_sec_attr', 'no')}",
        f"stat_pri_armour  {stats.get('armour', 5)}, {stats.get('defence_skill', 4)}, {stats.get('shield', 0)}, metal",
        f"stat_sec_armour  {doc.get('stat_sec_armour', '0, 1, flesh')}",
        f"stat_heat        {doc.get('stat_heat', 4)}",
        f"stat_ground      {doc.get('stat_ground', '0, -2, -4, 0')}",
        f"stat_mental      {doc.get('stat_mental', '9, normal, trained')}",
        f"stat_charge_dist {doc.get('stat_charge_dist', 30 if cat == 'cavalry' else 15)}",
        f"stat_fire_delay  {doc.get('stat_fire_delay', 0)}",
        f"stat_food        {doc.get('stat_food', '60, 300')}",
        f"stat_cost        1, {stats.get('cost', 600)}, {stats.get('upkeep', 150)}, 90, 70, {stats.get('cost', 600)}, 4, 150",
    ])
    if not uses_soldiers_block:
        lines.extend([
            f"armour_ug_levels {doc.get('armour_ug_levels', '0')}",
            f"armour_ug_models {doc.get('armour_ug_models', soldier_model)}",
        ])
    for spacing_key in ("spacing_factor", "status_spacing", "fatigue_spacing", "morale_spacing"):
        sval = doc.get(spacing_key)
        if sval is not None and str(sval).strip() != "":
            if isinstance(sval, (list, tuple)):
                sval = " ".join(str(x) for x in sval)
            lines.append(f"{spacing_key:<16} {sval}")
    lines.extend([
        f"ownership        {ownership}",
        f"era 0            {ownership}",
    ])
    if doc.get("replenish_rate") is not None and str(doc.get("replenish_rate")).strip() != "":
        lines.append(f"replenish_rate   {float(doc['replenish_rate']):g}")
    for conv in doc.get("convert") or []:
        if isinstance(conv, str) and conv.strip():
            lines.append(f"convert          {conv.strip()}")
        elif isinstance(conv, dict) and str(conv.get("unit") or "").strip():
            parts = [str(conv["unit"]).strip()]
            if conv.get("cost") is not None:
                parts.append(f"cost {int(conv['cost'])}")
            if conv.get("time") is not None:
                parts.append(f"time {int(conv['time'])}")
            if conv.get("xp") is not None:
                parts.append(f"xp {float(conv['xp']):g}")
            lines.append("convert          " + " ".join(parts))
    return "\n".join(lines)


def _strip_edu_comments(block: str) -> str:
    """Remove `;` comment lines because `units.createFromFile` expects a single comment-free record."""
    cleaned: list[str] = []
    for raw_ln in block.splitlines():
        s = raw_ln.strip()
        if not s or s.startswith(";"):
            continue
        if ";" in raw_ln:
            raw_ln = raw_ln.split(";", 1)[0].rstrip()
        if raw_ln.strip():
            cleaned.append(raw_ln)
    return "\n".join(cleaned)
