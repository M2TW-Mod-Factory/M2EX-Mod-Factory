"""Atomic, table-driven semantic lookup database for M2TW voice events.

Queries ``factory.db`` (read-only) and ``m2ex-data-vault/objects/`` to extract
all 136 ``vocal`` event keys from ``data/export_descr_sounds_units_voice.txt``
(plus companion metadata from soldier voice, stratmap voice, and advice files),
enriches each key with curated medieval military semantics (EN + Traditional
Chinese templates), and writes ``m2ex-data-vault/manifests/voice_semantics.json``.
"""

from __future__ import annotations

import json
import sqlite3
from collections import defaultdict
from pathlib import Path
from typing import Any

from .parsers.sounds import parse_sounds_text

def _default_dev_root() -> Path:
    import os
    env_root = os.environ.get("M2EX_DEV_ROOT")
    if env_root:
        return Path(env_root).resolve()
    return Path(__file__).resolve().parents[4]


DEFAULT_FACTORY_DB = _default_dev_root() / "m2ex-data-vault" / "db" / "factory.db"
DEFAULT_VAULT_OBJECTS = _default_dev_root() / "m2ex-data-vault" / "objects"
DEFAULT_MANIFEST_PATH = _default_dev_root() / "m2ex-data-vault" / "manifests" / "voice_semantics.json"

UNITS_VOICE_REL_PATH = "data/export_descr_sounds_units_voice.txt"
COMPANION_VOICE_REL_PATHS = (
    "data/export_descr_sounds_soldier_voice.txt",
    "data/export_descr_sounds_stratmap_voice.txt",
    "data/export_descr_sounds_advice.txt",
)

VALID_CATEGORIES = frozenset({
    "group_order",
    "unit_order",
    "formation",
    "missile",
    "siege",
    "state_toggle",
    "reaction",
})

VALID_TONES = frozenset({
    "command",
    "urgent",
    "battle_cry",
    "confirm",
    "warning",
})


def _entry(
    category: str,
    tone: str,
    semantic_intent: str,
    en_templates: tuple[str, ...],
    zh_tw_templates: tuple[str, ...],
) -> dict[str, Any]:
    if category not in VALID_CATEGORIES:
        raise ValueError(f"Invalid category: {category!r}")
    if tone not in VALID_TONES:
        raise ValueError(f"Invalid tone: {tone!r}")
    return {
        "category": category,
        "tone": tone,
        "semantic_intent": semantic_intent,
        "en_templates": list(en_templates),
        "zh_tw_templates": list(zh_tw_templates),
    }


def _toggle_pair(
    base_intent: str,
    en_on: tuple[str, ...],
    en_off: tuple[str, ...],
    zh_on: tuple[str, ...],
    zh_off: tuple[str, ...],
    *,
    category: str = "state_toggle",
    tone_on: str = "command",
    tone_off: str = "confirm",
) -> tuple[dict[str, Any], dict[str, Any]]:
    return (
        _entry(category, tone_on, f"Enable {base_intent}.", en_on, zh_on),
        _entry(category, tone_off, f"Disable {base_intent}.", en_off, zh_off),
    )


