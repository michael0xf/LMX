# The collector over a standing run of the interpreter (item 71, Astra): what the judge found (29 December, macOS)

Read: lmx-dev/review/astra/collection/turns (ROOTS.md, turns.patch). Laid on a copy of 233D with the parts of 234; the two hunks of stub.lm2 belong to the mail and did not lie, so the launch and the listening were read, not run.
The programs are in tests/. They must be run the LONG way (LMX_CASE_WAY=long): the short one takes the kernel of the tool, not of the tree, and shows nothing of the patch.

1. **A name of `each:` is swept.** `eached` makes the spellings `each:of` and `each:at` first and computes the source after; they stand only in locals of C. each_over_turn.lm2, a source `numbers[f(0):3]` whose `f`
   collects: `each:at` is in the table before the collection and is not after it. The answer is still 15, the memory was not given out again. The cure: make the two names after the source, or keep them.
2. **A turn that allocates nothing walks the whole live graph.** The patch drops the condition `collected = allocated + 1`. idle_l11.lm2, 100000 live Structures, ten more boundaries with nothing new: 394 million
   instructions become 3318, 0.09 s become 1.09 (no optimisation), about 0.1 s a boundary. What such a turn only drops can wait for the next one that allocates: it holds no more memory than before.
3. No other address is lost that I could find: 341 methods asked by build/texts/alive.py (a pointer made by the run, held by a local alone, read after a call that runs code) give 17 places; twelve are false or are
   kept, `sought` of sys.indexof, `failed` of a handler, `stated`, and the names of an index are only compared, never read through.
4. A failure of compiled code called by the interpreter does not leap over the run: leap_over_run.lm2, 0 runs stand after it. The records of the stack in `pending` are taken off on every way out.
