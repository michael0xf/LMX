# turn_lent: a lent turn (haiku, 23 December 2026, for fifth)

**What it checks.** The protocol of `kernel/schedule.lm2` (`item_runner_letter_donor\lend`, `item_to_int_lent\returned`) and the boundary in
`kernel/thread.lm2` (`item_entry\dispatch`, the part marked «A TURN THAT IS LENT»), with `sys.endturn()` of the same kernel.

- R0 starts a runner B (`serve_body`: takes the letters from its inbox, answers each one with a letter in the asker's inbox, then gives the
  turn back with `Schedule\item_to_int_lent\returned`) and a child A (`lend_body`), each on its own lane (`spawn`, as `ParserService` start).
- A's first turn: builds a letter for B (`Deliver\arena_destination_payload\create`, donor arena of A), lends its turn to B
  (`Schedule\item_runner_letter_donor\lend`), then `sys.endturn()`. The boundary posts the letter to B once.
- A's next turns: while the turn is lent, the body does not run. After the return, the answer is in A's inbox: the body ends the program with 0.

**Exit codes.** 0 = PASS (the line says so). Each FAIL line names its check and ends the program with its code:
60 no schedule · 61 the body ran while its turn was lent · 62 the child does not see two children · 63 no runner beside it ·
64 no donor arena · 65 the letter could not be lent · 70–73 the runner (letter without asker, no arena, answer not posted, return refused) ·
4 the child never ended (the letter did not come back: R0's close times out) · 5 the program ended without the answer.

**Case.** Entry `TurnLentCheck\run`, test file `turn_lent.lm2`, expected exit 0. The row for the acceptance table is in `acceptance_row.tsv`.

**Tree.** `main` HEAD with the endturn kernel of main and fifth's additions merged three-way (`layout.lm2`, `thread.lm2`: base `c52b4b2bb`,
ours main, theirs fifth's file; `schedule.lm2` taken from fifth's folder, since main did not change it). The merge had no conflicts.
Translated by the product of j153 (`generations/b/3/lmx`), built by TinyCC with the Linux flags.

**Status.** Native syntax check accepted (`kernel-3 reader`). Translated by the product of j154 on main `91ff46e92`, built by TinyCC (Linux flags),
run once: **exit 0**, the lines «the runner got the letter of the lent turn» and «PASS the runner answered by letter, the turn came back, and the body ran
after it». No complaint at the exit from A's lane (`Platform\code\exit(0)`).

**Negative control** (`controls/no_return.lm2`, the return of the lent turn disabled): **exit 5**, «FAIL the program ended without the answer».
R0's `close` answered 0 at once, so the timeout path (exit 4) was not reached; the test is not 0 without the answer, which is what the control checks.

**Two facts found on the way.** The executor's opener starts R0's parser as a child (`executor.lm2:132`), so R0 has three children, not two;
the runner is found as the child that is neither A nor the parser (the parser is `roots\parser` of R0's arena). The children are made in `run`,
before R0's entry: an entry that runs again starts nothing new.
