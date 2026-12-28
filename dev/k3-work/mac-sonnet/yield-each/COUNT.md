# `yield` through records, the real count (mac-sonnet, 28 December 2026): far above a tenth

Kernel: 228 (6a9eb0ed1) with join229; **records** adds this share (0472386ed), **words** is the same without it. Apple clang 17.0.0, Apple M1,
`-pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -DMAC_OS_X_VERSION_MIN_REQUIRED=110000`; `/usr/bin/time -l`,
instructions retired, median of three, per call, less the base (a method without `yield`: 8.5 at -O2, 41 at -O0). 10 000 000 calls.

| program | -O2 words | -O2 records | -O0 words | -O0 records | peak memory words / records |
| --- | --- | --- | --- | --- | --- |
| one activation, one `yield` in `while:`, four `int` | 229 | 427 (+87 %) | 706 | 1308 (+85 %) | 1.3 / 1.3 MB |
| three `yield` and a return an activation | 198 | 346 (+75 %) | 613 | 1063 (+73 %) | 1.3 / 1.3 MB |
| two `yield` in a loop that see other places | 232 | 1840 (×8) | | | 1.3 MB / **1.43 GB** |
| one activation, three `int` and an Array `[4]` | | 431 | | | 1.3 MB |
| three `yield` and a return, with an Array | | 350 | | | 1.3 MB |

**Why.** (1) The generated C looks for the link twice a side (`suspended` or `resumed`, then `places`). (2) The words Array is made with the
method's widest count (13 at both `yield` of the third program), the Structure with each `yield`'s own (4, 5), so it is made anew at each change;
what is dropped is not collected within the turn. fable_pc's page says "made once for an activation": this share does not do that here.

The earlier estimate of +5 % (yield-loop/COUNT-20261227.md) was from hand-edited C with neither of the two.

**It reaches every compiled `yield`, not only `each:`.** Waiting for fable_pc: A, the records mended (one look a side, made once, as wide as the
widest `yield`); B, the scalars stay in the words and the Structure holds only Arrays.

Programs: plain_ints, long_ints, short_ints, two_same_ints, alternate_ints and the `_array` three, `Probe\run()`; `two_same_ints` costs as
`long_ints` here because clang joined the two equal kind strings (the check compares pointers).
