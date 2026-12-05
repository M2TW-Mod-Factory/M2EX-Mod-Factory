// CUE specification mirror for M2EX AI .nut & Mongol dual-path event (docs/blueprints/07).
package m2ex

#MongolAndAiSpec: {
	schema_version: 1
	engine:         "m2ex"

	ai_behavior: {
		refit_rotation:    bool
		merge_armies:      bool
		flank_or_assault?: bool
		fort_nodes: [...{
			region:    string & !=""
			x:         int & >=0
			y:         int & >=0
			priority?: int & >=1 & <=10
		}]
	}

	mongol_event: {
		faction:                   string & !=""
		trigger_on_first_conquest: true
		westernize_path: {
			unlock_buildings:         true
			start_from_current_level: true
		}
		vassal_path: {
			lock_buildings:           true
			tribute_output_ratio:     number & >0 & <=1
			decline_region_threshold: int & >=1
			resurrect_at_capital:     true
		}
	}
}
