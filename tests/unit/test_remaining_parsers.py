"""Unit tests for remaining M2TW rule & event parsers:
- descr_projectile.txt
- descr_engines.txt
- descr_formations.txt
- descr_campaign_ai_db.xml
- historic_events.txt
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from m2tw_indexer.parsers.battle_rules import (
    engines_from_json,
    engines_to_json,
    formations_from_json,
    formations_to_json,
    parse_engines_file,
    parse_engines_text,
    parse_formations_file,
    parse_formations_text,
    parse_projectile_file,
    parse_projectile_text,
    projectile_from_json,
    projectile_to_json,
    serialize_engines_file,
    serialize_engines_text,
    serialize_formations_file,
    serialize_formations_text,
    serialize_projectile_file,
    serialize_projectile_text,
)
from m2tw_indexer.parsers.campaign_ai_events import (
    campaign_ai_db_from_json,
    campaign_ai_db_to_json,
    historic_events_from_json,
    historic_events_to_json,
    parse_campaign_ai_db_file,
    parse_campaign_ai_db_text,
    parse_historic_events_file,
    parse_historic_events_text,
    serialize_campaign_ai_db_file,
    serialize_campaign_ai_db_text,
    serialize_historic_events_file,
    serialize_historic_events_text,
)

SAMPLE_PROJECTILE = """\
; Realistic M2TW descr_projectile.txt sample
delay arrow 0.0
delay flaming_arrow 0.25

projectile arrow
    damage                  0
    damage_to_troops        0
    radius                  0.1
    mass                    0.05
    area                    0.02
    accuracy_vs_units       0.06
    accuracy_vs_buildings   0.04
    accuracy_vs_towers      0.03
    min_angle               -60
    max_angle               70
    velocity                25.0 60.0
    display                 aimed
    flaming                 flaming_arrow
    affected_by_rain
    stuck
    model                   data\\models_missile\\arrow_lod0.cas, 40.0
    model                   data\\models_missile\\arrow_lod1.cas
    triangle
        texture             data\\textures\\arrow_trail.tga
        tail                0.5
        length              2.0
        colour              255 255 255 128
    end

projectile flaming_arrow
    damage                  4
    damage_to_troops        2
    radius                  0.15
    mass                    0.06
    fiery
    end_on_ground
    effect                  arrow_fire_trail
    effect_offset           0.1
    velocity                22.0 55.0
    model                   data\\models_missile\\flaming_arrow.cas
"""

SAMPLE_ENGINES = """\
; Realistic M2TW descr_engines.txt sample
type catapult
    culture                 northern_european
    class                   catapult
    variant                 standard
    engine_model_group      normal
    engine_skeleton         catapult_skeleton
    engine_bone_map         data\\siege_engines\\catapult_bonemap.txt
    engine_collision        data\\siege_engines\\catapult_col.cas
    engine_mesh             data\\siege_engines\\catapult_lod0.cas, 60.0
    engine_mesh             data\\siege_engines\\catapult_lod1.cas
    engine_push_point       -1.2 0.0 -2.5
    engine_station          crew_0 1.0 0.0 -1.5
    missile_pos             0.0 3.2 0.5
    pathfinding_data        none
    crew_animations
        idle                siege_idle
        fire                siege_fire, 1.0
    end

type catapult
    culture                 eastern_european
    class                   catapult
    variant                 eastern
    engine_model_group      normal
    engine_skeleton         catapult_skeleton
    engine_mesh             data\\siege_engines\\catapult_east.cas
    health                  120
"""

SAMPLE_FORMATIONS = """\
; Realistic M2TW descr_formations.txt sample
formation infantry_line
    formation_type          line
    priority                1.0
    max_width               120.0
    min_width               30.0
    depth                   4
    spacing                 1.5, 1.5
    line_priority           infantry, spear, missile
    block
        unit_type           infantry
        min_units           1
        max_units           8
        rank                1
        position            0.0, 0.0
        angle               0.0
    end
    block
        unit_type           missile
        min_units           0
        max_units           6
        rank                2
        position            0.0, -20.0
    end
end

formation cavalry_wedge
    formation_type          wedge
    priority                0.8
    allow_flank
    block wedge_main
        unit_type           cavalry
        min_units           2
        max_units           6
        spacing             2.0, 2.5
    end
