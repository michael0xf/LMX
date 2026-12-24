# Check of fable_pc's five edits (haiku, 24 December 2026): base f15eab394, the edits in lmx-dev/kernel-3 of this folder

**Result: NOT green on today's translator.** The edits are NOT on the common tree and are not laid there (fifth: do not lay).

- Today's translator (the shared tool, COMMIT f15eab394) on the unedited base tree: the 63 named rows (thread, post_, mail, exchange,
  interpreter, callback, walk_check, physical): 63 of 63 PASS (`named63.tsv`).
- The five edits as written (the field `exchange :@Exchange_Turned`): generation 1 (today's translator) translates the edited kernel
  (exit 0), and TinyCC does not build that C: `lmx.c:12648: error: assignment from incompatible pointer type` at
  `(arena->exchange) = &l_Exchange_item_end_turned_…;`. The struct field `exchange :@Exchange_Turned` becomes `Exchange_Turned * exchange;`,
  while a local place of the same TYPE becomes `T` and builds (`Thread_Enter target = &l_…`, `Callback_Entry callee = …`).
  No product 2, so the 63 named rows were not run on the edited kernel.
- The variant with the field without @ (`exchange :Exchange_Turned`, `run-six-var.sh`): the translator REFUSES it (exit 15):
  `a form is not written yet: an operation whose operands only a conversion joins !=` in `Stub\finish\run`, `Door\item_to_int\turned`,
  `Settle\parent_parent_arena_child_now\one`; and the same words with `\` in `Thread\made_to_ref_lmx\of`, `Exchange\arena_to_names_actuals\opened`
  (comparisons of a place of a function TYPE with 0 for the arena's exchange).

So the five edits need the translator's rule for places of a function TYPE (fifth's slice, after coder's root_call_write) before they can
be green. Sixth edit: only listed (`SIXTH-PLACES.txt`).

Edits in this folder (base f15eab394): kernel calls, thread, exchange, executor, settle, stub, layout; tests exchange_loop, executor_mail,
running, turn_lent, turn_lent_ground, turn_lent_root. The data files pair-corpus.txt and printer-sources.txt name the old aliases too
(they are fixtures, not changed).