_BARRAGE_ON, _BARRAGE_OFF = _toggle_pair(
    "continuous artillery or missile barrage mode",
    ("Sustained barrage! Keep the sky dark!", "Pour fire without pause!"),
    ("Cease the barrage! Hold your shots!", "End barrage! Conserve ammunition!"),
    ("持續齊射！莫讓敵軍喘息！", "火力壓制，持續轟擊！"),
    ("停止齊射！節省彈藥！", "解除齊射狀態，聽候命令！"),
)
_BRACE_ON, _BRACE_OFF = _toggle_pair(
    "bracing spears or pikes against an incoming charge",
    ("Brace for impact! Hold the line!", "Set spears! Stand firm against the charge!"),
    ("Stand at ease! Lower your spears!", "Break brace! Ready to advance!"),
    ("穩住陣腳！舉矛迎擊衝鋒！", "全軍戒備，準備抵禦衝擊！"),
    ("解除拒馬戒備！準備移動！", "收矛立定，聽候調遣！"),
)
_CANTABRIAN_ON, _CANTABRIAN_OFF = _toggle_pair(
    "Cantabrian circle skirmish cavalry maneuver",
    ("Form the Cantabrian circle! Keep riding and shooting!", "Wheel in a circle! Loose as you ride!"),
    ("Break the circle! Reform ranks!", "End Cantabrian circle! Hold steady!"),
    ("結成坎塔布連圓陣！騎射游擊！", "保持迴旋騎射，莫要停步！"),
    ("解除坎塔布連圓陣！重整隊形！", "停止繞圈射擊，歸隊集結！"),
)
_CHANT_ON, _CHANT_OFF = _toggle_pair(
    "religious or battle chanting to inspire morale",
    ("Raise the war chant! Let God hear our resolve!", "Sing out, brothers! Strike fear into the foe!"),
    ("Silence the chant! Keep your breath for the fight!", "Quiet in the ranks! Eyes forward!"),
    ("高唱戰歌！振奮軍心！", "齊聲祝禱，震懾敵膽！"),
    ("停止吟唱！保持肅靜！", "收聲斂氣，專注戰陣！"),
)
_COW_ON, _COW_OFF = _toggle_pair(
    "loading diseased cow carcasses for siege bombardment",
    ("Load the rotting carcasses! Let pestilence rain upon them!", "Prepare the foul payload for the engines!"),
    ("Clear the carcasses! Switch to standard shot!", "Unload the diseased beasts!"),
    ("裝填瘟疫病畜！讓疫病降臨敵城！", "準備腐畜彈藥，準備拋射！"),
    ("撤下病畜彈藥！改裝常規石彈！", "停止裝填疫畜，恢復一般彈藥！"),
)
_ENGAGE_AT_WILL_ON, _ENGAGE_AT_WILL_OFF = _toggle_pair(
    "autonomous melee engagement at will",
    ("Engage at will! Strike any foe within reach!", "Free to engage! Cut them down as they come!"),
    ("Hold your blades! Do not engage without orders!", "Cease free engagement! Hold formation!"),
    ("自由接戰！見敵即斬！", "准許自主迎敵，切莫放過！"),
    ("停止自由接戰！嚴守軍令！", "收斂兵鋒，未奉將令不得擅戰！"),
)
_EXPLOSIVE_ON, _EXPLOSIVE_OFF = _toggle_pair(
    "explosive or Greek-fire siege ammunition",
    ("Load explosive shot! Shatter their ranks with fire!", "Ready the powder and firepots!"),
    ("Switch off explosive shot! Return to solid stone!", "Stow the firepots! Standard shot only!"),
    ("裝填爆裂火彈！焚毀敵陣！", "改用爆炸彈藥，準備轟擊！"),
    ("停用爆裂彈藥！換回實心石彈！", "收起火藥彈，恢復普通砲彈！"),
)
_FIRE_AT_WILL_ON, _FIRE_AT_WILL_OFF = _toggle_pair(
    "autonomous missile fire at will",
    ("Fire at will! Loose on any target in range!", "Nock and loose as you see fit!"),
    ("Hold your fire! Wait for my command!", "Cease firing at will! Save your shafts!"),
    ("自由射擊！敵入射程即放箭！", "准許自主放箭，壓制敵軍！"),
    ("停止自由射擊！聽我號令再放！", "收弓停射，節省箭矢！"),
)
_FLAMING_ON, _FLAMING_OFF = _toggle_pair(
    "flaming arrows or incendiary ammunition",
    ("Light the arrows! Bring fire upon them!", "Flaming shot! Burn their banners and engines!"),
    ("Douse the flames! Standard arrows!", "Extinguish the pitch! Cold iron only!"),
    ("點燃火箭！讓烈火吞噬敵軍！", "換裝燃燒彈藥，準備火攻！"),
    ("熄滅火頭！改回普通箭矢！", "停用火箭，節省火油！"),
)
_GUARD_ON, _GUARD_OFF = _toggle_pair(
    "guard mode to hold formation and avoid pursuit",
    ("Guard mode! Hold your ground and do not pursue!", "Keep ranks tight! Let none break formation to chase!"),
    ("Drop guard! Pursue the enemy if they break!", "Release guard stance! Ready to press the attack!"),
    ("開啟固守模式！切勿擅自追擊！", "嚴守陣線，敵退亦不可輕追！"),
    ("解除固守模式！隨時準備追擊！", "放開陣腳約束，準備乘勝追擊！"),
)
_HIDE_ON, _HIDE_OFF = _toggle_pair(
    "concealment and ambush stance",
    ("Stay low and silent! Conceal yourselves in the cover!", "Hide in the brush! Wait for the ambush!"),
    ("Step out of cover! Show our steel!", "Break concealment! Ready to strike!"),
    ("隱蔽身形！靜待伏擊良機！", "潛伏林間草莽，切莫暴露行蹤！"),
    ("現身列陣！準備出擊！", "解除隱蔽，亮出兵刃！"),
)
_HOLD_POS_ON, _HOLD_POS_OFF = _toggle_pair(
    "holding current ground without advancing",
    ("Hold this position! Not one step back!", "Stand fast on this ground!"),
    ("Release position! Prepare to maneuver!", "Free to advance from this post!"),
    ("死守此地！寸步不退！", "堅守當前陣地，穩住防線！"),
    ("解除原地固守！準備機動！", "撤除駐守限制，聽候調動！"),
)
_LINE_ON, _LINE_OFF = _toggle_pair(
    "linear battle formation",
    ("Dress the line! Shoulder to shoulder!", "Form a steady battle line!"),
    ("Break the line! Prepare for open order!", "Release line formation!"),
    ("列成戰線！肩並肩穩步推進！", "整齊戰線，準備迎敵！"),
    ("解散戰線隊形！準備變陣！", "解除線列陣型！"),
)
_PHALANX_ON, _PHALANX_OFF = _toggle_pair(
    "dense pike phalanx formation",
    ("Lower pikes! Form the phalanx!", "Lock shields and level pikes! None shall pass!"),
    ("Raise pikes! Break the phalanx!", "Disengage phalanx! Move freely!"),
    ("放平長槍！結成密集方陣！", "長槍如林，結陣禦敵！"),
    ("收起長槍！解除方陣！", "散開密集方陣，恢復機動作戰！"),
)
_ROCK_ON, _ROCK_OFF = _toggle_pair(
    "stone or boulder ammunition for siege engines",
    ("Load heavy stones! Batter their walls!", "Ready the boulders! Smash the masonry!"),
    ("Stop loading stones! Stand by!", "Clear the stone shot!"),
    ("裝填巨石！轟垮敵軍城牆！", "換裝石彈，準備砸毀防線！"),
    ("停止裝填石彈！待命！", "撤下石彈，聽候下一步指令！"),
)
_SCHILTROM_ON, _SCHILTROM_OFF = _toggle_pair(
    "circular schiltrom spear wall against cavalry",
    ("Form the schiltrom! Spears out on all sides!", "Ring of steel! Defend every flank!"),
    ("Break the schiltrom! Reform ranks!", "Stand down from the spear ring!"),
    ("結成圓形槍陣！四面禦敵！", "長矛朝外成環，防範騎兵突襲！"),
    ("解除圓陣！重整行軍隊形！", "散開槍環，準備移動！"),
)
_SKIRMISH_ON, _SKIRMISH_OFF = _toggle_pair(
    "skirmish mode to evade melee contact",
    ("Skirmish mode! Keep distance and harry the foe!", "Fall back if they charge! Pepper them from afar!"),
    ("Stand your ground! End skirmish withdrawal!", "Hold fast! No more falling back!"),
    ("開啟散兵游擊！保持距離牽制敵軍！", "敵進我退，持續騷擾射擊！"),
    ("關閉散兵模式！準備正面迎敵！", "停止後撤迴避，穩住陣腳！"),
)
_STAKES_ON, _STAKES_OFF = _toggle_pair(
    "deploying sharpened anti-cavalry wooden stakes",
    ("Plant the stakes! Let their horsemen impale themselves!", "Drive the sharpened stakes into the earth!"),
    ("Leave the stakes! Prepare to move out!", "Abandon the stake line! Advance!"),
    ("布設拒馬木樁！阻擋敵軍騎兵！", "將削尖木樁釘入地面，構築防線！"),
    ("撤離木樁陣地！準備推進！", "放棄拒馬防線，隨軍前進！"),
)
_WEDGE_ON, _WEDGE_OFF = _toggle_pair(
    "cavalry wedge formation for shock breakthrough",
    ("Form the wedge! Drive straight through their center!", "Point the lance! Wedge formation!"),
    ("Break the wedge! Reform the squadron!", "Spread out from the wedge!"),
    ("結成楔形突擊陣！直貫敵陣中堅！", "騎兵聚成鋒矢，準備衝陣！"),
    ("解除楔形陣！重整騎兵隊列！", "散開突擊鋒矢，歸隊集結！"),
)