end
"""

SAMPLE_CAMPAIGN_AI_DB_XML = """\
<?xml version="1.0" encoding="utf-8"?>
<root>
   <use_new_ai bool="true" />
   <max_turn_time float="1.5" />
   <diplomacy_params>
      <min_stance int="-100" />
      <max_stance int="100" />
      <ally_threshold float="0.75" />
   </diplomacy_params>
   <faction_ai_label name="default">
      <defend_decisions>
         <decision_entry priority="10" enabled="true">
            <min_entry garrison="0.5" />
            <max_entry garrison="2.0" />
         </decision_entry>
      </defend_decisions>
      <comment_note>Default AI label</comment_note>
   </faction_ai_label>
</root>
"""

SAMPLE_HISTORIC_EVENTS = """\
; Realistic M2TW historic_events.txt sample
event historic gunpowder_discovered
    date                    1310
    position                145, 92
    movie                   data\\fmv\\event\\gunpowder.bik
    image                   data\\ui\\events\\gunpowder.tga
    global_event

event historic mongol_invasion
    date                    1221 summer
    position                250, 110
    faction                 mongols
    requires_faction        england, france, hre

event plague_outbreak
    date                    1347 1351
    position                118, 84
    image                   data\\ui\\events\\plague.tga
"""


class TestRemainingParsers(unittest.TestCase):
    def test_projectile_parse_json_and_roundtrip(self) -> None:
        parsed = parse_projectile_text(SAMPLE_PROJECTILE)

        self.assertEqual(parsed["delays"], {"arrow": 0.0, "flaming_arrow": 0.25})
        self.assertEqual(parsed["order"], ["arrow", "flaming_arrow"])

        arrow = parsed["projectiles"]["arrow"]
        self.assertEqual(arrow["flaming_base"], "flaming_arrow")
        self.assertEqual(arrow["flags"], ["affected_by_rain", "stuck"])
        self.assertEqual(arrow["velocity"], [25.0, 60.0])
        self.assertEqual(arrow["display"], ["aimed"])
        self.assertEqual(arrow["models"][0]["path"], "data/models_missile/arrow_lod0.cas")
        self.assertEqual(arrow["models"][0]["lod_distance"], 40.0)
        self.assertEqual(arrow["triangle"]["texture"], "data/textures/arrow_trail.tga")
        self.assertEqual(arrow["triangle"]["colour"], [255.0, 255.0, 255.0, 128.0])

        json_str = projectile_to_json(parsed)
        self.assertEqual(projectile_from_json(json_str), parsed)

        serialized = serialize_projectile_text(parsed)
        reparsed = parse_projectile_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_projectile_text(reparsed), serialized)

        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "descr_projectile.txt"
            serialize_projectile_file(parsed, out_path)
            self.assertEqual(parse_projectile_file(out_path), parsed)

    def test_engines_parse_json_and_roundtrip(self) -> None:
        parsed = parse_engines_text(SAMPLE_ENGINES)

        self.assertEqual(parsed["order"], ["catapult:standard", "catapult:eastern"])
        std = parsed["engines"]["catapult:standard"]
        self.assertEqual(std["culture"], "northern_european")
        self.assertEqual(std["model_groups"]["normal"]["bone_map"], "data/siege_engines/catapult_bonemap.txt")
        self.assertEqual(std["model_groups"]["normal"]["meshes"][0]["lod_distance"], 60.0)
        self.assertEqual(std["crew_animations"], [
            {"action": "idle", "args": ["siege_idle"]},
            {"action": "fire", "args": ["siege_fire", "1.0"]},
        ])
        self.assertEqual(std["props"]["missile_pos"], [0.0, 3.2, 0.5])
        self.assertEqual(std["props"]["pathfinding_data"], "none")

        json_str = engines_to_json(parsed)
        self.assertEqual(engines_from_json(json_str), parsed)

        serialized = serialize_engines_text(parsed)
        reparsed = parse_engines_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_engines_text(reparsed), serialized)

        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "descr_engines.txt"
            serialize_engines_file(parsed, out_path)
            self.assertEqual(parse_engines_file(out_path), parsed)

    def test_formations_parse_json_and_roundtrip(self) -> None:
        parsed = parse_formations_text(SAMPLE_FORMATIONS)

        self.assertEqual(parsed["order"], ["infantry_line", "cavalry_wedge"])
        inf = parsed["formations"]["infantry_line"]
        self.assertEqual(inf["props"]["formation_type"], "line")
        self.assertEqual(inf["props"]["spacing"], [1.5, 1.5])
        self.assertEqual(inf["props"]["line_priority"], ["infantry", "spear", "missile"])
        self.assertEqual(len(inf["blocks"]), 2)
        self.assertEqual(inf["blocks"][0]["props"]["position"], [0.0, 0.0])

        cav = parsed["formations"]["cavalry_wedge"]
        self.assertEqual(cav["flags"], ["allow_flank"])
        self.assertEqual(cav["blocks"][0]["name"], "wedge_main")

        json_str = formations_to_json(parsed)
        self.assertEqual(formations_from_json(json_str), parsed)

        serialized = serialize_formations_text(parsed)
        reparsed = parse_formations_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_formations_text(reparsed), serialized)

        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "descr_formations.txt"
            serialize_formations_file(parsed, out_path)
            self.assertEqual(parse_formations_file(out_path), parsed)

    def test_campaign_ai_db_xml_parse_json_and_roundtrip(self) -> None:
        parsed = parse_campaign_ai_db_text(SAMPLE_CAMPAIGN_AI_DB_XML)

        self.assertEqual(parsed["root"]["tag"], "root")
        self.assertEqual(
            parsed["sections"],
            ["use_new_ai", "max_turn_time", "diplomacy_params", "faction_ai_label"],
        )
        self.assertEqual(parsed["element_count"], 13)

        children = parsed["root"]["children"]
        self.assertIs(children[0]["attribs"]["bool"], True)
        self.assertEqual(children[1]["attribs"]["float"], 1.5)
        self.assertEqual(children[3]["children"][1]["text"], "Default AI label")

        json_str = campaign_ai_db_to_json(parsed)
        self.assertEqual(campaign_ai_db_from_json(json_str), parsed)

        serialized = serialize_campaign_ai_db_text(parsed)
        reparsed = parse_campaign_ai_db_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_campaign_ai_db_text(reparsed), serialized)

        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "descr_campaign_ai_db.xml"
            serialize_campaign_ai_db_file(parsed, out_path)
            self.assertEqual(parse_campaign_ai_db_file(out_path), parsed)

    def test_historic_events_parse_json_and_roundtrip(self) -> None:
        parsed = parse_historic_events_text(SAMPLE_HISTORIC_EVENTS)

        self.assertEqual(
            parsed["order"],
            ["gunpowder_discovered", "mongol_invasion", "plague_outbreak"],
        )

        gp = parsed["events"]["gunpowder_discovered"]
        self.assertEqual(gp["category"], "historic")
        self.assertEqual(gp["date"], 1310)
        self.assertEqual(gp["position"], [145, 92])
        self.assertEqual(gp["flags"], ["global_event"])
        self.assertEqual(gp["props"]["movie"], "data/fmv/event/gunpowder.bik")
        self.assertEqual(gp["props"]["image"], "data/ui/events/gunpowder.tga")

        mongol = parsed["events"]["mongol_invasion"]
        self.assertEqual(mongol["date"], {"year": 1221, "season": "summer"})
        self.assertEqual(mongol["props"]["requires_faction"], ["england", "france", "hre"])

        plague = parsed["events"]["plague_outbreak"]
        self.assertEqual(plague["category"], "")
        self.assertEqual(plague["date"], [1347, 1351])

        json_str = historic_events_to_json(parsed)
        self.assertEqual(historic_events_from_json(json_str), parsed)

        serialized = serialize_historic_events_text(parsed)
        reparsed = parse_historic_events_text(serialized)
        self.assertEqual(reparsed, parsed)
        self.assertEqual(serialize_historic_events_text(reparsed), serialized)

        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "historic_events.txt"
            serialize_historic_events_file(parsed, out_path)
            self.assertEqual(parse_historic_events_file(out_path), parsed)


if __name__ == "__main__":
    unittest.main()
