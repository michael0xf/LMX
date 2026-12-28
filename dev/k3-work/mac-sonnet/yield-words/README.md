# One size of the words for `yield` in a loop (mac-sonnet, 28 December 2026): for opus, for 229

`python3 -I apply.py KERNELFOLDER` (kernel-3/kernel), over join229. One change in walk.lm2.

**The defect (join229, yield-loop).** The words of an occurrence counted the loop flags open at each `yield`, so two `yield` of one method at other
depths of `for:`/`until:` asked two sizes and the words were made anew at every resumption; what is dropped is not collected within the turn.
Answers were right; 10 000 000 calls of `while: 1 / for: … yield: a / yield: a + 1` took 1.87 GB. The released 228 has no such growth: it refuses
`yield` in a loop, and two `while:` of other depth ask one size (measured: peak 1.3 MB, the same 10 000 000 calls).

**Mended.** A method that holds `for:` or `until:` reserves the 32 flags `loop_marks` can hold, at every `yield`; a method without them writes
the same C as before. Cost of it: 64 words more, once for an occurrence.

**Row** ACCEPTANCE-ROWS.tsv: yield_one_size 0, ten million calls; a row has no memory bound of its own, the acceptance's `ulimit -v` 1212 MB is it.

Checked on the Mac over 228 with join229: generations equal, interpreter check failed 0, MAIN SAME, 48 prototypes with the graph; 116 rows of
yield, for, until and loop: yield_one_size and the yield rows as expected. Nine are not, for how I prepare them (refusal words matched too
strictly, packages without LMX_LIBRARIES, no LMX_KERNEL_TEST_ROOT, one row of my unshipped slice). Peak of yield_one_size: 2.0 GB without the
fix, 1.3 MB with it. The C of programs by both tools: being compared.