VOICE_SEMANTIC_TABLE: dict[str, dict[str, Any]] = {
    # --- Group lifecycle & selection ---
    "Group_Created": _entry(
        "group_order", "confirm",
        "Confirm creation of a new tactical unit group.",
        ("Group formed and awaiting your command, my lord!", "The banners are united under one command!"),
        ("編組完成，靜候將軍號令！", "各部已匯聚旗下，隨時聽令！"),
    ),
    "Group_Disbanded": _entry(
        "group_order", "confirm",
        "Confirm disbanding of a tactical unit group.",
        ("Group disbanded; units await individual orders.", "The formation is dissolved, commander."),
        ("編組已解散，各隊分別待命！", "軍陣已撤編，聽候個別調遣！"),
    ),
    "Group_Drop": _entry(
        "group_order", "confirm",
        "Confirm group dropping equipment or halting current group task.",
        ("Group dropping gear and standing ready!", "Task dropped! Awaiting fresh orders for the group!"),
        ("全組卸下負重，就地待命！", "已中止當前作業，請下達新令！"),
    ),
    "Group_Select": _entry(
        "group_order", "confirm",
        "Acknowledge selection of a mixed or general tactical group.",
        ("Battle group ready! Your orders, commander?", "All banners present and awaiting your word!"),
        ("主力編隊已就緒，請將軍示下！", "全組將士聽候調遣！"),
    ),
    "Group_Select_Cavalry": _entry(
        "group_order", "confirm",
        "Acknowledge selection of a cavalry group.",
        ("Horsemen ready in the saddle, my lord!", "The cavalry wing awaits your charge!"),
        ("騎兵編隊已備鞍待命！", "鐵騎整裝待發，只待衝鋒號令！"),
    ),
    "Group_Select_Engines": _entry(
        "group_order", "confirm",
        "Acknowledge selection of a siege engine or artillery group.",
        ("Siege engines manned and ready to batter!", "Artillery crews standing by at the ropes!"),
        ("攻城器械編隊已就位！", "砲手與工兵待命中，隨時開火！"),
    ),
    "Group_Select_Infantry": _entry(
        "group_order", "confirm",
        "Acknowledge selection of an infantry group.",
        ("Infantry companies formed and ready, sir!", "Foot soldiers standing firm, awaiting orders!"),
        ("步兵編隊列陣完畢，聽候號令！", "步卒整隊完畢，請將軍下令！"),
    ),
    "Group_Select_Missiles": _entry(
        "group_order", "confirm",
        "Acknowledge selection of a missile or ranged group.",
        ("Archers and missile troops ready to loose!", "Ranged companies nocked and awaiting targets!"),
        ("遠程編隊已張弓待發！", "弓弩手準備就緒，請指明目標！"),
    ),

    # --- Group orders ---
    "Group_Order_Attack": _entry(
        "group_order", "battle_cry",
        "Order the entire group to attack the enemy.",
        ("All banners, advance and strike the foe!", "Sound the attack! Forward together!"),
        ("全組進攻！迎擊敵軍！", "三軍齊進，殺敵建功！"),
    ),
    "Group_Order_Attack_Fast": _entry(
        "group_order", "battle_cry",
        "Order the entire group to charge rapidly into combat.",
        ("Charge at full speed! Sweep them from the field!", "Double-time into battle! Give no quarter!"),
        ("全組疾速衝鋒！踏破敵陣！", "加速突擊！莫讓敵軍站穩腳跟！"),
    ),
    "Group_Order_Halt": _entry(
        "group_order", "command",
        "Order the group to halt immediately.",
        ("Halt the column! Stand fast!", "Hold! All companies, stop where you stand!"),
        ("全組止步！就地立定！", "停下前進！各部原地戒備！"),
    ),
    "Group_Order_Missile_Attack": _entry(
        "group_order", "command",
        "Order the group to engage the target with missile fire.",
        ("Missile companies, bring fire on that target!", "Loose volleys upon the enemy line!"),
        ("遠程部隊，齊射目標！", "放箭壓制敵陣！"),
    ),
    "Group_Order_Missile_Attack_Fast": _entry(
        "group_order", "urgent",
        "Order the group to double-time into range and fire rapidly.",
        ("Run into bowshot and loose at once!", "Hasten and rain shafts upon them!"),
        ("全速搶佔射程！立即放箭！", "跑步前進，搶先齊射！"),
    ),
    "Group_Order_Move": _entry(
        "group_order", "confirm",
        "Order the group to march to a designated position.",
        ("Marching as ordered, commander!", "Advance in good order! Keep the banners aligned!"),
        ("全組開拔！依令推進！", "整隊前進，保持陣形！"),
    ),
    "Group_Order_Move_Fast": _entry(
        "group_order", "urgent",
        "Order the group to run or double-march to a position.",
        ("Double-time, men! Move with haste!", "Run! We must reach that ground before the foe!"),
        ("全組急行軍！加速搶佔陣地！", "跑步前進！莫要延誤戰機！"),
    ),
    "Group_Order_Rally": _entry(
        "group_order", "battle_cry",
        "Order the group to rally and restore morale.",
        ("Rally to the standards! Do not falter!", "Stand together, brothers! Hold the field!"),
        ("向軍旗集結！重振旗鼓！", "莫要潰散！隨我重整陣勢！"),
    ),
    "Group_Order_Retreat": _entry(
        "group_order", "urgent",
        "Order the group to withdraw or retreat from battle.",
        ("Sound the retreat! Fall back in order!", "Withdraw at once! Save the companies!"),
        ("鳴金收兵！全組有序撤退！", "速速後撤！保全實力！"),
    ),

    # --- Group & unit formations ---
    "Group_Formation_Cavalry_First_3_Lines": _entry(
        "formation", "confirm",
        "Arrange group with cavalry deployed in the first three lines.",
        ("Cavalry to the van, three ranks deep!", "Horsemen take the front three lines!"),
        ("騎兵居前，列成三線陣勢！", "精騎前置三列，準備迎敵！"),
    ),
    "Group_Formation_Cavalry_Screen": _entry(
        "formation", "confirm",
        "Arrange group with a screening cavalry vanguard ahead.",
        ("Cavalry screen forward! Guard the main body!", "Spread the horsemen ahead as a screen!"),
        ("騎兵前出掩護！組成偵察警戒線！", "輕騎展開前哨，護衛主力！"),
    ),
    "Group_Formation_Column": _entry(
        "formation", "confirm",
        "Arrange group into a marching column.",
        ("Form column for the march!", "Into column, men! Follow the lead banner!"),
        ("變換縱隊！準備長途行軍！", "列成行軍縱隊，依序前進！"),
    ),
    "Group_Formation_Double_Line": _entry(
        "formation", "confirm",
        "Arrange group into a two-line battle formation.",
        ("Form the double battle line!", "Two lines deep! Support the vanguard!"),
        ("結成雙線戰陣！前後呼應！", "列成二線橫陣，穩固防線！"),
    ),
    "Group_Formation_Infantry_First_3_Lines": _entry(
        "formation", "confirm",
        "Arrange group with infantry deployed in the first three lines.",
        ("Infantry to the front, three lines deep!", "Footmen take the van! Shields forward!"),
        ("步兵居前，列成三線陣型！", "重步兵佔據前三線，穩住中軍！"),
    ),
    "Group_Formation_Missile_First_3_lines": _entry(
        "formation", "confirm",
        "Arrange group with missile troops deployed in the first three lines.",
        ("Archers to the front three lines! Clear the field of fire!", "Missile troops forward in three ranks!"),
        ("弓弩手居前，列成三線射擊陣！", "遠程部隊前置三列，準備齊射！"),
    ),
    "Group_Formation_Single_Line": _entry(
        "formation", "confirm",
        "Arrange group into a single broad battle line.",
        ("Stretch into a single battle line!", "One long line! Guard both flanks!"),
        ("展開單線橫陣！拉寬正面防線！", "全組一字排開，嚴防側翼！"),
    ),
    "Group_Formation_Sorted_Double_Line": _entry(
        "formation", "confirm",
        "Arrange group into a class-sorted double battle line.",
        ("Sorted double line! Heavy foot forward, reserves behind!", "Dress the sorted double line!"),
        ("依兵種列成雙線戰陣！精銳居前！", "整編雙線陣型，各司其職！"),
    ),
    "Group_Formation_Sorted_Line": _entry(
        "formation", "confirm",
        "Arrange group into a class-sorted single battle line.",
        ("Sorted battle line! Take your proper stations!", "Form the sorted line by arms and rank!"),
        ("依兵種序列表成單線戰陣！", "各部按序列位，結成整齊橫陣！"),
    ),
    "Group_State_Formation_Loose": _entry(
        "formation", "confirm",
        "Order the group to spread into loose, open order.",
        ("Open ranks! Loose formation against their missiles!", "Spread out, men! Give yourselves room!"),
        ("全組散開隊形！減少箭雨傷亡！", "拉開間距，採疏散陣型！"),
    ),
    "Group_State_Formation_Tight": _entry(
        "formation", "confirm",
        "Order the group to close into tight, dense order.",
        ("Close ranks! Shoulder to shoulder!", "Tighten the formation! Lock shields!"),
        ("全組收緊隊形！緊密靠攏！", "縮短間距，結成密集戰陣！"),
    ),
    "Unit_State_Formation_Loose": _entry(
        "formation", "confirm",
        "Order the unit to spread into loose, open order.",
        ("Open order! Spread the ranks!", "Loose formation! Dodge their volleys!"),
        ("散開隊形！拉開兵員間距！", "採疏散陣型，規避敵軍火力！"),
    ),
    "Unit_State_Formation_Tight": _entry(
        "formation", "confirm",
        "Order the unit to close into tight, dense order.",
        ("Close up! Tight formation!", "Pack the ranks tight, men!"),
        ("收緊隊形！肩並肩靠攏！", "結成密集陣型，準備接戰！"),
    ),

    # --- Group state toggles ---
    "Group_State_Barrage_Off": _BARRAGE_OFF,
    "Group_State_Barrage_On": _BARRAGE_ON,
    "Group_State_Brace_Off": _BRACE_OFF,
    "Group_State_Brace_On": _BRACE_ON,
    "Group_State_Cantabrian_Off": _CANTABRIAN_OFF,
    "Group_State_Cantabrian_On": _CANTABRIAN_ON,
    "Group_State_Chant_Off": _CHANT_OFF,
    "Group_State_Chant_On": _CHANT_ON,
    "Group_State_Cow_Off": _COW_OFF,
    "Group_State_Cow_On": _COW_ON,
    "Group_State_Engage_At_Will_Off": _ENGAGE_AT_WILL_OFF,
    "Group_State_Engage_At_Will_On": _ENGAGE_AT_WILL_ON,
    "Group_State_Explosive_Off": _EXPLOSIVE_OFF,
    "Group_State_Explosive_On": _EXPLOSIVE_ON,
    "Group_State_Fire_At_Will_Off": _FIRE_AT_WILL_OFF,
    "Group_State_Fire_At_Will_On": _FIRE_AT_WILL_ON,
    "Group_State_Flaming_Off": _FLAMING_OFF,
    "Group_State_Flaming_On": _FLAMING_ON,
    "Group_State_Guard_Off": _GUARD_OFF,
    "Group_State_Guard_On": _GUARD_ON,
    "Group_State_Hold_Position_Off": _HOLD_POS_OFF,
    "Group_State_Hold_Position_On": _HOLD_POS_ON,
    "Group_State_Line_Off": _LINE_OFF,
    "Group_State_Line_On": _LINE_ON,
    "Group_State_Phalanx_Off": _PHALANX_OFF,
    "Group_State_Phalanx_On": _PHALANX_ON,
    "Group_State_Rock_Off": _ROCK_OFF,
    "Group_State_Rock_On": _ROCK_ON,
    "Group_State_Schiltrom_Off": _SCHILTROM_OFF,
    "Group_State_Schiltrom_On": _SCHILTROM_ON,
    "Group_State_Skirmish_Off": _SKIRMISH_OFF,
    "Group_State_Skirmish_On": _SKIRMISH_ON,
    "Group_State_Stakes_Off": _STAKES_OFF,
    "Group_State_Stakes_On": _STAKES_ON,
    "Group_State_Wedge_Off": _WEDGE_OFF,
    "Group_State_Wedge_On": _WEDGE_ON,

    # --- Unit orders ---
    "Unit_Attack": _entry(
        "unit_order", "battle_cry",
        "Order a single unit to attack an enemy target.",
        ("At them, lads! Strike true!", "Forward! Cut down the foe!"),
        ("殺啊！迎擊敵軍！", "聽我號令，正面突擊！"),
    ),
    "Unit_Attack_Fast": _entry(
        "unit_order", "battle_cry",
        "Order a single unit to charge rapidly into melee.",
        ("Charge! Ride them down!", "Full speed into the breach! For glory!"),
        ("全速衝鋒！踏碎敵陣！", "疾馳殺敵，一鼓作氣！"),
    ),
    "Unit_Halt": _entry(
        "unit_order", "command",
        "Order a single unit to halt immediately.",
        ("Halt! Stand where you are!", "Whoa! Hold your ground!"),
        ("止步！原地立定！", "停下！穩住隊列！"),
    ),
    "Unit_Move": _entry(
        "unit_order", "confirm",
        "Order a single unit to march to a target location.",
        ("Marching to the post, my lord!", "Move out! Keep steady pace!"),
        ("遵命開拔！穩步前進！", "全隊依令移動！"),
    ),
    "Unit_Move_Fast": _entry(
        "unit_order", "urgent",
        "Order a single unit to run or double-time to a location.",
        ("Double-time! Move quickly!", "Run, men! Make haste to that position!"),
        ("跑步前進！火速趕往陣地！", "急行軍！莫要落後！"),
    ),
    "Unit_Rally": _entry(
        "unit_order", "battle_cry",
        "Order a wavering unit to rally and return to the fight.",
        ("Rally! Stand your ground, cowards no more!", "Back to the banner! Hold fast!"),
        ("重整旗鼓！莫做逃兵！", "歸隊集結！與敵決一死戰！"),
    ),
    "Unit_Retreat": _entry(
        "unit_order", "urgent",
        "Order a single unit to retreat or withdraw.",
        ("Fall back! Withdraw from the fight!", "Retreat! Keep together as you pull back!"),
        ("速速撤退！脫離接觸！", "向後撤離，切勿潰散！"),
    ),
    "Unit_Select": _entry(
        "unit_order", "confirm",
        "Acknowledge selection of a unit on the battlefield.",
        ("Ready for your command, sir!", "At your service, commander!"),
        ("本隊待命中，請將軍示下！", "將士已就緒，隨時聽令！"),
    ),

    # --- Reactions ---
    "Unit_Completed": _entry(
        "reaction", "confirm",
        "Report that the unit has completed its assigned order or movement.",
        ("Position reached, my lord! Awaiting further orders.", "Order complete, commander!"),
        ("已抵達指定位置，請下達下一步指令！", "任務完成，原地待命！"),
    ),
    "Unit_Error": _entry(
        "reaction", "warning",
        "Report that the unit cannot execute the requested order.",
        ("We cannot do that, sir! The way is blocked!", "Impossible order, commander!"),
        ("無法執行此令！前方受阻！", "辦不到啊將軍，請另行下令！"),
    ),
    "Unit_Generic": _entry(
        "reaction", "confirm",
        "Generic battlefield acknowledgement or idle unit response.",
        ("Aye, commander!", "Standing ready!"),
        ("遵命！", "隨時準備迎戰！"),
    ),
    "Unit_Under_Attack": _entry(
        "reaction", "urgent",
        "Alert the commander that the unit is currently under attack.",
        ("We are under attack! Hold the line!", "The enemy is upon us! Aid us!"),
        ("我軍正遭敵軍襲擊！請求支援！", "敵人殺過來了！穩住防線！"),
    ),
    "Unit_State_Ammo_Depleted": _entry(
        "reaction", "warning",
        "Warn that the unit has completely run out of ammunition.",
        ("Out of ammunition! Nothing left to loose!", "Our quivers are empty, commander!"),
        ("彈藥已耗盡！已無箭矢可射！", "箭囊空了！無法繼續射擊！"),
    ),
    "Unit_State_Ammo_Low": _entry(
        "reaction", "warning",
        "Warn that the unit is running low on ammunition.",
        ("Running low on shafts! Make every shot count!", "Ammunition is dwindling, sir!"),
        ("彈藥將盡！請斟酌使用！", "箭矢所剩無幾，將軍！"),
    ),

    # --- Missile commands ---
    "Unit_Missile_Aim": _entry(
        "missile", "command",
        "Order missile troops to take aim at a target.",
        ("Take aim! Wait for the mark!", "Draw and sight your targets!"),
        ("瞄準目標！準備放箭！", "拉滿弓弦，鎖定敵陣！"),
    ),
    "Unit_Missile_Fire": _entry(
        "missile", "battle_cry",
        "Order missile troops to loose their volley.",
        ("Loose! Rain death upon them!", "Fire! Let the volley fly!"),
        ("放箭！齊射敵軍！", "開火！讓箭雨傾瀉而下！"),
    ),
    "Unit_Missile_Move_Into_Range": _entry(
        "missile", "confirm",
        "Order missile troops to march into firing range.",
        ("Advancing into bowshot!", "Moving forward until we have the range!"),
        ("推進至射程之內！", "向前移動，準備進入射擊距離！"),
    ),
    "Unit_Missile_Move_Into_Range_Fast": _entry(
        "missile", "urgent",
        "Order missile troops to run into firing range quickly.",
        ("Double-time into range! Hurry!", "Run forward and get within shot!"),
        ("跑步進入射程！搶佔先機！", "火速前壓至可射擊距離！"),
    ),
    "Unit_Missile_Ready": _entry(
        "missile", "confirm",
        "Report that missile troops are loaded and ready to fire.",
        ("Bows drawn and ready, sir!", "Loaded and awaiting your word to loose!"),
        ("弓弩已上弦，隨時可以放箭！", "裝填完畢，靜候開火號令！"),
    ),

    # --- Siege equipment orders ---
    "Unit_Ladder_Attack": _entry(
        "siege", "battle_cry",
        "Order unit to storm the walls using siege ladders.",
        ("Up the ladders! Take the battlements!", "Scale the walls! Over the parapet!"),
        ("架梯登城！奪取城頭！", "攀上雲梯！殺上城牆！"),
    ),
    "Unit_Ladder_Drop": _entry(
        "siege", "confirm",
        "Order unit to drop carried siege ladders.",
        ("Drop the ladders! Hands to your weapons!", "Leave the ladders where they lie!"),
        ("放下雲梯！拔出兵器作戰！", "棄梯待命！準備肉搏！"),
    ),
    "Unit_Ladder_Start": _entry(
        "siege", "confirm",
        "Order unit to pick up and carry siege ladders.",
        ("Shoulder the ladders! Forward to the walls!", "Lift the ladders and advance!"),
        ("扛起雲梯！向城牆推進！", "抬起攻城梯，隨隊前進！"),
    ),
    "Unit_Ladder_Use": _entry(
        "siege", "command",
        "Order unit to place and climb siege ladders against a wall.",
        ("Set the ladders against the wall and climb!", "Plant the ladders! Up you go!"),
        ("將雲梯架上城牆！準備攀登！", "立穩雲梯，依序登城！"),
    ),
    "Unit_Ram_Attack": _entry(
        "siege", "battle_cry",
        "Order unit to advance with the battering ram to attack.",
        ("Drive the ram forward! Smash their gate!", "Push the ram! Break their defenses!"),
        ("推撞城門車前進！撞開敵關！", "全力推進衝車！破門而入！"),
    ),
    "Unit_Ram_Attack_Walls": _entry(
        "siege", "battle_cry",
        "Order unit to batter the enemy walls or gatehouse with the ram.",
        ("Batter the walls! Bring down their stone!", "Strike the gatehouse with all your might!"),
        ("猛撞城牆與門樓！轟垮敵防！", "用衝車重擊城垣！"),
    ),
    "Unit_Ram_Drop": _entry(
        "siege", "confirm",
        "Order unit to abandon or drop the battering ram.",
        ("Leave the ram! Stand ready to fight!", "Drop the ram and draw steel!"),
        ("棄置衝車！拔刃迎敵！", "撤離衝車，轉入步戰！"),
    ),
    "Unit_Ram_Ramming": _entry(
        "siege", "battle_cry",
        "Crew actively swinging the battering ram against the target.",
        ("Heave! Strike again! Shatter the timber!", "One more blow! The gate is giving way!"),
        ("用力撞擊！再來一下！城門快裂開了！", "齊心發力！撞碎敵門！"),
    ),
    "Unit_Ram_Start": _entry(
        "siege", "confirm",
        "Order unit to man and begin pushing a battering ram.",
        ("Man the ram! Put your backs into it!", "Take hold of the battering ram and advance!"),
        ("接管衝車！準備推向城門！", "各就各位，推起攻城衝車！"),
    ),
    "Unit_Ram_Start_Walls": _entry(
        "siege", "confirm",
        "Order unit to wheel the battering ram toward the walls.",
        ("Roll the ram toward the walls!", "Advance the ram to the masonry!"),
        ("將衝車推向城牆！", "推進衝車接近敵方城垣！"),
    ),
    "Unit_Ram_Use": _entry(
        "siege", "command",
        "Order unit to position and operate the battering ram.",
        ("Bring the ram to bear on the gate!", "Set the ram and begin the battering!"),
        ("架好衝車，開始撞門！", "操縱衝車對準目標！"),
    ),
    "Unit_Siege_Tower_Attack": _entry(
        "siege", "battle_cry",
        "Order unit to assault the battlements from a siege tower.",
        ("Push the tower to the wall and storm across!", "Drop the drawbridge! Take the wall!"),
        ("推進攻城塔！殺上城頭！", "放下跳板，搶佔城牆！"),
    ),
    "Unit_Siege_Tower_Drop": _entry(
        "siege", "confirm",
        "Order unit to leave or disengage from the siege tower.",
        ("Step away from the tower! Reform on the ground!", "Leave the siege tower!"),
        ("撤離攻城塔！地面集結！", "離開塔樓，聽候新令！"),
    ),
    "Unit_Siege_Tower_Start": _entry(
        "siege", "confirm",
        "Order unit to man and push a siege tower forward.",
        ("Man the siege tower! Roll it forward!", "Put your shoulders to the tower, men!"),
        ("接管攻城塔！合力向前推進！", "推起攻城高塔，直逼城下！"),
    ),
    "Unit_Siege_Tower_Use": _entry(
        "siege", "command",
        "Order unit to dock and deploy the siege tower against the wall.",
        ("Dock the tower against the parapet!", "Bring the siege tower flush to the wall!"),
        ("將攻城塔靠緊城牆！準備接戰！", "固定攻城塔，準備放橋登城！"),
    ),

    # --- Unit state toggles ---
    "Unit_State_Barrage_Off": _BARRAGE_OFF,
    "Unit_State_Barrage_On": _BARRAGE_ON,
    "Unit_State_Brace_Off": _BRACE_OFF,
    "Unit_State_Brace_On": _BRACE_ON,
    "Unit_State_Cantabrian_Off": _CANTABRIAN_OFF,
    "Unit_State_Cantabrian_On": _CANTABRIAN_ON,
    "Unit_State_Chant_Off": _CHANT_OFF,
    "Unit_State_Chant_On": _CHANT_ON,
    "Unit_State_Cow_Off": _COW_OFF,
    "Unit_State_Cow_On": _COW_ON,
    "Unit_State_Engage_At_Will_Off": _ENGAGE_AT_WILL_OFF,
    "Unit_State_Engage_At_Will_On": _ENGAGE_AT_WILL_ON,
    "Unit_State_Fire_At_Will_Off": _FIRE_AT_WILL_OFF,
    "Unit_State_Fire_At_Will_On": _FIRE_AT_WILL_ON,
    "Unit_State_Flaming_Off": _FLAMING_OFF,
    "Unit_State_Flaming_On": _FLAMING_ON,
    "Unit_State_Guard_Off": _GUARD_OFF,
    "Unit_State_Guard_On": _GUARD_ON,
    "Unit_State_Hide_Off": _HIDE_OFF,
    "Unit_State_Hide_On": _HIDE_ON,
    "Unit_State_Hold_Position_Off": _HOLD_POS_OFF,
    "Unit_State_Hold_Position_On": _HOLD_POS_ON,
    "Unit_State_Line_Off": _LINE_OFF,
    "Unit_State_Line_On": _LINE_ON,
    "Unit_State_Phalanx_Off": _PHALANX_OFF,
    "Unit_State_Phalanx_On": _PHALANX_ON,
    "Unit_State_Rock_Off": _ROCK_OFF,
    "Unit_State_Rock_On": _ROCK_ON,
    "Unit_State_Schiltrom_Off": _SCHILTROM_OFF,
    "Unit_State_Schiltrom_On": _SCHILTROM_ON,
    "Unit_State_Skirmish_Off": _SKIRMISH_OFF,
    "Unit_State_Skirmish_On": _SKIRMISH_ON,
    "Unit_State_Stake_Off": _STAKES_OFF,
    "Unit_State_Stake_On": _STAKES_ON,
    "Unit_State_Wedge_Off": _WEDGE_OFF,
    "Unit_State_Wedge_On": _WEDGE_ON,
}


