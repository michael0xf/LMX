# A cast to a number over a found value (mac-opus, 27 December 2026)

For kernel 227, over the four of 226 (index-entry, aim-callable, copy-path, found-arith) on the released 225; `names.lm2`, `walk.lm2`. The rule is of `fable_pc`, WALK-NOTES-20261222.md, section 65, the third paragraph.

`(cast: (int) doc\Row\n)`, `(cast: (int) b[1]@)`. The cast names the TYPE of its result and asks nothing of the TYPE of the field: the value is read in its own TYPE and converted as C converts it, between integers the low bits stay. It is a machine cast and no admission, so the conversion table is not asked. The interpreter did this already; compiled code refused it by words.

- The result has the TYPE of the cast, so arithmetic goes on: `(cast: (int) doc\b) + 1` is the way out where the field is not of the stated TYPE.
- `(cast: (int) (doc\a + doc\b))`: under the cast stands an operation, whose TYPE nothing names. Refused at translation as before; the interpreter computes it.
- A cast to a pointer is not touched here.
- A found value that is no number fails at the access, by words.

Proved over the four of 226 on 677f60eed: generations equal, C 6327fdb1b5e1194e; the kernel before the part by the new tool is the same C but for the signature line; cost 1.00 and 1.00; 79 rows of 81, the two being the changed expectations of `../found-arith` and `../index-entry`. Ten of the eleven programs give one answer on both roads; in `cast_named_sum` compiled code refuses and the interpreter gives 7.
