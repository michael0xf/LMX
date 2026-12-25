# The path through a pointer field, on join206 (fifth, 25 December; facts, no code yet)
Builder's steps ON: the eight cases PASS; through_program PASS; through_kernel: C does not compile (`Shared->link->v`, «'Shared' undeclared»).
Steps OFF (`owed`/`aimed`): all ten refused 15 — «the field is a declaration that is not one record» (holder_field, pointer_field*) or «a path through a
pointer field of the graph» (root_*, path_through_root, through_*): nothing reads a declaration as written yet.

## Kernel code: mended (25 December)
`state_through_to_int\pointer` did not look at a pointer field held as a RECORD when the method is the system's, so kernel code wrote `Shared->link->v`.
The one condition is gone (kernel/walk.lm2, over join206). The kernel's ready C of the same sources is byte equal with and without; through_kernel
PASS (rows.tsv). Still open: the same paths with `owed`/`aimed` out (a declaration as written has no reader yet).

## The reader of a declaration as written (25 December): `name :@T @path`
`state_declared_to_ref_lmx\aimed` finds the Structure by the declaration's levels; graph_place writes its address, a path continues into it (also two
pointers in a row). With `aimed` out of builder.lm2 (the two lines `failed := Builder\arena_structure_at_to_int\aimed(arena at declared_at)` and its
`if:`; `owed` stays — a literal 0 is a value record): holder_field, pointer_field, _initial, _zero, path_through_root, root_book_e072, root_through,
root_through_own, shared_ref_5, through_kernel, through_program PASS. RED then: shared_ref_1/2/3 (exit 7; PASS with builder as is) — coder's cases.
The builder is NOT changed here. NOT run: interpreter, the whole table.
