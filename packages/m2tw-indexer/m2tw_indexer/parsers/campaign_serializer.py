"""Clean roundtrip serializers for M2TW / M2EX campaign, world, faction, culture, trait, ancillary, and text files."""

from __future__ import annotations

from typing import Any

from m2tw_indexer.parsers.units_text import serialize_m2tw_kv_text


def _ordered_keys(mapping: dict[str, Any], order: list[str] | None) -> list[str]:
    """Return keys in ``order`` followed by any remaining keys in ``mapping`` without duplicates."""
    seen: set[str] = set()
    result: list[str] = []
    for k in order or ():
        kl = str(k).lower()
        if kl in mapping and kl not in seen:
            seen.add(kl)
            result.append(kl)
        elif k in mapping and k not in seen:
            seen.add(k)
            result.append(k)
    for k in mapping:
        if k not in seen:
            seen.add(k)
            result.append(k)
    return result


# ---------------------------------------------------------------------------
# 1. descr_regions.txt
# ---------------------------------------------------------------------------


def serialize_descr_regions_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``descr_regions.txt`` dict back to valid M2TW text."""
    regions = doc.get("regions") or {}
    order = _ordered_keys(regions, doc.get("regions_order"))
    blocks: list[str] = []

    for key in order:
        r = regions[key]
        rgb = r.get("rgb") or {}
        resources = r.get("resources") or []
        res_line = ", ".join(str(x) for x in resources) if resources else "none"
        lines = [
            str(r.get("region") or key),
            f"\t{r.get('settlement', '')}",
            f"\t{r.get('faction', '')}",
            f"\t{r.get('rebel_type', '')}",
            f"\t{int(rgb.get('r', 0))} {int(rgb.get('g', 0))} {int(rgb.get('b', 0))}",
            f"\t{res_line}",
            f"\t{r.get('triumph_value', 0)}",
            f"\t{r.get('farm_level', 0)}",
        ]
        religions = r.get("religions") or {}
        if religions:
            rel_tokens = " ".join(f"{rk} {int(rv)}" for rk, rv in religions.items())
            lines.append(f"\treligions {{ {rel_tokens} }}")
        blocks.append("\n".join(lines))

    return ("\n\n".join(blocks) + "\n") if blocks else ""


# ---------------------------------------------------------------------------
# 2. descr_sm_resources.txt
# ---------------------------------------------------------------------------


def serialize_descr_sm_resources_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``descr_sm_resources.txt`` dict back to valid M2TW text."""
    lines: list[str] = []
    mine_model = str(doc.get("mine_model") or "").strip()
    if mine_model:
        lines.append(f"mine\t\t\t{mine_model}")
        lines.append("")

    resources = doc.get("resources") or {}
    order = _ordered_keys(resources, doc.get("resources_order"))

    for key in order:
        res = resources[key]
        lines.append(f"type\t\t\t{res.get('type', key)}")
        lines.append(f"trade_value\t\t{res.get('trade_value', 0)}")
        if res.get("item"):
            lines.append(f"item\t\t\t{res['item']}")
        if res.get("icon"):
            lines.append(f"icon\t\t\t{res['icon']}")
        if res.get("localised_name"):
            lines.append(f"localised_name\t{res['localised_name']}")
        if res.get("has_mine"):
            lines.append("has_mine")
        if res.get("is_slave"):
            lines.append("is_slave")
        for pk, pv in (res.get("props") or {}).items():
            if pv is True:
                lines.append(str(pk))
            else:
                lines.append(f"{pk}\t\t\t{pv}")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


# ---------------------------------------------------------------------------
# 3. descr_climates.txt
# ---------------------------------------------------------------------------


