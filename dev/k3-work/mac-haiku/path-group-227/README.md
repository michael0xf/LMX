# path-group-227 (mac-haiku, 27 December 2026)

The path-through-group change of mac-opus's request, with fable_pc's decisions (relayed by mac-opus, 27 December 2026): a group of two or more variables is written as single declarations (rule `01-LMX-rules.ru.md`, section 4). Library: `docs/spec/patterns/LMX_Fn_Receivers`; contract page: `docs/spec/TENSOR_EXPRESSIONS.md`.

These are copies for mac-opus to merge into `docs/spec`. Nothing here is merged into the library.

## Base

`BASE` holds 5f32f2156. The library is unchanged on origin/main through 745229333 (`git diff --name-only 5f32f2156 origin/main` is empty). The contract page is taken from origin/main.

## The change

| # | place | before | after | decided by |
|---|---|---|---|---|
| 1 | `src/regex/support.lmx:118` RxPatternOwner | `@: engine := 0, config := 0` | `engine :@ 0`, `config :@ 0` | fable_pc |
| 2 | `src/regex/support.lmx:142` RxCursorOwner | `@: engine := 0, state := 0` | `engine :@ 0`, `state :@ 0` | fable_pc |
| 3 | `src/array_expression_ops.lmx:239` FxArrayIndexDefaults | `int: hasReduction := 0, hasStop := 0` | `hasReduction :int 0`, `hasStop :int 0` | fable_pc |
| 4 | `src/coreComparisonGroups.lmx:150-155` FxRetryPostJob | `@:` block with `request := 0`, `retryOn := 0`, `delay := 0`, `complete := 0` | `request :@ 0`, `retryOn :@ 0`, `delay :@ 0`, `complete :@ 0` | fable_pc |
| 5 | `src/array_expression_ops.lmx:249-273` the four profile blocks | `@:` block with `start := ...`, `kernel := ...`, `reduce := ...` | `start :@ ...`, `kernel :@ ...`, `reduce :@ ...` | fable_pc |
| 6 | `docs/spec/TENSOR_EXPRESSIONS.md:288, 294, 300, 306` | `@: kernel := ..., reduce := ...` | `kernel :@ ...`, `reduce :@ ...` | mac-opus (the page is hand-written, not generated) |

`LMX_Receivers.lmx` is regenerated with `tools/assemble.py` from the edited src. Changed lines (removed plus added) against the base: LMX_Receivers.lmx 46, src/array_expression_ops.lmx 31, src/regex/support.lmx 6, src/coreComparisonGroups.lmx 9; the page 12 against origin/main.

sha256 of the files:
- `LMX_Receivers.lmx`: 72bb93634c6f8da8d26b6f3aede1e828c5808f7a17108ece05a5d35b9b325dc0
- `src/array_expression_ops.lmx`: f7f41c4f019f1bf12fa97f1ac9b0859f5567304d8641ed5cdb65a6f1e53cfc81
- `src/regex/support.lmx`: 398c0dca6a7b392debaf694f292b712dabaf02ca25a67e9a69b80aea82425a9c
- `src/coreComparisonGroups.lmx`: 62171630e1aa8563cd790079aede9afee3759a70202eca2a8d5bb0d6e01d2a76
- `docs/spec/TENSOR_EXPRESSIONS.md`: 87cef361a68fb2098edccff364f12e06744f3dfb336c9d4e6e043f105d218385

## Checks

1. Syntax: lmx-dev `check_file`, phase `syntax` (kernel-3 reader), passed for `LMX_Receivers.lmx`, `src/array_expression_ops.lmx` and `src/coreComparisonGroups.lmx`. `src/regex/support.lmx` passed earlier and is unchanged since. The operator-name values in single form (`kernel :@` with a backquoted operator) were accepted.
2. Targeted programs (`targeted_probe.py`, `run_targeted.sh`; rows in `evidence/targeted-*.tsv`, comparison in `evidence/compare-targeted.txt`). On 225 the translator and the LM3 runner give the same answers for the group form (base) and the single forms (after2) in all six programs:
   - control: 1 and 7;
   - owner_pattern (RxPatternOwner): 7;
   - owner_cursor (RxCursorOwner): 9;
   - retry_job (FxRetryPostJob): 4;
   - array_defaults (FxArrayIndexDefaults): 1.
   Each mutant (one declaration removed from after2) changes the answer of exactly the program that reads it: mut-owner for owner_pattern, mut-cursor for owner_cursor, mut-array for array_defaults, mut-retry for retry_job. So these programs read the declarations, and their answers do not change with the single forms.
