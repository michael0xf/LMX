# `dispatch` with an element that is the address of a Structure, for 230

`python3 -I apply.py KERNELFOLDER` (modifiers.lm2 only), after dispatch.

Rule: LMX_semantics :2321 with :2286 and WALK-NOTES section 80, «`satisfies` for Structures». An element `p :@S @S` of `args` fits an input `p :@Model` where S is Model or has every field of Model once, by its name and of the same TYPE. The first branch in the order written is taken, so a branch of Model written before a branch of S wins. An int input takes no address, and an address input takes no int.

The TYPE of a declaration that is no record yet, an input `p :@Model` or `n :int f()`, is read from its word. So an input whose own value is computed may be given or left out.

Proof (k241: all seven parts of 230 over the released 229, 96304a03b): generations 2 and 3 equal, C 636392e6f379b199, 48 graph prototypes, strict pointers clean; all rows of the seven parts right, 57 of 57. Eight rows here, by both roads.

Owed, refused by words: a Model with a method, a block or a nested Structure among its fields; an element whose TYPE names no Structure (`p :@ @S`), an Array, a text; an element declared `p :@Model @S`, which the ordinary call does not take by a path either.
