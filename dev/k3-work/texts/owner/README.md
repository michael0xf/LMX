# The owner of a method in a group that no call has entered (24 December 2026)

Over ../os: `apply.py KERNELFOLDER`, interpreter.lm2.

`L1EmitFn\record\add` called by a method of L1EmitFn: `add` stands in `record`, which is not active. The interpreter looked for the owner one level up only, found none, and lost the inputs of L1EmitFn («a name that no place of the method has», or a place that holds no value). Now the owner is the nearest group above that is active. A record of the name in a group between, which is not active, stands nearer and is taken first.

The test compiles the same text and compares: 7, 9, 3963, 5, 4 by both. Found by a print of the entries (definition_collision_check, collision_assertions).
