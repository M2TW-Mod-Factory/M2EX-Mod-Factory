// CUE contract for M2EX Squirrel modules (aligned to ScriptManifest.cpp, units.md, game.models.md).
package m2ex

#SquirrelManifest: {
	name:       string & != ""
	entry:      string & != "" & !~"\\.\\."
	apiVersion: int & >=1
}

#UnitCreateFromFileCall: {
	path: string & =~"^data/.+\\.txt$"
	key:  int & >=1
}

#SquirrelGameInitOwnership: {
	hook:        "gameInit"
	index_fn:    "::units.at"
	count_fn:    "::units.count()"
	require_not: "unitDbParsed"
}

#SquirrelUnitBootstrap: {
	manifest:         #SquirrelManifest
	hook:             "unitDbParsed"
	ownership_hook?:  #SquirrelGameInitOwnership
	units_from_file:  [...#UnitCreateFromFileCall]
	generate_sprites: [...string]
}
