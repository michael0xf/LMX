# `p\field` of a record of the registry of C, in the interpreter (24 December 2026)

Over f9373e0f9: `kernel/interpreter.lm2` (with ../signatures in it), `tests/interpreter_records.lm2` with its row; `apply.py KERNELFOLDER` lays the same by words.

A pointer whose TYPE aims at a record of `layout:` (`@KernelArena`, `@StaticValue`, `@KernelLmx`) is gone through by the names of the fields: `p\x` is read and written, `@(p\x)` is its address, `p\a\b` goes on through a pointer that stands in the record. Where a field stands is computed from the declaration, by the sizes and the alignments of the TYPEs, as C lays a struct out; the test compares it with the compiled kernel at the first, the inner and the late fields. A record that a header of C declares (`foreign:`), a field that is a record or an Array itself, and a field of `decimal` are refused by words.

Whose text may follow what is the rule of ../pointers: an address that the arena does not hold is followed by the program's own text only.

**Not done**: the offsets are computed at each use; `p@\x` and `p[0]\x`; a call through a function pointer that stands in a record.
