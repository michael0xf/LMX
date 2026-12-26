# A signature alias by a path at the root lost its typedef (opus, found by coder; for 225)

`apply.py TREE` (over the join of 224: `walk.lm2`, `aliases`). `NoArgs :: @(sigs\no_args)` at the root of a program with a root call (`Probe\run()`) gave C with `NoArgs` undeclared: the path's name is `\`, and the look among the siblings took the root call for the signature. A path is now walked only.

Proof on the Mac: generations 2 and 3 equal; row `alias_path_root` runs 0; 69 signature neighbours PASS.
