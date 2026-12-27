# Arithmetic with a found value under a stated TYPE (mac-opus, 26 December 2026)

For kernel 226, over `../copy-path`; `names.lm2`, `walk.lm2`. The rule is of `fable_pc`, COMPILED-CODE-AND-THE-GRAPH-20261224.md, after the slices of the second step; `LMX_semantics` 9.1.4.

`x :int item\n + 1`, `x :int doc\a * 10 + doc\b`. The TYPE that a place states goes through arithmetic to every found value under it: `+ - * / %`, the bitwise operations, the shifts, a sign before an operand, brackets; numbers and found values alone stand there. Such a value is read where its own TYPE is that one, for the interpreter computes in the TYPE of the field. Another TYPE fails at the access: the words name the field and both TYPEs, and ask for a place of the TYPE of the field.

- The nearer one wins: in `x :long (item\n + 1) * k` with `k :int` it is `k` that states the TYPE.
- The TYPE does not go through a comparison, a logical operation, a call or an index. Where nothing states one, the refusal at translation stands.
- A found value that is the whole expression, or stands directly beside a typed operand, is read as before: by the table, or where it widens without loss.