def normalize_vocal_key(raw_vocal: str) -> str:
    """Return the canonical ``vocal_key`` without trailing modifier flags (e.g. ``confirm``)."""
    parts = raw_vocal.strip().split()
    return parts[0] if parts else ""


def lookup_vocal_semantics(vocal_key: str) -> dict[str, Any] | None:
    """Look up curated semantic metadata for a normalized or raw ``vocal_key``."""
    key = normalize_vocal_key(vocal_key)
    entry = VOICE_SEMANTIC_TABLE.get(key)
    if entry is None:
        return None
    return {"vocal_key": key, **entry}


def load_vault_text_readonly(
    rel_path: str,
    *,
    db_path: Path = DEFAULT_FACTORY_DB,
    objects_dir: Path = DEFAULT_VAULT_OBJECTS,
    mod_id: str = "vanilla@m2tw",
) -> tuple[str, str]:
    """Read-only lookup of a text file from ``factory.db`` + ``m2ex-data-vault/objects/``."""
    if not db_path.is_file():
        raise FileNotFoundError(f"factory.db not found: {db_path}")
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        row = conn.execute(
            "SELECT sha256 FROM files WHERE mod_id = ? AND rel_path = ?",
            (mod_id, rel_path),
        ).fetchone()
    finally:
        conn.close()
    if not row:
        raise FileNotFoundError(f"{rel_path!r} not found for mod_id={mod_id!r} in {db_path}")
    sha = row[0]
    blob_path = objects_dir / sha[:2] / sha
    if not blob_path.is_file():
        raise FileNotFoundError(f"Object blob missing for {rel_path!r}: {blob_path}")
    return blob_path.read_bytes().decode("utf-8", errors="replace"), sha


