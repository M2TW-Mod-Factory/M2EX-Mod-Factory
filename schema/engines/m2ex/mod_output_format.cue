// CUE contract for compiled M2EX Mod output bundles (prevents Boost/EDU/CFG runtime crashes).
package m2ex

#ModOutputCheck: {
	schema_version: 1
	engine:         "m2ex" | "medieval2"

	edu: {
		include_vanilla_base:       bool | *true
		unit_count:                 int & >=1
		if include_vanilla_base {
			unit_count: >=400
		}
		has_dismount_skeleton_attr: false
		siege_missing_engine:       0
		has_dismount_units:         bool
		uses_soldiers_variation:    bool | *false
		uses_crowd_spacing:         bool | *false
	}

	modeldb: {
		present: bool
		if present {
			header_line: =~"^22 serialization::archive 3 0 0 0 0 [0-9]+"
		}
	}

	cfg: {
		file_first: "1" | "true"
		log_level:  "* warning" | "* error"
		if edu.has_dismount_units && engine == "m2ex" {
			target_exe: "M2EX.exe"
		}
	}

	art_pack: {
		tga_unit_cards: int & >=0
	}

	// Optional campaign & faction integrity checks (catches M2EX startup/UI pitfalls).
	campaign_integrity?: {
		expanded_txt_has_tag_header:            bool | *true
		expanded_txt_leader_titles:             bool | *true
		export_units_has_tag_header:            bool | *true
		descr_character_all_factions:           bool | *true
		descr_names_all_factions:               bool | *true
		battle_models_added_factions:           bool | *true
		win_conditions_added_factions:          bool | *true
		menu_symbols_all_factions:              bool | *true
		unit_cards_all_factions:                bool | *true
		sounds_accents_all_factions:            bool | *true
		descr_strat_valid_resources:            bool | *true
		descr_strat_valid_ports:                bool | *true
		no_stale_garrison_on_moved_settlements: bool | *true
		playable_factions:                      int & >=2
		mtw2_lnt_two_rows:           bool
		if playable_factions > 17 {
			mtw2_lnt_two_rows: true
		}
	}
}
