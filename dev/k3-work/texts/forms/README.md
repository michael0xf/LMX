# Four forms of the interpreter (24 December 2026)

Over the files of 203 (dev/k3-work/opus/next, 509167264) after ../lent: `apply.py KERNELFOLDER`, interpreter.lm2.

- `p@\x` and `p[0]\x`, read, written and as an address, where p points to a Structure of the program: the path goes on as `p\x` does. The first step was taken for a call in the middle of the path. An index other than 0 is refused with 15: one Structure has no neighbour.
- `[]int: a := [1 2], b := c`: a block headed by an Array TYPE; each name takes its written list, or a copy of another Array, by the ways that `a :[]int [1 2]` goes.
- a call through a pointer to a method that an outer level declares, `f :@S @(G\add\of)` at the root; a nearer place of the name goes first.

Test interpreter_forms, eleven cases (the kernel before: 1). Found by haiku's count: pointer_deref_field, walk_v3_p1_explicit, root_call, book_e085, type_array_element, type_array_formal, type_word_places and others.
