# `sys.changeParent` and a field declared with an address, in the interpreter (24 December 2026)

Over ../owner: `apply.py KERNELFOLDER`, interpreter.lm2.

- `sys.changeParent(@Struct @Parent)` writes the header `parent` of Struct alone, 0 takes the link away (html/LMX_semantics :2250). Frames that stand do not change; the next call reads the DATA of the new parent, so the kept lists of outer names (../kept) are compared after it.
- A read of `X\bindings\asking`, where the group declares `asking :@Host @(X\lexical\asking)`. The names of the address are those that the group sees. Read only: a write into such a field is refused as before.

**Not done**: such a field with another value than an address.

**A Structure of another arena** (executor_mail, types_arenas). Its TYPE stands in that arena's own table of TYPES and is never the one of the program's arena, so the check «is this a Structure» compares only what the program's arena holds. For another arena the TYPE of the pointer tells, `@KernelLmx` or a pointer to a Structure of the source, as it does for machine code; a pointer to a record of C is refused as before.
