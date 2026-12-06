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

#SquirrelUnitBootstrap: {
	manifest:         #SquirrelManifest
	hook:             "unitDbParsed"
	units_from_file:  [...#UnitCreateFromFileCall]
	generate_sprites: [...string]
}
