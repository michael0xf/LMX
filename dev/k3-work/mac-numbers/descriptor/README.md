# descriptor: `sys.descriptor(a)` of an Array value

`sys.descriptor(type(a))` was written; a value was refused by both roads («the sys operations are not written in this slice», «sys.descriptor of a value is not interpreted
yet»). Now it gives a Structure of the three addresses of the header's fields, `parent`, `length`, `storage` (LMX_semantics «get-descriptor»), of the kernel's Model
`LmxDescriptor`; the fields are live, so `(d\length)@ := n` changes the Array.

    python3 -B descriptor/apply.py TREE        (over release 228; arrays.lm2, walk.lm2, interpreter.lm2)

A place written with no Model, `d :@ sys.descriptor(a)`, as the books write it, takes `LmxDescriptor` from its value. The seven book programs (s2113/04a, s2207/01a, 01b,
02b, s2344/01a, 01b, 02a) answer as the books say on both roads (3, 2, 1, 0, 2, 3, 3). Two rows of the table that recorded the refusal (`f04_k2_*`) take the answers. Not
written: the value overload for a Structure value.

Proved over 228 on macOS, 28 December: generations 2 = 3; 128 of 128 rows (the two own, the two `f04_k2`, 4 `start:`, 30 with `sys.` of an Array header, 60 with pointer places and copies, 30 with Arrays). The full table was not run.
