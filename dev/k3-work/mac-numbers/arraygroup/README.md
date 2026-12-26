# Inputs under one Array TYPE, `[]int: a b` (cloud-sonnet-2; for 225)

`apply.py TREE` (over the join of 224: `walk.lm2`, `interpreter.lm2`); it needs `../writer/apply.py` beside it for the interpreter's road.

- Translator: each name is an Array formal like `a :[]int`: `lm_in_a :@KernelLmx` in the header, copied into the method's own Array, named in the signature rows.
- Interpreter: the carried text writes the group `[]int: a, b` (writer/apply.py), its names are counted as inputs, and an Array input of a block is taken by copy, as one declared alone.
- Proof on the Mac with writer/apply.py: generations 2 and 3 equal; `array_group_inputs`, `array_group_inputs_interpreted` run 0 (the caller's Array stays); 421 of 422 neighbours. The one: `sys_array_fixed` is refused at translation by the join itself (coder's row says `refused:11`, the old table says `abort`).
