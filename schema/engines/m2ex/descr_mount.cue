// CUE contract for M2EX descr_mount.txt / descr_animals.txt (aligned to REX/M2EX docs).
package m2ex

#Vec3: {
	x: number
	y: number
	z: number
}

#MountModelsPool: {
	skeleton: string & != ""
	pool:     [...string] & [_, ...]
}

#DescrMountEntry: {
	type:           string & != ""
	class:          "horse" | "camel" | "elephant" | "wardog" | "pig"
	model?:         string & != ""
	models?:        #MountModelsPool
	radius:         number & >0
	riders?:        int & >=1 & <=127
	general_offset?: #Vec3
	driver_offset?:  #Vec3
	rider_offsets?: [...#Vec3]
	if class != "elephant" {
		general_offset?: _|_
	}
	if riders != _|_ {
		rider_offsets: [...#Vec3]
	}
}
