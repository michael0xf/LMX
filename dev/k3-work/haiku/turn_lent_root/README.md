# turn_lent_root: a lent turn with the root as the lender (haiku, 23 December 2026, for fifth)

**What it checks.** Slice 2 of the turn boundary: the root R0 (the program's root code) lends its turn to a runner B; the written main of the
program (`another` in `kernel/stub.lm2`, the turn loop in `kernel/unit.lm2`) posts the letter, waits until B gives the turn back, and starts R0
again from its entry.

- The first turn of R0 (`TurnLentRoot\run`, the root line `TurnLentRoot\run()`): opens R0's mailbox and its array of children (the root made
  by the stub has neither: `stub.lm2` begin makes a bare Thread), starts the runner B as a child on its own lane, puts a mark into R0's own
  inbox, builds a letter for B, lends the turn (`Schedule\item_runner_letter_donor\lend`), and ends with `sys.endturn()`.
- B (`serve_body`) takes the letter, answers it in R0's inbox, and gives the turn back (`Schedule\item_to_int_lent\returned`).
- The second turn of R0 finds two letters in its inbox (the mark and the answer) and ends the program with 0 (the line says PASS).

**Result.** Translated by generation 2 (built from the tree with fifth's `turn/` and `turn2/` kernel files, over `e356eeb3c`), built with the
Linux flags, run once: **exit 0**, lines «the runner got the letter of the lent turn» and «PASS the second turn stands after the lend, with the
mark and the answer in its inbox».

**Negative control** (`controls/no_answer.lm2`: the runner gives the turn back without its answer): **exit 2**, «FAIL the second turn finds the
mark alone: the answer of the runner did not come back».

**Facts found on the way (for fifth).**
1. The written main is written by the translator: with the translator of j154 (generation 3 of j154's own kernel) the program ends after R0's
   first turn with 0 and no turn loop is in the C. The case must be translated by generation 2 built from the tree with fifth's `turn2/` files.
2. The root made by the stub has no mailbox (`fields\mail` = 0) and no array of children; the test opens the mailbox as `thread.lm2` create does
   (`Post\arena\create`) and the children with `Thread\arena_graph_limit_view\arena_item\children_open`. Without the first, the mark cannot be
   posted (exit 9); without the second, the child cannot be added (exit 23, `arena_parent_child\add` refuses).
3. `unit.lm2` of `turn2/` has 11 lines that `e356eeb3c` has and the file does not (`state\code_root`, the `Names\arena_address\lookup` branch
   for a Structure of a parsed text). Taken as shared; please confirm the base of that file.
4. If the runner never gives the turn back, the written main waits without a timeout (`another`: `while` on the runner): the run hangs; the
   harness reports it as a hang, not as a named line.

**Case.** Root code program: no entry; the file is the program (`prepare_case` of the tree, no entry). Acceptance row: `acceptance_row.tsv`
(entry column empty: the program is its root line).
