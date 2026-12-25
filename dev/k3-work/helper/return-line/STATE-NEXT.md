# State page: the address row, the return route, the families (helper, 25 December 2026)

Read this first when continuing. Everything here is measured; nothing on main, the joins or the table has been changed.

## Where things stand

- Trial tree (WSL scratch, not shared): /tmp/k3-coder-helper-trial/tree, a copy of origin/main with ONE change: conversion_table.lm2 line 226 `from(arena "int")` replaced by `refused := refused + 0`.
- Its generation-3 tool: /tmp/k3-coder-fast-trial/generations/b/3/lmx (GENERATIONS EQUAL).
- Measured with that tool: refused_return_type PASS (refused by the route, exit 11); lawful_return_type PASS (exit 0); refused_return_structure still exit 15 "a form is not written yet" (an earlier path refuses it before the route).
- Cases and rows are in dev/k3-work/helper/lmx-dev/kernel-3/programs/ (refused_return_type.lm2, refused_return_structure.lm2, lawful_return_type.lm2) and dev/k3-work/helper/tools/lmx_dev/acceptance_cases.tsv (the join204 table plus those rows).
- If /tmp is lost: rebuild from origin/main (git archive origin/main -- lmx-dev tools) and apply the one-line change above.

## Next, in order (Opus, 25 Dec)

1. (4) The Structure case: find the earlier path that answers 15 "not written yet" for a return of a Structure name into an int result (walk.lm2 on main: the return branch, the operand's TYPE for a Structure name, the note that makes routed_into answer 1 or the not-written note). Make it refuse with 11 by the same road as the route (the rule refusal, not the not-written note). Cases: refused_return_structure must become 11, lawful_return_type must stay 0.
2. The families, by the trial tool, SHORT way (LMX_CASE_WAY=short), in order: conversions; decl_zero_*; pointer_*; shared_ref_*; null and truth in conditions (`if: p`, `p = 0`, `p != 0`); c_call_* (a C function that takes int); choose and case on pointers; then the rest in batches of 100, one lane only (room queue, never two at once). For each red case: what it asserts (its table row and its file) and what the red means.
3. The size_t trial, as a separate second trial: conversion_table.lm2 lines 224 and 225 (`from` and `into` of size_t), on its own copy, never together with the int trial.
4. Two lists to fable_pc, with a copy to Opus: (a) what turns red when the int row goes; (b) the same for size_t. Also the question whether a sentence of the book wants either row (LMX_semantics :1983 for a number written into a pointer place; :237 and :257 for the integer routes).
5. Model find on main 10c3b39fc (sljit_emit.lm2 1852 and SljitSignatures 3035): the two-pointer check (kernel/l1_graph.lm2:585-601), no number; a cycle gets its own words, not "not found"; the case in tests/sljit_int.lm2 (Probe group, one past 64 levels) and the case of a ring (changeParent) with what each reader does on it. Only after Opus gives the go.
6. The other silent limits (1348, 1754, 2073, 2451, 2478, 1212, 1459, 2883): by the same list form (widened: items, top, room; addresses taken anew after growth; memory short reaches the caller), one case each, one past the old number, red before the change. Not started.

## Sources of the reasoning

- Address row: conversion_table.lm2 about 224-226; admission addressed at admission.lm2 675-690; the route at walk.lm2 about 7283-7298.
- Analysis: return-line/ROUTE-AND-MODEL-25DEC.md; trial: return-line/TRIAL-ADDRESS-ROW-25DEC.md.

## Step 1 result (25 Dec, late; helper)

- The translator's own words for refused_return_structure (trial run tool.out): "a form is not written yet: name Some" in RefusedReturnStructure\run, exit 15.
- The path: origin/main walk.lm2, lines 10832-10833 (found by content, not by a number from an older base):
  `if: Walk\state_word_to_int\undeclared(state name) != 0` then refuse "the name is not declared" (a rule, exit 11); otherwise `return: Walk\state_form_to_int\note(state "name")` (not written yet, exit 15).
- Cause: Some is declared, so the undeclared test is 0, and the branch writes the not-written note for a declared name used as a value.
- Candidate fix (not written, not tested): for a declared name that is a Structure TYPE in a return into a non-pointer result, refuse with the route words of walk.lm2 ~7298 ("the conversion table has no route from the TYPE of the value to the TYPE of the result"), exit 11. The branch may not have the return's result at hand: check how the return branch reaches this word (the operand is asked through the word path) before choosing the place.
- Then: generations of the trial tree, refused_return_structure must read 11, lawful_return_type 0, and the families (step 2).

## Open request from fifth (25 Dec, not started by helper)

- Six cases of dev/k3-work/fifth/percall/tests/ (stale_int 7, stale_zero 0, stale_bump 221, stale_twice 41, stale_loop 6, stale_actual 14): run them interpreted, as the gives harness of interp_cases does, on origin/main. One table: case, expected, interpreted answer (or the refusal's words). Put it in the helper folder; mend nothing.
