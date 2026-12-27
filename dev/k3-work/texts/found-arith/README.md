# Arithmetic with a found value under a stated TYPE (mac-opus, 26 December 2026)

For kernel 226, over `../copy-path`; `names.lm2`, `walk.lm2`. The rule is of `fable_pc`, COMPILED-CODE-AND-THE-GRAPH-20261224.md, after the slices of the second step; `LMX_semantics` 9.1.4.

`x :int item\n + 1`, `x :int doc\a * 10 + doc\b`. The TYPE that a place states goes through arithmetic to every found value under it: `+ - * / %`, the bitwise operations, the shifts, a sign before an operand, brackets; numbers and found values alone stand there. Such a value is read where its own TYPE is that one, for the interpreter computes in the TYPE of the field. Another TYPE fails at the access: the words name the field and both TYPEs, and ask for a place of the TYPE of the field.

- The nearer one wins: in `x :long (item\n + 1) * k` with `k :int` it is `k` that states the TYPE.
- The TYPE does not go through a comparison, a logical operation, a call or an index. Where nothing states one, the refusal at translation stands.
- A found value that is the whole expression, or stands directly beside a typed operand, is read as before: by the table, or where it widens without loss.

Proved over `../copy-path` on both: generations equal; the C of the kernel before each part is the same but for its signature line; cost 1.01 and 1.00 against `../aim-callable`; copy-path 57 rows of 57; found-arith 118 of 120, the two being changed expectations (`ACCEPTANCE-CHANGED.tsv` here, and `field_unwritten_called` in `../bare-value`). The interpreter gives the same for the seven programs that compiled code computes; for the two that compiled code fails by words (`found_wider_place`, `found_mixed`) it gives a value, 8 and 16.

**The four of 226 over the released 225** (677f60eed: index-entry, aim-callable, copy-path, found-arith, in this order, laid with no change): generations equal, C 1bc9ee4bb1e8ddc7; 225 itself by the new tool is the same but for the signature line; astra_mcp and the Commander differ from those of 225 in the lines of the kernel alone; cost 1.01 and 1.01; the rows of mac-haiku as due; 236 rows of 238, the two being changed expectations (`ACCEPTANCE-CHANGED.tsv` here and in `../index-entry`).
