# correspondence (helper, 29 December 2026; coder's request, through fable_pc): texts for the table after satisfies

Nothing is run here. The rows are in rows.tsv (case, file, entry, expected exit, note).

## Sources (finder, 29 December)
- satisfies: LMX_semantics.en.md:223 («checks the fields used by Consumer»), :1436 (the structural model: the fields may appear in different orders in the model and the candidate), the example T01 at :1441–1446 (CoordinateModel x, y; Scrambled with another order and the field extra).
- merge(Model; Later) with slots 0 and 2: not in the book. The book has merge(@Original @Replacement) at LMX_semantics.en.md:2593 (no semicolon). Case 1 is therefore a DRAFT.
- The form p :@Model @Other: the book's T01 uses view :@CoordinateModel @Scrambled (a bound local). Case 2 uses the same target as a formal p :@CoordinateModel of Consume\touch.
- satisfies with a test that counts: no call form with a test found in the book (finder). Case 3 is a DRAFT with a placeholder call.

## Files
- case2_param_run.lm2, case2_param_root.lm2: case 2 — syntax checked (passed on the kernel-3 reader).
- case1_witness_DRAFT.lm2: case 1 — DRAFT, not checked, compiled road only.
- case3_satisfies_DRAFT.lm2: case 3 — DRAFT, not checked, compiled road only.

## Not duplicated
The local form of T01 (view :@CoordinateModel @Scrambled, expected 189) is slice1a's s1a_t01_run; it is not repeated here.
