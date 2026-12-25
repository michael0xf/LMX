# The alias cycle check in the interpreter (helper, 24 December 2026)

Asked by Opus (24 Dec): replace the alias count (depth > 16, which refused a lawful chain of 17 silently) by a cycle check with no number; cases for a chain of 17 and for a true cycle; base the join of 204.

## What changes

- `layout.lm2`: a record `PathVisit` (given, method, above), after `FailureVisit` (the walk's own ring record, same shape).
- `interpreter.lm2`: `state_bytes_count_depth_to_ref_lmx` becomes `state_bytes_count_above_to_ref_lmx`; its `depth` formal becomes `above :@PathVisit`. Before following an alias, the read checks the reads above it: the same name read from the same method again is a cycle. A cycle keeps its words in `state\library_rule` (the existing mechanism of the method-address refusal, interpreter.lm2:2190), refuses, and returns 0. Each recursion passes the current read as the link.
- The key is (name, method at entry), not the text alone: the walking method changes during a read (interpreter.lm2:1571), so a text-only key is not exact. Termination: the keys are finite, so no count is needed.
- `tests/interpreter_alias_chain.lm2`: two cases in the shape of `tests/interpreter_alias.lm2`. Case 1: seventeen aliases, L0 names the signature `data`, L16 is used; f(4) is 5. Case 2: C0 and C1 name each other; refused with "an alias that leads back to itself from the same method is not interpreted".

## Results (commit bb7bdfc9e, the fixed tree, the generation-3 tool)

- Generations of the changed kernel: equal (GENERATIONS EQUAL).
- `interpreter_alias_chain`: PASS (both cases). On the base: FAIL exit 1; its words were "a place of this TYPE is not interpreted yet", a lawful program refused.
- Existing alias cases on the fixed tree: `interpreter_alias`, `layout_alias`, `signature_aliases`: PASS.
- The cycle's words survive the callers only through `library_rule`. Without it, the callers overwrote them ("a place of this TYPE..."); that run is the reason for the change (kept in the log of this session).

## Patch against the join, not a copy

The join of 204 worktree has uncommitted changes in `interpreter.lm2` and `layout.lm2` (1161 lines added, 34 removed). A full copy of the commit's file would revert them. So the change is `alias-cycle.patch`. Dry run on copies of the join's working files: all six hunks apply (interpreter +417 lines offset, layout +40). The new test is a new file.

## Open for the author

- `library_rule` is sticky (nothing clears it in the interpreter; the existing mechanism works the same way). The first refusal of a run is the one that stands; a refusal that a caller catches and recovers from could leave the cycle words behind. Judge whether that matters.
- The `ai_message` row is not in the join's working table (0 matches in tools/lmx_dev/acceptance_cases.tsv); the table here is the commit's copy plus this row.
