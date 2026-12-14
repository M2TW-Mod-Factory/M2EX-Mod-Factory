// Declarative CUE audit rules extracted from ROCSS mod (rocss_m2ex@1.00)
// Medieval2-GUI-Toolkit/unittransfer (crashrules, factionaudit, launchcheck, health, armory)
// and M2EX Squirrel API reference (api.d.nut).
package m2ex

#AuditSeverity: "fatal" | "warn" | "note"

#AuditWhen: "launch" | "campaign" | "battle" | "turn" | "edit"

#CrashRuleInvariants: {
	// descr_strat.txt / descr_character.txt ai_label > 31 chars causes CTD
	ai_label_over_limit: int & ==0
	// Hardcoded absolute paths (C:\, D:\, etc.) in EDU / modeldb / descr_strat
	absolute_path_count: int & ==0
	// Spaces in battle_models.modeldb model identifiers
	modeldb_space_errors: int & ==0
	// export_descr_character_traits.txt AntiTraits referencing unknown traits
	antitrait_missing_count: int & ==0
	// descr_events.txt entries missing {_TITLE} / {_BODY} in historic_events.txt
	event_text_missing_count: int & ==0
}

#ArmoryUnitCheck: {
	unit_name:              string & != ""
	armour_ug_levels_count: int & >=0
	armour_ug_models_count: int & ==armour_ug_levels_count
	missing_models: [...string] & []
}

#FactionAuditCheck: {
	faction:              string & != ""
	in_descr_sm_factions: true
	in_expanded_text:     true
	has_ui_units_dir:     true
	fatal_gaps:           int & ==0
}

#SquirrelApiCheck: {
	scanned_files: int & >=0
	// Unknown M2EX global/class symbols not present in schema/engines/m2ex/reference/api.d.nut
	unknown_api_symbols: [...string] & []
}

#DescrExCheck: {
	sm_faction_count:      int & >=0
	descr_ex_max_factions: int & >=sm_faction_count
	enough:                true
}

#CampaignAiDbCheck: {
	// True if descr_sm_factions renamed/removed papal_states but data/descr_campaign_ai_db.xml is missing
	missing_override_for_custom_factions: false
	unknown_factions: [...string] & []
}

#RocssAuditSnapshot: {
	mod_name:      string & != ""
	campaign:      string & != ""
	fatal_count:   int & ==0
	failed_sources: [...string] & []
	crash_rules:   #CrashRuleInvariants
	armory_issues: [...#ArmoryUnitCheck] & []
	factions: [...#FactionAuditCheck]
	squirrel_api:    #SquirrelApiCheck
	descr_ex:        #DescrExCheck
	campaign_ai_db:  #CampaignAiDbCheck
}
