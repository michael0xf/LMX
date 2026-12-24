# `bigint`: a number of unbounded length (mac-numbers, 24 December, half a page for opus)

**The value.** An ordinary Array record of the arena, of `uint32` (the sheet :41): element 0 the sign (0 or 1), then the
magnitude, least significant first, with no leading zero element; zero is `[0]`. Its own form, not LibBF's: one value has one
form, `=` of two values is the comparison of the Arrays, a written one can stand in the graph, and the library stays an
implementation choice (`:826`). The other way, to store LibBF's `bf_t` fields and lend its limbs without a copy, ties the value
to the library and to its limb size (32 bits under TinyCC, 64 under a compiler with `__int128`).

**The TYPE.** `bigint`, a TYPE word of the kernel as `decimal` is, so that the signs can ask «is this a bigint»; its place is a
place of an open Array of `uint32` with that identity (not `[]uint32`, which has no arithmetic). Assignment copies the elements
and takes their length, as of any open Array. **Yours to decide:** this identity, or a Structure that holds the Array.

**The signs**, by the same table as `decimal`: `+ - * / %` (`/` and `%` toward zero, as C), the six comparisons, unary `- +`,
`op=`, `++ --`, `**` with an int exponent. An int beside a bigint goes to bigint; `decimal` or a floating number beside it has
no common TYPE (the author's to say otherwise). A written number past 2^64 − 1 is a bigint, taken by its spelling
(plan, item 2; `tests/numbers_pairs.lm2` turns red that day); a smaller one at a bigint place too.

**The library.** `BigInt:` in `libraries/numbers`, methods in L2 over LibBF's integers (`BF_PREC_INF`, `bf_divrem` with
`BF_RNDZ`), one context a call: the operands converted in, the result copied into a new Array, everything of LibBF freed
before the method returns (the sheet's sentence on the allocator: its callback is `malloc`'s, nothing outlives the call).

**Shown:** LibBF under TinyCC on the Mac, the integer operations against Python (`libbf_probe.c`; Linux and Windows: haiku).
**To be shown by a run before the module:** that a method returns an open Array it has made and resized (`sys.resize`), and
that a caller's place takes it with its length. If not, that is the first form the kernel lacks.
