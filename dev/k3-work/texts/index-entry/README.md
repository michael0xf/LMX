# `p[i]` of a pointer to a Structure is its entry i (mac-opus, 26 December 2026)

For kernel 226, over my ten parts of 225. `LMX_semantics` 15.1.1; ruled by `fable_pc` (WALK-NOTES-20261222.md, section 65). It takes the place of the refusal of `../pointer-index`.

- `p :@` and `p :@Body` answer alike: the address that entry i holds. Null and an index against length fail in the operation, by words, on both roads. The table of the entries is read from the header each time.
- A pointer to a record of the kernel's C (`@KernelLmx`) steps as in C, as before.
- `type(p[i]@)` asks the record of the entry. The interpreter gave one TYPE for every entry here, without a word; that is mended with it.
- `p[i] := address` replaces the entry.

Written, both roads. Not yet: `x :int p[i]@`, a value read at a place that states its TYPE; a path through an entry, `p[i]\n`; `length(p)` of a bare pointer in the interpreter is `fifth`'s.

Asked so far: seven programs on each road, right but for the two that need that `length`. Rows: `../../mac-haiku/index-entry`. Not proved: the generations, the neighbours.
