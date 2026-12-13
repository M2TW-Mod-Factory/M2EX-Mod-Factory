// CUE specification mirror for M2EX Provincial Logistics & Royal Stockpile (docs/14).
package m2ex

#Ratio: number & >=0 & <=1

#LogisticsSpec: {
	schema_version: 1
	engine:         "m2ex"

	resources: [string]: {
		engine_resource: string & !=""
		base_growth?:    number & >=0
	}

	goods: [string]: {
		category:     "mount" | "melee" | "firearm" | "armor" | "supply" | "other"
		tier?:        int & >=1 & <=5
		trade_value?: number & >=0
	}

	provincial_cap: {
		base_cap:              int & >=0
		overflow_by_transport: bool
		tax_share_by_level?: [string]: #Ratio
	}

	royal_stockpile: {
		authority: {
			king:           #Ratio
			heir:           #Ratio
			family_general: #Ratio
			other_general:  #Ratio
		}
		battle_death_penalty: {
			defeat_cap_ratio:  #Ratio
			victory_cap_ratio: #Ratio
		}
		diplomacy_arms_trade: bool
	}

	recipes: [...{
		building:                  string & !=""
		level:                     int & >=1
		inputs: [string]:          int & >=0
		outputs: [string]:         int & >=1
		requires_region_resource?: string & !=""
	}]

	connectors?: [...{
		building:         string & !=""
		min_level:        int & >=1
		transport_weight: number & >=0
		sea_link?:        bool
	}]

	ai_policy: "strict" | "relaxed" | "custom"

	unit_max_armour?: [string]: int & >=0
}
