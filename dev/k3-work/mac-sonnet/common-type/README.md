# common-type (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 217 (9685b27632): `interpreter.lm2`.

`T :lmx` of a call is the common TYPE of the arguments at all the inputs of the TYPE T, separate inputs and a block `T: a b c` alike: the typed
arguments' (C's common TYPE), else the written numbers' (LMX_semantics :448 and the operator forms, «a common type from the available operands
using the usual rules, including literal conversions»). Before, `left :T, right :T` each took its own: a wrong value (`left / 2` of 7 with a
double gave 3.5), and a block took the first argument's.

Row: `ACCEPTANCE-ROWS.tsv`, `kernel-3/tests/automatic_common.lm2`; over 216 by its own tool the interpreter gave 1, with the change 0.

**Proven on macOS over 217** (with `../bigint-view` laid too, which had no effect): generations equal, interpreter_check 0 failed, MAIN SAME,
38 of 38 cases of the build's checks, 125 of 125 refused_* and interpreter_* rows, the own count without a wrong value,
`automatic_common` 0 compiled and interpreted; calls of translating the kernel 2351645579 → 2351171228.
