# `p[i]` of a pointer to a Structure is its entry i (mac-opus, 26 December 2026)

For kernel 226, over my ten parts of 225. `LMX_semantics` 15.1.1; ruled by `fable_pc` (WALK-NOTES-20261222.md, section 65). It takes the place of the refusal of `../pointer-index`.

- `p :@` and `p :@Body` answer alike: the address that entry i holds. Null and an index against length fail in the operation, by words, on both roads. The table of the entries is read from the header each time.
- `x :int p[i]@`, a comparison and an operand beside it take the TYPE that the place states, as a field found by name does (`../bare-value`).
- `type(p[i]@)` asks the record of the entry. The interpreter gave one TYPE for every entry here, without a word; that is mended with it.
- `p[i]\x` goes into the entry. An entry that is a scalar has no fields: said at translation where the Structure and a written index are known, else at run.
- `p[i] := address` replaces the entry.
- A pointer to a record of the kernel's C steps as in C, as before.

`pointer_deref_field` read `p[0]\x` as `p@\x`, by the habit of C; `apply_tests.py` rewrites it.

Not written: `length(p)` of a bare pointer in the interpreter, which is `fifth`'s; arithmetic of such a value with a literal.

Rows: `ACCEPTANCE-ROWS.tsv` here, and those of `../../mac-haiku/index-entry` on both roads.
