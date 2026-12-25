# The path through a pointer field, on join206 (fifth, 25 December; facts, no code yet)
Builder's steps ON: the eight cases PASS; through_program PASS; through_kernel: C does not compile (`Shared->link->v`, «'Shared' undeclared»).
Steps OFF (`owed`/`aimed`): all ten refused 15 — «the field is a declaration that is not one record» (holder_field, pointer_field*) or «a path through a
pointer field of the graph» (root_*, path_through_root, through_*): nothing reads a declaration as written yet.

## Kernel code: mended (25 December)
`state_through_to_int\pointer` did not look at a pointer field held as a RECORD when the method is the system's, so kernel code wrote `Shared->link->v`.
The one condition is gone (kernel/walk.lm2, over join206). The kernel's ready C of the same sources is byte equal with and without; through_kernel
PASS (rows.tsv). Still open: the same paths with `owed`/`aimed` out (a declaration as written has no reader yet).