def serialize_descr_climates_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``descr_climates.txt`` dict back to valid M2TW text."""
    climates = doc.get("climates") or {}
    raw_order = list(doc.get("climates_order") or [])
    order_names = raw_order if raw_order else [c.get("climate", k) for k, c in climates.items()]

    lines: list[str] = []
    if order_names:
        lines.append("climates")
        lines.append("{")
        for cname in order_names:
            lines.append(f"    {cname}")
        lines.append("}")
        lines.append("")

    emitted: set[str] = set()
    seq_keys: list[str] = []
    for cname in order_names:
        kl = str(cname).lower()
        if kl in climates and kl not in emitted:
            emitted.add(kl)
            seq_keys.append(kl)
    for k in climates:
        if k not in emitted:
            emitted.add(k)
            seq_keys.append(k)

    for key in seq_keys:
        c = climates[key]
        lines.append(f"climate {c.get('climate', key)}")
        lines.append("{")
        col = c.get("colour") or {}
        lines.append(f"    colour {int(col.get('r', 0))} {int(col.get('g', 0))} {int(col.get('b', 0))}")
        lines.append(f"    heat {c.get('heat', 0)}")
        for st in c.get("strategy") or []:
            dens = f" {st['density']}" if st.get("density") is not None else ""
            lines.append(f"    strategy {st['season']} {st['layer']} {st['model']}{dens}")
        bveg = c.get("battle_vegetation") or {}
        if bveg:
            lines.append("    battle_vegetation")
            lines.append("    {")
            for vk, vv in bveg.items():
                lines.append(f"        {vk} {vv}")
            lines.append("    }")
        bwveg = c.get("battle_winter_vegetation") or {}
        if bwveg:
            lines.append("    battle_winter_vegetation")
            lines.append("    {")
            for vk, vv in bwveg.items():
                lines.append(f"        {vk} {vv}")
            lines.append("    }")
        if c.get("env_map"):
            lines.append(f"    env_map {c['env_map']}")
        for pk, pv in (c.get("props") or {}).items():
            lines.append(f"    {pk} {pv}")
        lines.append("}")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


# ---------------------------------------------------------------------------
# 4. descr_cultures.txt
# ---------------------------------------------------------------------------


def serialize_descr_cultures_text(doc: dict[str, Any]) -> str:
    """Serialize ``parse_descr_cultures_full`` or ``parse_descr_cultures_text`` output."""
    if "cultures" in doc and isinstance(doc["cultures"], dict):
        globals_doc = doc.get("globals") or {}
        cultures = doc["cultures"]
        order = _ordered_keys(cultures, doc.get("cultures_order"))
    else:
        globals_doc = {}
        cultures = doc
        order = list(cultures.keys())

    lines: list[str] = []
    for gk, gv in globals_doc.items():
        lines.append(f"{gk}\t\t{gv}")
    if globals_doc:
        lines.append("")

    for key in order:
        c = cultures[key]
        lines.append(f"culture\t\t{c.get('culture', key)}")
        if c.get("portrait_mapping"):
            lines.append(f"portrait_mapping\t{c['portrait_mapping']}")
        if c.get("rebel_standard_index") is not None:
            lines.append(f"rebel_standard_index\t{c['rebel_standard_index']}")

        settlements = c.get("settlements") or {}
        if settlements:
            lines.append("{")
            for lvl, sdoc in settlements.items():
                lines.append(f"    {lvl}")
                lines.append("    {")
                if sdoc.get("normal"):
                    tag = f", {sdoc['battle_tag']}" if sdoc.get("battle_tag") else ""
                    lines.append(f"        normal\t{sdoc['normal']}{tag}")
                if sdoc.get("card"):
                    lines.append(f"        card\t{sdoc['card']}")
                for sk, sv in sdoc.items():
                    if sk not in ("normal", "battle_tag", "card"):
                        lines.append(f"        {sk}\t{sv}")
                lines.append("    }")
            lines.append("}")

        for skey, sdoc in (c.get("structures") or {}).items():
            tag = f", {sdoc['battle_tag']}" if sdoc.get("battle_tag") else ""
            lines.append(f"{skey}\t\t{sdoc.get('model', '')}{tag}")

        for pdoc in c.get("ports") or []:
            tag = f", {pdoc['battle_tag']}" if pdoc.get("battle_tag") else ""
            lines.append(f"{pdoc['type']}\t\t{pdoc.get('model', '')}{tag}")

        for akey, adoc in (c.get("agents") or {}).items():
            tokens = [
                str(adoc.get("card") or ""),
                str(adoc.get("info_card") or ""),
                str(adoc.get("icon") or ""),
                str(adoc.get("cost") if adoc.get("cost") is not None else ""),
            ]
            tokens.extend(str(x) for x in (adoc.get("extra") or []))
            lines.append(f"{akey}\t\t{' '.join(t for t in tokens if t != '')}")

        for pk, pv in (c.get("props") or {}).items():
            lines.append(f"{pk}\t\t{pv}")

        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


# ---------------------------------------------------------------------------
# 5. descr_sm_factions.txt
# ---------------------------------------------------------------------------


_DESCR_SM_FACTION_FIELD_ORDER: list[str] = [
    "shadowed_by",
    "shadowing",
    "spawns_on_revolt",
    "spawned_by",
    "spawned_on_event",
    "culture",
    "religion",
    "special_faction_type",
    "symbol",
    "rebel_symbol",
    "primary_colour",
    "secondary_colour",
    "tertiary_colour",
    "loading_logo",
    "standard_index",
    "logo_index",
    "small_logo_index",
    "triumph_value",
    "intro_movie",
    "victory_movie",
    "defeat_movie",
    "death_movie",
    "custom_battle_availability",
    "periods_unavailable_in_custom_battle",
    "horde_min_units",
    "horde_max_units",
    "horde_max_units_reduction_every_horde",
    "horde_unit_per_settlement_population",
    "horde_min_named_characters",
    "horde_max_percent_army_stack",
    "horde_disband_percent_on_settlement_capture",
    "horde_unit",
    "can_homeless",
    "can_sap",
    "prefers_naval_invasions",
    "can_have_princess",
    "has_family_tree",
]


def serialize_descr_sm_factions_text(doc: dict[str, Any]) -> str:
    """Serialize ``parse_descr_sm_factions_text`` output back to valid M2TW text."""
    if "factions" in doc and isinstance(doc["factions"], dict):
        factions = doc["factions"]
        order = _ordered_keys(factions, doc.get("factions_order"))
    else:
        factions = doc
        order = list(factions.keys())

    blocks: list[str] = []
    for key in order:
        f = factions[key]
        lines = [f"faction\t\t\t\t\t\t{f.get('faction', key)}"]
        for k in _ordered_keys(f, _DESCR_SM_FACTION_FIELD_ORDER):
            if k in ("faction", "record_sha256"):
                continue
            v = f[k]
            if k in ("primary_colour", "secondary_colour", "tertiary_colour") and isinstance(v, dict):
                lines.append(f"{k}\t\t\t\tred {int(v.get('r', 0))}, green {int(v.get('g', 0))}, blue {int(v.get('b', 0))}")
            elif isinstance(v, list):
                for item in v:
                    lines.append(f"{k}\t\t\t\t{item}")
            elif isinstance(v, bool):
                lines.append(f"{k}\t\t\t\t{'yes' if v else 'no'}")
            else:
                lines.append(f"{k}\t\t\t\t{v}")
        blocks.append("\n".join(lines))

    return ("\n\n".join(blocks) + "\n") if blocks else ""


# ---------------------------------------------------------------------------
# 6. descr_strat.txt
# ---------------------------------------------------------------------------


def serialize_descr_strat_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``descr_strat.txt`` dict back to valid M2TW text."""
    lines: list[str] = []
    if doc.get("campaign"):
        lines.append(f"campaign\t\t{doc['campaign']}")

    for sec in ("playable", "unlockable", "nonplayable"):
        items = doc.get(sec) or []
        if items:
            lines.append(sec)
            for item in items:
                lines.append(f"\t{item}")
            lines.append("end")
            lines.append("")

    if doc.get("start_date"):
        lines.append(f"start_date\t{doc['start_date']}")
    if doc.get("end_date"):
        lines.append(f"end_date\t{doc['end_date']}")
    if "timescale" in doc:
        lines.append(f"timescale\t{doc['timescale']}")

    opts = dict(doc.get("options") or {})
    script_entry = opts.pop("script", None)
    if opts.pop("campaign_script.txt", None):
        script_entry = script_entry or "campaign_script.txt"
    opt_order = [
        "random_persona_weights",
        "marian_reforms_activated",
        "marian_reforms_disabled",
        "rebelling_characters_active",
        "gladiator_uprising_disabled",
        "night_battles_enabled",
        "show_date_as_turns",
        "brigand_spawn_value",
        "pirate_spawn_value",
        "restrict_autoresolve",
        "free_upkeep_forts",
        "free_upkeep_forts_permanent",
        "unit_upkeep_multiplier",
        "unit_cost_multiplier",
        "building_cost_multiplier",
    ]
    for ok in _ordered_keys(opts, opt_order):
        ov = opts[ok]
        if ov is True:
            lines.append(str(ok))
        else:
            lines.append(f"{ok}\t{ov}")

    if doc.get("resources"):
        lines.append("")
        for res in doc["resources"]:
            lines.append(f"resource\t{res['type']},\t{int(res['x'])},\t{int(res['y'])}")

    factions = doc.get("factions") or {}
    for fkey in _ordered_keys(factions, doc.get("factions_order")):
        f = factions[fkey]
        lines.append("")
        ai_p = f", {f['ai_personality']}" if f.get("ai_personality") else ""
        lines.append(f"faction\t{f.get('faction', fkey)}{ai_p}")
        if f.get("ai_label"):
            lines.append(f"ai_label\t\t{f['ai_label']}")
        if f.get("dead_until_resurrected"):
            lines.append("dead_until_resurrected")
        if f.get("dead_until_emerged"):
            lines.append("dead_until_emerged")
        if f.get("re_emergent"):
            lines.append("re_emergent")
        if f.get("undiscovered"):
            lines.append("undiscovered")
        lines.append(f"denari\t\t{f.get('denari', 0)}")
        lines.append(f"denari_kings_purse\t{f.get('denari_kings_purse', 0)}")

        for s in f.get("settlements") or []:
            lines.append("settlement castle" if s.get("is_castle") else "settlement")
            lines.append("{")
            if s.get("level"):
                lines.append(f"\tlevel {s['level']}")
            if s.get("region"):
                lines.append(f"\tregion {s['region']}")
            lines.append(f"\tyear_founded {s.get('year_founded', 0)}")
            lines.append(f"\tpopulation {s.get('population', 0)}")
            if s.get("plan_set"):
                lines.append(f"\tplan_set {s['plan_set']}")
            if s.get("faction_creator"):
                lines.append(f"\tfaction_creator {s['faction_creator']}")
            for pk, pv in (s.get("props") or {}).items():
                lines.append(f"\t{pk} {pv}")
            for b in s.get("buildings") or []:
                lines.append("\tbuilding")
                lines.append("\t{")
                b_lvl = f" {b['level']}" if b.get("level") else ""
                lines.append(f"\t\ttype {b['type']}{b_lvl}")
                lines.append("\t}")
            lines.append("}")

        for c in f.get("characters") or []:
            parts: list[str] = []
            if c.get("sub_faction"):
                parts.append(f"sub_faction {c['sub_faction']}")
            parts.append(str(c.get("name", "")))
            parts.append(str(c.get("type", "")))
            if c.get("gender"):
                parts.append(str(c["gender"]))
            if c.get("is_leader"):
                parts.append("leader")
            if c.get("is_heir"):
                parts.append("heir")
            if c.get("age") is not None:
                parts.append(f"age {c['age']}")
            if c.get("x") is not None:
                parts.append(f"x {c['x']}")
            if c.get("y") is not None:
                parts.append(f"y {c['y']}")
            if c.get("portrait"):
                parts.append(f"portrait {c['portrait']}")
            if c.get("label"):
                parts.append(f"label {c['label']}")
            lines.append(f"character\t{', '.join(parts)}")
            if c.get("traits"):
                t_str = ", ".join(f"{t['trait']} {t['level']}" for t in c["traits"])
                lines.append(f"traits {t_str}")
            if c.get("ancillaries"):
                lines.append(f"ancillaries {', '.join(c['ancillaries'])}")
            if c.get("army"):
                lines.append("army")
                for u in c["army"]:
                    lines.append(
                        f"unit\t\t{u['unit']}\t\texp {int(u.get('exp', 0))} armour {int(u.get('armour', 0))} weapon_lvl {int(u.get('weapon_lvl', 0))}"
                    )

        for cr in f.get("character_records") or []:
            lines.append(f"character_record\t{cr}")
        for rel in f.get("relatives") or []:
            lines.append(f"relative\t\t\t{rel}")

    diplo = doc.get("diplomacy") or {}
    if any(diplo.get(k) for k in ("core_attitudes", "faction_relationships", "faction_standings")):
        lines.append("")
    for d in diplo.get("core_attitudes") or []:
        lines.append(f"core_attitudes\t{d['faction']}, {d['attitude']}\t\t{', '.join(d.get('targets') or [])}")
    for d in diplo.get("faction_relationships") or []:
        lines.append(f"faction_relationships\t{d['faction']}, {d['relationship']}\t\t{', '.join(d.get('targets') or [])}")
    for d in diplo.get("faction_standings") or []:
        lines.append(f"faction_standings\t{d['faction']}, {d['standing']}\t\t{', '.join(d.get('targets') or [])}")

    if doc.get("scripts"):
        lines.append("")
        for sc in doc["scripts"]:
            lines.append(f"script\t{sc}")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