def extract_voice_observations(units_voice_text: str) -> dict[str, dict[str, Any]]:
    """Parse ``export_descr_sounds_units_voice.txt`` and aggregate accents, classes, and sample counts."""
    parsed = parse_sounds_text(units_voice_text, source_name=UNITS_VOICE_REL_PATH)
    accents_by_key: dict[str, set[str]] = defaultdict(set)
    classes_by_key: dict[str, set[str]] = defaultdict(set)
    samples_by_key: dict[str, int] = defaultdict(int)
    keys: set[str] = set()

    for ev in parsed["events"]:
        ctx = ev.get("context", {})
        raw_vocal = ctx.get("vocal", "")
        vkey = normalize_vocal_key(raw_vocal)
        if not vkey:
            continue
        keys.add(vkey)
        if ctx.get("accent"):
            accents_by_key[vkey].add(ctx["accent"])
        if ctx.get("class"):
            classes_by_key[vkey].add(ctx["class"])
        samples_by_key[vkey] += len(ev.get("samples", ()))

    return {
        vkey: {
            "observed_accents": sorted(accents_by_key[vkey]),
            "observed_classes": sorted(classes_by_key[vkey]),
            "vanilla_sample_count": samples_by_key[vkey],
        }
        for vkey in sorted(keys)
    }


