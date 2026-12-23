# Point 5 of fable_pc's page: what the admission takes today where one side has no numeric class

For the mend «two primitive TYPEs that differ», not «both have a numeric class»
([the page](../../k3-actors/fable/DECIMAL-IS-A-SYSTEM-TYPE-20261223.md), 5). The list is haiku's, 23 December, read in
`kernel/admission.lm2` of tree 06613c4ca (`Admission\arena_into_from_to_int\admitted`). **Read, not run:** a proving
program for each pair is still to come from haiku. Not mended: a step of its own, after the TYPE `decimal` stands.

Pairs (into, from):

1. One description on both sides (`void`←`void`, `lmx`←`lmx`, a pointer←the same pointer): taken as the same TYPE.
2. `int`←pointer and `size_t`←pointer: by the table's rows of an address; no other integer.
3. pointer←`size_t`: by the row `size_t` → `@`, asked in `walk.lm2`, not by the admission.
4. pointer←pointer by the target: taken where a target is none, the same, or `lmx`.
5. An Array of characters → pointer: where the target is none, a Structure, or the same.
6. **The default, `return: 1`:** every pair no branch names: `void`←a number (20 entries), a number←`void`, `lmx`←a
   number, a number←`lmx`, `void`←`lmx`, `lmx`←`void`, `void`←a pointer, a pointer←`void` or `lmx`.

**To be shown by a program before the mend:** the forbidding rows `void`→`int`, `long`, `uint32_t`, `bool` and
`int`→`void` of `conversion_table.lm2` are never asked by the admission (the table is asked for two numbers only), so
`void`←`int` is taken today by the default, unless something on the writing path cuts it off.
