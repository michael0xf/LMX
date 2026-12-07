# H18: nested helpers, step 1 — completeness check FAILED, recount stopped

Status: **stopped** at the check that the catalogue records all calls. As instructed, the candidate recount
(groups with one calling sibling, the new paths, the «stay» and «called from nowhere» lists) was not produced.
The kernel draft was not edited.

## Revision and catalogue

- Checked on HEAD `e00a39b33` (= `origin/main`). The catalogue was rebuilt on it:
  `catalogue_build` run `20261207-120828-c136d2530d93`, producer `2d132d0a…`, `stale: false`, 53 files.
- The same check on the earlier build (revision `72f74d602`, run `20261207-115803-49b09cd1799c`) gives the same
  77 rows. Between the two revisions the kernel draft did not change; only the bootstrap changed (P4 step 4b).
- Freshness: the catalogue was read read-only; a file's rows are used only when its stored SHA-256 equals the
  file on disk. The two `gate.lm2` file rows (kernel, tests) are stale and their files are not on disk; excluded.
- `query_catalogue` cannot export about 3600 rows in bulk, so the join ran over a read-only connection to the
  same catalogue file.

## Method

- Independent call sites: the lexer of `lmx-dev/bootstrap/syntax.py` over the 53 files of `kernel/` and `tests/`.
  A call is a path name with `(` written directly after its last name (same line, column-adjacent). A name
  followed by a space and `(` is not counted (for example `size_t: maximum (cast: …)`, a declaration with an
  initializer); the catalogue has no transition in that form (0 of 3624).
- Each path call is looked up among the catalogue's references on the same file and line.

## Result on `e00a39b33`

| item | count |
| --- | ---: |
| call sites with `(` adjacent, all kinds | 4139 |
| path calls (kernel methods and groups) | 3663 |
| — recorded as `via=transition` | 3586 |
| — recorded only as `via=atom`, resolved to a method | 71 (in 23 files) |
| — recorded only as `via=atom`, resolved to a CODE or DATA name | 3 |
| — not recorded (no reference on the line) | 3 |
| other call sites, not checked: `sizeof` 328, `sys\…` 93, `c.`/`py.` doors 54, bare operators 1 | 476 |

The catalogue holds 3624 transition references: 3586 are the calls above, and 38 are `@name` pointer references
that are not calls (for example `manager.lm2:9`, `@Init: init @Manager\item_to_int\init`). No other transition
is left unexplained.

## Verdict: the catalogue does not record all calls

Two defects. Both stop the recount.

**Defect 1. A bare (relative) call is recorded as `via=atom`, not `via=transition`.** The same construct with a
qualified name is recorded correctly:

- `graph_transfer.lm2:66` `if: Retention\records_value\contains(…)` → `transition` (correct).
- `arrays.lm2:248` `if: count > old_capacity && reserve() != 0` → `atom`, resolved to the method `reserve`.
- `child.lm2:129` `int: admission publishable()` → `atom`, resolved to a method.

71 such calls resolve to a method. Three more are bare calls to names that resolve to a CODE or DATA declaration
(`calls.lm2:103 entry`, `running_work.lm2:109 entry`, `thread_mail.lm2:134 admit`); whether these are calls
is a decision for the lead.

**Defect 2. Lines 95–135 of `platform.lm2` have no nodes in the catalogue.** The file has 117 nodes at lines 52–94
and 74 at lines 136–154, and none at 95–135. Three calls lie in that range and are not recorded at all:

- line 100 `return: int\yield()`
- line 107 `return: Memory\count_size\allocate(1U sizeof(c.HANDLE))`
- line 129 `Memory\destination_value_count\fill(carrier 0 sizeof(c.HANDLE))`

The cause is not determined here. The same range also contains `if: ms = 0U` and `c.Sleep(ms)`.

## What must hold before the recount runs

1. Bare relative calls are recorded as `via=transition`, as qualified calls are. The three CODE/DATA cases need a
   decision: calls, or references.
2. `platform.lm2` lines 95–135 are indexed (nodes and references).
3. After a rebuild on the new HEAD, `count_calls.py` and `calls_gap.py` report zero `atom-method`, zero
   `unrecorded`, and the decided set of `atom-other`.

Only then is the recount of groups with one calling sibling run (`count_calls.py` already gives the call
inventory; the group analysis is the next step).

## Files in this folder

- `calls-gap.tsv`: the 77 call sites that are not recorded as transitions on `e00a39b33` (file, line, call,
  status: `atom-method`, `atom-other`, or `unrecorded`).
- `count_calls.py`: the call counter (bootstrap lexer, adjacent `(` only). Usage: `count_calls.py REPO_ROOT OUT_TSV`.
- `calls_gap.py`: the classifier against the catalogue, read-only. Usage: `calls_gap.py TOKENS_TSV OUT_TSV`.
- `transition_shapes.py`: the shape check of the 3624 transitions (adjacent call, `@` reference, or unexplained).
  Usage: `transition_shapes.py TOKENS_TSV`.

## Not done

- No candidate list, no new-path table, no «stay» or «called from nowhere» list (stopped at the check).
- No edits to `lmx-dev/kernel-draft`.
- No catalogue changes beyond the two `catalogue_build` runs (derived files under `build2/`).