def extract_companion_voice_summary(
    *,
    db_path: Path = DEFAULT_FACTORY_DB,
    objects_dir: Path = DEFAULT_VAULT_OBJECTS,
    mod_id: str = "vanilla@m2tw",
) -> dict[str, dict[str, Any]]:
    """Summarize companion vanilla voice/advice sound definition files from ``factory.db``."""
    summary: dict[str, dict[str, Any]] = {}
    for rel_path in COMPANION_VOICE_REL_PATHS:
        text, sha = load_vault_text_readonly(
            rel_path, db_path=db_path, objects_dir=objects_dir, mod_id=mod_id
        )
        parsed = parse_sounds_text(text, source_name=rel_path)
        vocal_keys = {
            normalize_vocal_key(ev["context"]["vocal"])
            for ev in parsed["events"]
            if ev.get("context", {}).get("vocal")
        }
        summary[rel_path] = {
            "sha256": sha,
            "banks": sorted(parsed["banks"].keys()),
            "event_count": parsed["event_count"],
            "unique_vocal_keys": len(vocal_keys),
            "audio_ref_count": parsed["audio_ref_count"],
        }
    return summary


def build_voice_semantics_manifest(
    *,
    db_path: Path = DEFAULT_FACTORY_DB,
    objects_dir: Path = DEFAULT_VAULT_OBJECTS,
    mod_id: str = "vanilla@m2tw",
) -> dict[str, Any]:
    """Build the complete ``voice_semantics.json`` payload from vanilla voice files and table."""
    units_text, units_sha = load_vault_text_readonly(
        UNITS_VOICE_REL_PATH, db_path=db_path, objects_dir=objects_dir, mod_id=mod_id
    )
    observations = extract_voice_observations(units_text)

    missing = sorted(set(observations.keys()) - set(VOICE_SEMANTIC_TABLE.keys()))
    if missing:
        raise KeyError(f"Missing vocal keys in VOICE_SEMANTIC_TABLE: {missing}")

    extra = sorted(set(VOICE_SEMANTIC_TABLE.keys()) - set(observations.keys()))
    if extra:
        raise KeyError(f"Unexpected vocal keys in VOICE_SEMANTIC_TABLE not in vanilla: {extra}")

    all_accents: set[str] = set()
    all_classes: set[str] = set()
    vocals: dict[str, dict[str, Any]] = {}

    for vkey in sorted(observations.keys()):
        obs = observations[vkey]
        sem = VOICE_SEMANTIC_TABLE[vkey]
        all_accents.update(obs["observed_accents"])
        all_classes.update(obs["observed_classes"])
        vocals[vkey] = {
            "vocal_key": vkey,
            "category": sem["category"],
            "semantic_intent": sem["semantic_intent"],
            "tone": sem["tone"],
            "en_templates": list(sem["en_templates"]),
            "zh_tw_templates": list(sem["zh_tw_templates"]),
            "observed_accents": obs["observed_accents"],
            "observed_classes": obs["observed_classes"],
            "vanilla_sample_count": obs["vanilla_sample_count"],
        }

    companion = extract_companion_voice_summary(
        db_path=db_path, objects_dir=objects_dir, mod_id=mod_id
    )

    return {
        "schema": "m2tw-voice-semantics/v1",
        "mod_id": mod_id,
        "source_file": UNITS_VOICE_REL_PATH,
        "source_sha256": units_sha,
        "vocal_count": len(vocals),
        "all_accents": sorted(all_accents),
        "all_classes": sorted(all_classes),
        "companion_sources": companion,
        "vocals": vocals,
    }


def write_voice_semantics_manifest(
    output_path: Path = DEFAULT_MANIFEST_PATH,
    *,
    db_path: Path = DEFAULT_FACTORY_DB,
    objects_dir: Path = DEFAULT_VAULT_OBJECTS,
    mod_id: str = "vanilla@m2tw",
) -> Path:
    """Generate and atomically write ``voice_semantics.json``."""
    manifest = build_voice_semantics_manifest(
        db_path=db_path, objects_dir=objects_dir, mod_id=mod_id
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(".json.tmp")
    tmp_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    tmp_path.replace(output_path)
    return output_path


if __name__ == "__main__":
    out = write_voice_semantics_manifest()
    print(f"Wrote {out}")
