# The count of B (mac-sonnet, 28 December 2026)

Kernel: 228 (6a9eb0ed1) with join229 and yield-words, then this share (proven: generations equal, interpreter check failed 0, MAIN SAME, 48
prototypes with the graph); words is join229 without it. Apple clang 17.0.0, Apple M1, `-pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1
-DSLJIT_SINGLE_THREADED=1 -DMAC_OS_X_VERSION_MIN_REQUIRED=110000`; instructions retired, median of three, per call less the base (8.5 at -O2,
41 at -O0), 10 000 000 calls.

| program | -O2 words | -O2 B | -O0 words | -O0 B | peak memory words / B |
| --- | --- | --- | --- | --- | --- |
| one activation, one `yield`, four `int` | 228 | 228 | 704 | 704 | 1.3 / 1.3 MB |
| three `yield` and a return an activation | 197 | 197 | 609 | 609 | 1.3 / 1.3 MB |
| two `yield` in a loop that see other places | 232 | 232 | 716 | 716 | 1.3 / 1.3 MB |
| one activation, three `int` and an Array `[4]` | | 432 | | 1294 | 1.3 MB |
| three `yield` and a return, with an Array | | 353 | | 1054 | 1.3 MB |

A method with no reference across a `yield` writes the same words as before: it pays nothing. An Array costs about 200 instructions a pair, the
link being looked up twice a side (`resumed`/`suspended`, then `places`); no released program holds one, so nothing is slower than it was.
`yield_each_bounded` (ten million calls) peaks at 1.3 MB.

**Over the released 229** (96304a03b, words = 229, B = 229 with this share and root-finally), the same programs, -O2 words → B: 229 → 228,
197 → 197, 232 → 233; with an Array 432 and 353. -O0: 707 → 706, 610 → 610, 718 → 719; with an Array 1300 and 1055.