# ---------------------------------------------------------------------------
# 7. export_descr_character_traits.txt
# ---------------------------------------------------------------------------


def serialize_character_traits_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``export_descr_character_traits.txt`` dict back to valid M2TW text."""
    lines: list[str] = []
    traits = doc.get("traits") or {}
    for tkey in _ordered_keys(traits, doc.get("traits_order")):
        t = traits[tkey]
        lines.append(f"Trait {t.get('trait', tkey)}")
        if t.get("characters"):
            lines.append(f"    Characters {', '.join(t['characters'])}")
        if t.get("anti_traits"):
            lines.append(f"    AntiTraits {', '.join(t['anti_traits'])}")
        if t.get("no_going_back_level") is not None:
            lines.append(f"    NoGoingBackLevel {t['no_going_back_level']}")
        if t.get("hidden"):
            lines.append("    Hidden")
        for lvl in t.get("levels") or []:
            lines.append(f"    Level {lvl['level']}")
            if lvl.get("description"):
                lines.append(f"        Description {lvl['description']}")
            if lvl.get("effects_description"):
                lines.append(f"        EffectsDescription {lvl['effects_description']}")
            if lvl.get("gain_message"):
                lines.append(f"        GainMessage {lvl['gain_message']}")
            if lvl.get("lose_message"):
                lines.append(f"        LoseMessage {lvl['lose_message']}")
            if lvl.get("epithet"):
                lines.append(f"        Epithet {lvl['epithet']}")
            lines.append(f"        Threshold {lvl.get('threshold', 0)}")
            for eff in lvl.get("effects") or []:
                lines.append(f"        Effect {eff['attribute']} {eff['value']}")
        lines.append("")

    triggers = doc.get("triggers") or {}
    for trkey in _ordered_keys(triggers, doc.get("triggers_order")):
        tr = triggers[trkey]
        lines.append(f"Trigger {tr.get('trigger', trkey)}")
        if tr.get("when_to_test"):
            lines.append(f"    WhenToTest {tr['when_to_test']}")
        for idx, cond in enumerate(tr.get("conditions") or []):
            prefix = "    Condition " if idx == 0 else "              "
            lines.append(f"{prefix}{cond}")
        for aff in tr.get("affects") or []:
            lines.append(f"    Affects {aff['trait']} {int(aff['points'])} Chance {int(aff['chance'])}")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


# ---------------------------------------------------------------------------
# 8. export_descr_ancillaries.txt
# ---------------------------------------------------------------------------


def serialize_ancillaries_text(doc: dict[str, Any]) -> str:
    """Serialize parsed ``export_descr_ancillaries.txt`` dict back to valid M2TW text."""
    lines: list[str] = []
    ancillaries = doc.get("ancillaries") or {}
    for akey in _ordered_keys(ancillaries, doc.get("ancillaries_order")):
        a = ancillaries[akey]
        lines.append(f"Ancillary {a.get('ancillary', akey)}")
        if a.get("type"):
            lines.append(f"    Type {a['type']}")
        lines.append(f"    Transferable {1 if a.get('transferable') else 0}")
        if a.get("unique"):
            lines.append("    Unique")
        if a.get("image"):
            lines.append(f"    Image {a['image']}")
        if a.get("exclude_cultures"):
            lines.append(f"    ExcludeCultures {', '.join(a['exclude_cultures'])}")
        if a.get("description"):
            lines.append(f"    Description {a['description']}")
        if a.get("effects_description"):
            lines.append(f"    EffectsDescription {a['effects_description']}")
        for eff in a.get("effects") or []:
            lines.append(f"    Effect {eff['attribute']} {eff['value']}")
        lines.append("")

    triggers = doc.get("triggers") or {}
    for trkey in _ordered_keys(triggers, doc.get("triggers_order")):
        tr = triggers[trkey]
        lines.append(f"Trigger {tr.get('trigger', trkey)}")
        if tr.get("when_to_test"):
            lines.append(f"    WhenToTest {tr['when_to_test']}")
        for idx, cond in enumerate(tr.get("conditions") or []):
            prefix = "    Condition " if idx == 0 else "              "
            lines.append(f"{prefix}{cond}")
        for acq in tr.get("acquire") or []:
            lines.append(f"    AcquireAncillary {acq['ancillary']} chance {int(acq['chance'])}")
        lines.append("")

    return "\n".join(lines).rstrip() + ("\n" if lines else "")


# ---------------------------------------------------------------------------
# 9. descr_mount.txt & export_units.txt (UTF-16LE BOM + CRLF)
# ---------------------------------------------------------------------------


def serialize_descr_mount_text(mounts: dict[str, dict[str, Any]]) -> str:
    """Serialize parsed ``descr_mount.txt`` dict back to valid M2TW text."""
    blocks: list[str] = []
    for key, mdoc in mounts.items():
        lines = [f"type            {mdoc.get('type', key)}"]
        for k, v in mdoc.items():
            if k in ("type", "record_sha256"):
                continue
            if isinstance(v, list):
                lines.append(f"{k:<16}{', '.join(str(x) for x in v)}")
            else:
                lines.append(f"{k:<16}{v}")
        blocks.append("\n".join(lines))
    return ("\n\n".join(blocks) + "\n") if blocks else ""


def serialize_export_units_bytes(
    entries_or_grouped: dict[str, Any],
    *,
    header: str = "¬ M2TW strings",
) -> bytes:
    """Serialize flat `{key: val}` or grouped `{dict_key: {name, descr, descr_short}}` to UTF-16LE BOM+CRLF."""
    flat: dict[str, str] = {}
    for k, v in entries_or_grouped.items():
        if isinstance(v, dict):
            if "name" in v:
                flat[k] = str(v["name"])
            if "descr" in v:
                flat[f"{k}_descr"] = str(v["descr"])
            if "descr_short" in v:
                flat[f"{k}_descr_short"] = str(v["descr_short"])
        else:
            flat[k] = str(v)
    return serialize_m2tw_kv_text(flat, header=header)
