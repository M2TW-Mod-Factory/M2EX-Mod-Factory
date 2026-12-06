// CUE contract for M2EX export_descr_unit.txt (aligned to Pannoniae/m2tw src/game/unit_db.cpp).
package m2ex

#EduCategory: "infantry" | "cavalry" | "siege" | "non_combatant" | "ship" | "handler"

#EduClass: "light" | "heavy" | "missile" | "spearmen" | "skirmish"

#EduAttribute:
	"can_sap" | "can_withdraw" | "can_formed_charge" | "can_feign_rout" | "can_run_amok" |
	"no_helmet" | "light_helmet" | "medium_helmet" | "heavy_helmet" | "projectile_exceptions" |
	"projectile_exception" | "officer_shield" | "metal_armour" | "metal_armor" | "can_swim" |
	"can_horde" | "hide_forest" | "hide_improved_forest" | "hide_long_grass" | "hide_anywhere" |
	"sea_faring" | "command" | "heavy" | "power_charge" | "slave" | "frighten_foot" |
	"frighten_mounted" | "fearless" | "mercenary_unit" | "free_upkeep_unit" | "gunpowder_unit" |
	"gunpowder_artillery_unit" | "fire_by_rank" | "start_not_skirmishing" | "ai_cannot_skirmish" |
	"ai_cannot_toggle_formation" | "no_custom" | "is_peasant" | "stun_immune" | "unstoppable" |
	"is_knockdown_immune" | "cantabrian_circle" | "druid" | "screeching_women" | "warcry" |
	"stakes" | "general_unit" | "general_unit_upgrade" | "bodyguard_pool" | "legionary_name" |
	"wagon_fort" | "cannot_skirmish" | "immune_to_psychology" | "expendable" | "elitist" |
	"steadfast" | "intimidate" | "relentless" | "disciplined_missile" | "inexhaustible" |
	"brace_for_charge" | "aggressive_push" | "disciplined_charge" | "desert_raider" |
	"forest_ambusher" | "police" | "troublemaker" | "client_kingdom_only_units" |
	"infinite_ammo" | "no_scale" | "single_entity" | "immune_arrows" | "immune_fire" |
	"resistance_projectiles" | "shielded" | "life_steal" | "enduring_fortitude" | "can_dismount"

#EduWeaponType: "no" | "melee" | "thrown" | "missile" | "siege_missile"

#EduTechType: "no" | "melee_simple" | "melee_blade" | "missile_mechanical" | "missile_gunpowder" | "artillery_mechanical" | "artillery_gunpowder" | "siege_missile"

#EduDamageType: "piercing" | "blunt" | "slashing" | "fire"

#EduSoundType: "none" | "sword" | "mace" | "axe" | "spear" | "knife"

#EduProjectile:
	"no" | "arrow" | "arrow_fiery" | "composite_arrow" | "composite_arrow_fiery" |
	"cav_composite_arrow" | "cav_composite_arrow_fiery" | "bodkin_arrow" | "bodkin_arrow_fiery" |
	"cav_bodkin_arrow" | "cav_bodkin_arrow_fiery" | "catapult" | "fiery_catapult" |
	"trebuchet" | "fiery_trebuchet" | "tarred_rock" | "stone" | "bolt" | "javelin" |
	"ballista" | "flaming_ballista" | "tower_ballista" | "tower_flaming_ballista" |
	"scorpion" | "flaming_scorpion" | "repeating_ballista" | "bombard_shot" |
	"flaming_bombard_shot" | "ribault_shot" | "monster_ribault_shot" | "grand_bombard_shot" |
	"flaming_grand_bombard_shot" | "monster_bombard_shot" | "cannon_shot" |
	"exploding_cannon_shot" | "culverin_shot" | "exploding_culverin_shot" | "mortar_shot" |
	"basilisk_shot" | "exploding_basilisk_shot" | "serpentine_shot" | "elephant_cannon_shot" |
	"cow_carcass" | "nahptha_bomb" | "hand_gun_bullet" | "arquebus_bullet" |
	"musket_bullet" | "pistol_bullet" | "camel_gun_bullet" | "crossbow_bolt" |
	"steel_crossbow_bolt" | "norman_catapult" | "fiery_norman_catapult"

#EduAttackStat: {
	attack:      int & >=0
	charge:      int & >=0
	projectile:  #EduProjectile
	range:       int & >=0
	ammo:        int & >=0 & <=127
	weapon_type: #EduWeaponType
	tech_type:   #EduTechType
	damage_type: #EduDamageType
	sound_type:  #EduSoundType
	if projectile != "no" {
		ammo: >=1
	}
}

#SoldiersBlock: {
	count:          int & >=1 & <=255
	extras:         int & >=0
	scale:          number & >0 | *1.0
	skeleton_model: string & != ""
	default_pool:   [...string] & [_, ...]
	armour_pools?:  [string]: [...string]
}

// Per unit_db.cpp:1274-1368 and M2EX_DEV_dismount_EDU_example.txt:
// Must sit together AFTER attributes/move_speed_mod and BEFORE formation.
#DismountBlock: {
	dismount_model?:        string & != ""
	dismount_skeleton?:     string & != ""
	dismount_as?:           string & != ""
	dismount_attack?:       string
	dismount_attack_sec?:   string
	dismount_armour?:       string
	dismount_health?:       int | string
	dismount_morale?:       int | string
	dismount_speed?:        number | string
	dismount_stat_pri?:     string
	dismount_stat_pri_attr?: string
	dismount_stat_sec?:     string
	dismount_stat_sec_attr?: string
	mount_health?:          int | string
	mount_armour?:          string
	mount_mass?:            number | string
	mount_speed?:           number | string
	mount_charge?:          int | string
	unhorse_survives?:      bool
	mount_fearless?:        bool
	auto_dismount_melee?:   bool
	if dismount_stat_pri != _|_ {
		dismount_stat_pri_attr: string | *"no"
	}
	if dismount_stat_sec != _|_ {
		dismount_stat_sec_attr: string | *"no"
	}
}

#CrowdSpacing: {
	spacing_factor?:  number & >0
	status_spacing?:  string
	fatigue_spacing?: string
	morale_spacing?:  string
}

#EduUnitSpec: {
	type:       string & != ""
	dictionary: string & =~"^[A-Za-z0-9_]+$"
	category:   #EduCategory
	class:      #EduClass
	voice_type: string | *"Heavy"
	if category == "siege" {
		engine:        string & != ""
		engines_count: int & >=1
	}
	if category == "cavalry" {
		mount: string & != ""
	}
	soldier_model:  string & != ""
	soldiers?:      #SoldiersBlock
	attributes:     [...#EduAttribute]
	move_speed_mod?: number & >0
	dismount?:      #DismountBlock
	stat_pri?:      #EduAttackStat
	stat_sec?:      #EduAttackStat
	dismount_pri?:  #EduAttackStat
	crowd_spacing?: #CrowdSpacing
	ownership:      [...string] & [_, ...]
}
