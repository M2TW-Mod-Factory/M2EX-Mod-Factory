// CUE contract for M2EX descr_caps_ex.txt, descr_toggles_ex.txt, and descr_custom_battle_categories.txt.
package m2ex

#DescrCapsEx: {
	enable_file_toggles: bool | *false
}

#ToggleOption: {
	name:  string & != ""
	files?: [...string]
}

#ToggleSection: {
	section: string & != ""
	options: [...#ToggleOption] & [_, ...]
}

#CustomBattleSetup: {
	money?:       int & >=0
	budget_type?: string
	max_exp?:     int & >=0 & <=9
	max_upgrades?: int & >=0 & <=3
}

#CustomBattleCategory: {
	name:           string & != ""
	inverse:        bool | *false
	limit?:         int & >=0
	limit_per_unit?: int & >=0
	units:          [...string]
	battle_setup?:  #CustomBattleSetup
}
