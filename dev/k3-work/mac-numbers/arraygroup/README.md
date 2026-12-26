# Inputs under one Array TYPE, `[]int: a b` (cloud-sonnet-2; for 225)

`apply.py TREE` (over kernel 223; `walk.lm2`). Each name is an Array formal like `a :[]int`: `lm_in_a :@KernelLmx` in the header, copied into the method's own Array, named in the signature rows.

- Proof on the Mac: generations 2 and 3 equal, own row right (the caller's Array stays unchanged), neighbours PASS.
- Not mended, for opus: the interpreter's road. The program carries its text as the Writer prints it, one line `Example: []int(required, available) return(int) ...`, and there `[]int(c, d)` reads back as ONE composite cell (a glued TYPE as a value), not a block of names; `int(c, d)` reads back as a block. The difference is between the Writer and the Reader, not in the interpreter.