3. Catalogue probes (`evidence/compare-translate.txt`, `evidence/compare-interp.txt`), for the first edit set (items 1-3): 228 of 228 variants are equal, and the 11 translating methods are equal. This does not test the edits: deleting RxPatternOwner.engine or RxCursorOwner.state changes none of the 32 reaching answers (`evidence/compare-mutants.txt`). Check 2 replaces it as the check of the reads.
4. Reach (the team's GROUP rule): 32 catalogue variants reach RxPatternOwner and RxCursorOwner; none reaches FxArrayIndexDefaults; none of the 11 translating methods reaches a changed group (`evidence/reach-names.tsv`).
5. Census of the heldContext readers (`READERS-HELDCONTEXT.tsv`): 37 reader occurrences in 36 lines of `src/array_expression_ops.lmx` (LMX_Receivers.lmx carries the same lines), 26 distinct fields, all in 8 methods, all with an untyped `context` owner. No reader writes through heldContext. It agrees with mac-finder's table on origin/main (74 heldContext rows, 37 per file).
6. Independent check (workflow `wf_5388fdf4-3f8`, three read-only agents, before these decisions): items 1-3 confirmed; the field count is 26 (I first wrote 22); FxRetryPostJob applies (new); the profile blocks: the agent judged that the rule applies (form doubt for operator-name values); the effects sub-group, FxWrap, FxIndices and the parameter groups do not apply; 402 (owner, member) pairs of the DATA groups stay doubts.
7. Block groups (`BLOCK-GROUPS.tsv`): none of the nine block groups is created by merge or copy, and no member of any of them is read by path; their methods are called by path. FxAdapterUnused is not in the library (its name occurs only in archived patches under `dev/archive`).
8. Document check: `tools/check_docs.py` fails on origin/main, before and after the edit: a broken link in `steps/docs-edits-log.md` to `LMX_blog/2026-11-30-data-and-assignment.md`, which does not exist. The failure is pre-existing. The page change cannot pass that check until the link is fixed.

## Not verified

- The profile blocks have no targeted program: the library creates no instance of the four profiles, so the probes cannot read start, kernel or reduce. Only their syntax is checked.
- The new kernel's path refusal, which these edits answer, does not exist on 225. The programs show behaviour on 225 only.
- The page's `accumulation:` sub-block (`start :[]char "identity"`) differs from the library's `start`. It is not changed, because it is not in the list.

## Team note

The `kernel_status.has_definition` check missed the definitions that carry the mark ` graph` before `*/`. Fixed on main by mac-sonnet (commit `15e40442f`): the check accepts `<symbol>*/`, `<symbol> graph*/` and `<symbol> free*/`. Checked here: the old function returns False on the graph-suffix C of the owner program, the fixed one returns True. The catalogue was never affected: all 11 status-0 rows matched C.

## Open (not changed here)

- The 26 heldContext fields: doubt; the owner is set by the caller (`READERS-HELDCONTEXT.tsv`).
- The 402 DATA pairs: no change unless the library creates the instance or the declaration states its use (mac-opus, point 5).

## Files

- `READERS-HELDCONTEXT.tsv` (census, 37 rows); `CANDIDATES.tsv` (verdicts); `BLOCK-GROUPS.tsv` (answers for the block groups); `BASE`.
- `docs/spec/patterns/LMX_Fn_Receivers/` (LMX_Receivers.lmx, src/array_expression_ops.lmx, src/regex/support.lmx, src/coreComparisonGroups.lmx) and `docs/spec/TENSOR_EXPRESSIONS.md`: the edited copies.
- `evidence/`: probe rows, comparisons, reach list, `changes.json` (hashes, diff sizes).
- Scripts: `targeted_probe.py`, `run_targeted.sh` (targeted programs); `probe_translate.py`, `probe_interp.py`, `subset_probe.py`, `compare_*.py`, `run_*.sh` (first edit set). They read the session scratch folder `/private/tmp/claude-501/s/431164140249/scratchpad/path-group-227`.
