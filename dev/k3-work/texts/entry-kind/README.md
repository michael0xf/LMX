# An entry by an index asks what the pointer aims at, and takes no number (mac-opus, 27 December 2026)

A mend of `../index-entry` for kernel 226, found by examples and opus: `target[index] := value` through `target :@` over a `[]int` was translated and wrote eight bytes past its place in silence.

- `kernel/records.lm2`, `owner_entry_to_ref_ref\entry`, the one method that every such entry goes through, reads and writes, `p[i]\x` too: a Structure and an Array whose elements are addresses go on as before; anything else stops by words.
- `kernel/walk.lm2`, `state_place_value_to_int_entry\numbered`: a number assigned to `p[i]` is refused at translation, by the words of the table. It had gone into the entry as an address. A written 0 is the null address.
- An ordinary place `p :@` still takes a number as an address with a warning, as in 225 (LMX_semantics 11.3): not touched here.

`apply.py KERNELFOLDER`, over index-entry; tried over the join of 226 with coder's ownwords. The element by its descriptor, on both roads, is the slice of 228.

## The cheap form (07:15; it takes the place of e0191c44b, whose answers are the same)

The first form asked the arena of the current Thread at every entry. Now the record's own TYPE tells it: a Structure is its own family, as wide as a node, with no target; the rest, an Array of addresses among it, is asked in a method of its own (`type_to_int_entries\addresses`), so that the common way stays small. `kernel/walk.lm2` is the same.

200 million reads `p := p[0]`, clang -O2, macOS M1, user time a read:

| | over a Structure | over `[]@` |
| --- | --- | --- |
| before the mend, no question asked | 3.5 ns | 3.5 ns |
| e0191c44b | 9.2 ns | 12.7 ns |
| this form | 5.9 ns | 10 ns |

The address of a local of C, `@n` for a local `n :int`, has no TYPE before it: what an index through it does is not told by words, the program falls (a row of the first form, taken out: its words were luck).

**A text** (helper, 07:20): `p[0] := "xy"`, and any `@char`, is refused at translation too: the characters of C have no TYPE before them, and an entry holds the address of a record. Rows `entry_kind_text`, `entry_kind_array`.
