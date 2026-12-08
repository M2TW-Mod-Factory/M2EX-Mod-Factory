// CUE contract for feature-gated M2EX mod_spec bundles.
package m2ex

import "struct"

#EnabledFeatures: {
	aor_ethnicity:            *false | bool
	hoi_logistics_refit:      *false | bool
	reserve_tag_switch:       *false | bool
	vassal_tribute_rebellion: *false | bool
	rearm_upgrade_ui:         *false | bool
}

#LogisticsGoods: {
	supply?:  number & >=0
	melee?:   number & >=0
	armor?:   number & >=0
	firearm?: number & >=0
	mount?:   number & >=0
}

#AiLabel: "default" | "catholic" | "islam" | "orthodox" | "papal_faction" | "mongol_faction" | "slave_faction"

#FeatureGatedModSpec: {
	features: #EnabledFeatures

	new_factions?: [...{
		faction:   string & !=""
		template?: string & !=""
		ai_label?: #AiLabel
		...
	}]

	if features.aor_ethnicity {
		logistics: {
			faction_ethnicity: {
				[string & !=""]: string & !=""
			} & struct.MinFields(1)
			settlement_ethnicity: {
				[string & !=""]: number
			} & struct.MinFields(1)
			aor_units: {
				[string & !=""]: _
			} & struct.MinFields(1)
			aor_to_standard_map: {
				[string & !=""]: string & !=""
			}
			...
		}
	}

	if features.hoi_logistics_refit {
		logistics: {
			refit_chains: {
				[string & !=""]: [_, ...]
			} & struct.MinFields(1)
			equip_gated_units: {
				[string & !=""]: #LogisticsGoods
			}
			...
		}
	}

	if features.reserve_tag_switch {
		reincarnation_rules: [...{
			faction:    string & !=""
			settlement: string & !=""
			min_turn:   int & >=0
			ai_label?:  #AiLabel
			...
		}] & [_, ...]
	}

	if features.vassal_tribute_rebellion {
		logistics: {
			vassal_tribute_ratio:     number & >0 & <=1
			decline_region_threshold: int & >=1
			...
		}
	}

	if features.rearm_upgrade_ui {
		rearm_chains?: {
			[string & !=""]: [string & !="", ...]
		}
		upgrade_chains?: {
			[string & !=""]: [...{
				target:       string & !=""
				cost_gold:    number & >=0
				std_min_turn: int & >=1
			}]
		}
	}

	...
}
