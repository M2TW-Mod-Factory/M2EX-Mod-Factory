// CUE contract for Boost serialization::archive 3 battle_models.modeldb entries.
package m2ex

#ModelDbTextureRow: {
	faction:     string & != ""
	texture:     string & != ""
	normal_map?: string
}

#ModelDbAttachmentRow: {
	faction:     string & != ""
	texture:     string & != ""
	normal_map?: string
}

#ModelDbEntry: {
	model_name:    string & =~"^[A-Za-z0-9_]+$"
	scale:         number & >0 | *1.0
	mesh_rel_path: string & =~"\\.mesh$"
	skeleton_pri:  string & != ""
	pri_anim:      string & != ""
	skeleton_sec?: string
	sec_anim?:     string
	mount_type?:   string
	no_sprites?:   bool | *false
	tex_rows:      [...#ModelDbTextureRow] & [_, ...]
	att_rows:      [...#ModelDbAttachmentRow]
}

#ModelDbArchive: {
	header_line: =~"^22 serialization::archive 3 0 0 0 0 [0-9]+ 0 0$"
	model_count: int & >=1
	models:      [...#ModelDbEntry] & [_, ...]
}
