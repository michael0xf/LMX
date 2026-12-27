# An entry by an index asks what the pointer aims at, and takes no number (mac-opus, 27 December 2026)

A mend of `../index-entry` for kernel 226, found by examples and opus: `target[index] := value` through `target :@` over a `[]int` was translated and wrote eight bytes past its place in silence.

- `kernel/records.lm2`, `owner_entry_to_ref_ref\entry`, the one method that every such entry goes through, reads and writes, `p[i]\x` too: a Structure and an Array whose elements are addresses go on as before; anything else stops by words.
- `kernel/walk.lm2`, `state_place_value_to_int_entry\numbered`: a number assigned to `p[i]` is refused at translation, by the words of the table. It had gone into the entry as an address. A written 0 is the null address.
- An ordinary place `p :@` still takes a number as an address with a warning, as in 225 (LMX_semantics 11.3): not touched here.

`apply.py KERNELFOLDER`, over index-entry; tried over the join of 226 with coder's ownwords. The element by its descriptor, on both roads, is the slice of 228.
