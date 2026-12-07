// CUE specification mirror for M2EX Refit & Dismount runtime (docs/15).
// Matches schema/engines/m2ex/refit_dismount.schema.json and factory/schema_check.py.
package m2ex

#ErrorCode: =~"^E[0-9]{3}$"
#EduName:   string & !=""

#RefitDismountSpec: {
	schema_version: 1
	engine:         "m2ex"

	dismount?: {
		allow_outside_settlement: bool
		exp_delta:                int & >=-9 & <=0
		native_edu_dismount?:      bool
	}

	// Tier 1 (HOI: same-division equipment swap): M2EX native `soldiers { armour N }` + `armourLevel`/`weaponLevel`
	equipment_upgrade?: {
		native_engine:                  true
		preserve_experience:            bool
		uses_custom_logistics_resources: bool
	}

	// Tier 2 (HOI: division template conversion): Squirrel `unit.type = ::units.get(target)` + custom logistics resources
	refit?: {
		requires_settlement:             true
		exp_delta:                       int & >=-9 & <=0
		retype_via_squirrel_unit_type?:  true
		uses_custom_logistics_resources?: bool
	}

	dismount_pairs: [Name=#EduName]: #EduName & !=Name

	refit_chains: [Name=#EduName]: [...#EduName] & [_, ...]

	error_codes: {
		OK: "E000"
		[string]: #ErrorCode
	}
}
