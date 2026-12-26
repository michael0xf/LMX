# `p :@ @m`: the bare name of a method is its address

`apply.py TREE` (over kernel 223; `walk.lm2` only). LMX_semantics :1003, :2001, :2003; s0983/02a (the pointer call of a named block gives 7), 02b (under `const:` refused: no result description), approved by opus on 26 December.

- `@m`, `@Inner` of a method or a named block with statements is its address, checked as the path `@(Module\method)` already was (hidden places, context, entry, computed defaults: one reader, `state_node_out_to_int\reference`).
- A local `p :@ @m` is called by its bare name as front-observer calls an input or a field (`state_name_cell_owner_to_ref_lmx\bare`); after `p := @other` the call goes the way of every field call.
- The store of a method of another signature into such a place is refused by words.
- Proof on the Mac: generations 2 and 3 equal, 4 rows right, 128 neighbours (methods, field calls, callbacks, pointers, signatures) PASS over 223.
- Not done, and as on the base: the interpreter holds no machine code of a method whose address is taken as `@` in a local, with the path form `@(G\one)` too.
