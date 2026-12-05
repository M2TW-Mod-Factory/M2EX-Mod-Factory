package m2ex

#Sha256: =~"^[0-9a-f]{64}$"
#RelPath: =~"^[^\\\\]+$" & !=""

#DiagnosticIssue: {
	rule_id:       string & !=""
	severity:      "error" | "warning" | "info"
	source_file:   string & !=""
	line_number?:  int | null
	message:       string & !=""
	suggested_fix: string | *""
}

#DiagnosticReport: {
	target_path: string & !=""
	is_valid:    bool
	issues: [...#DiagnosticIssue]
}

#AssetIndexEntry: {
	asset_id:   string & !=""
	category:   "map" | "ui_image" | "audio" | "unit_part"
	sub_type:   string & !=""
	sha256:     #Sha256
	provenance: {...}
	bindings:   {...}
	metadata:   {...}
}

#MeshDescriptor: {
	lod_level:       int & >=0 & <=3
	skeleton_family: string & !=""
	submeshes:       {[string]: {...}}
	cas_storage_key: string & !=""
}

#AtlasResult: {
	atlas_sha256:  #Sha256
	atlas_format:  string & !=""
	dimensions:    [int & >0, int & >0]
	uv_transforms: {[string]: {...}}
}

#ModelDBPatch: {
	unit_name: string & !=""
	raw_block: string & !=""
}

#ConfigRecord: {
	record_sha256: #Sha256
	engine:        string & !=""
	kind:          "mount" | "skeleton" | "modeldb" | "edu"
	record_key:    string & !=""
	doc:           {...}
}
