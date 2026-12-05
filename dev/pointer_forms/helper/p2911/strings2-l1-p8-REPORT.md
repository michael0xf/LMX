# strings-2 L1 rework: coder review items П8, П9, П11

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec. No builds, no
commits, no WSL writes. The twins (`l1_backend_text.lm2`, `l1_backend_state_helpers.lm2`
in `dev/leaf_writer/opus/l1/tree1c/src/l2src/` and `selfbuild/src/l2src/`) stayed
byte-equal throughout (`cmp` after every edit round).

## П8 — the fence with trailing spaces/tabs; ONE form function

`l1_backend_text.lm2` (tree1c :688–765, selfbuild twin — same lines, byte-equal):

- NEW `fn: l1_block_atom_form (const: (char@: data); size_t: n; size_t@: fence_n;
  size_t@: start; size_t@: stop) int` (:703–751). One read:
  - the leading run of 61 is N, `3..LM_P0_MAX_FENCE_LENGTH` (80U, `dev/l2src_sandbox/l1src/p0.h:42`);
  - then only horizontal spaces/tabs (32/9) may stand (`while: i < n && (data[i] = 32 || data[i] = 9)`);
  - then a line break is REQUIRED (10, or 13+10, or 13 — the byte rule; both branch readers
    bounds-guarded, `i < n`, because the unified fn reads the opener break before the closer is validated);
  - then the trailing run of 61 at the atom end must have exactly N members and the byte
    before it must be 10/13 (the break of the closer line);
  - the body span = after the opener line's break, before the closer line's start; the
    break before the closer is stripped — LF first, then CR if present, exactly as the old
    span fn did, the strips guarded `stop[0] > at` so they never cross the start;
  - writes fence_n/start/stop and returns N, or returns 0 (not a block).
- `l1_block_fence_length` (:756–765) is now the WRAPPER: it calls the form once and returns
  its N or 0. The boundaries are computed once (the coder's «сейчас границы ищутся дважды»).
- REMOVED: `l1_block_atom_body_span` (was :720–760) — its only caller now uses the form call.
  Its comment's byte-rule sentence moved into the form fn's comment.
- The wrapper's same-unit call needed the repo's cast rule («a field of a C struct passed to
  a function of the same unit is not typed» — `dev/leaf_writer/opus/l1/fix_walk_casts.py:2`):
  `l1_block_atom_form((cast: (const: char@) (text\data)), (cast: (size_t) (text\length)), ...)`
  (:762). Without the casts l2trans refused: `762:28: assignment value has unknown type, atom=text`.
  The cross-file call in state_helpers needs no casts (same-unit only).

## П9 — the empty body is legal

Fixed inside the form fn. `===\n===` (7 bytes): opener break consumed → start = 4; closer
run starts at 4, its preceding break is the SAME byte as the opener's, and the strips are
guarded `stop[0] > at`, so start = stop = 4 — the EMPTY SPAN with N = 3 returned. The old
`stop < at` error path is gone (it fired for the CRLF opener `===\r\n===`, where the
opener-break reader consumed to 5 and the LF-then-CR strips reached 4). An error (0) is only
the structure: no line break after the opener (also after skipping spaces/tabs), or fence
runs of different lengths. Verified by reading the seven edge cases: `===\n===`,
`===\r\n===`, `===\r===`, `===\n\n===`, `===\n\r\n===` (all empty spans), `===\nhello\n===`
(span «hello»), refusals (`=======`, `===   ` tail, `=== x`, missing/different closer).

## Callers (`l1_backend_state_helpers.lm2`, tree1c, twin byte-equal)

- `l1_emit_atom_node` (:505–527): the block branch collapsed to ONE form call (:516–520):
  `fence_n := (cast: (size_t) (c.l1_block_atom_form(text\data, text\length, @ fence_n, @ body_start, @ body_end)))`
  under `if: text != 0` (the old code dereferenced `text` only inside the null-guarded
  callee; the guard preserves that), then the emit on `fence_n != 0U` with the form's
  start/stop. The separate `c.l1_block_atom_body_span` call and the intermediate error
  return are gone.
- `l1_node_is_block_string` (:487–491): UNCHANGED — `c.l1_block_fence_length(...) != 0`
  through the wrapper (the task allowed wrapper or form; the wrapper keeps this probe a
  single pass).

## П11 — the second fixtures folder: map and verdict

The twin folder is `l2src/tests/` at the REPO ROOT (git-tracked, same nine names). Map:

- `dev/l2src_sandbox/tests/` — ACTIVE for the nine. Registered in
  `tools/l2_harness.ps1:2960–2968` (fixture `Name` resolved as `$sandbox\tests\<Name>`,
  :13957; `$sandbox = dev\l2src_sandbox`, :76) — the observational `c.puts` channel run by
  direct calls to a running program (eternal-runs rows); also the channel the str07 battery
  ran (item7 graph-check paths are `/mnt/c/.../dev/l2src_sandbox/tests/entry_puts_triple_*`).
  The four asymmetric fixtures here carry the L1 worker's rewrite (working tree,
  uncommitted): seven `"""""""x"""""""`, seven_sq `'''''''x'''''''`, lead `'''"x'''`,
  lead_sq `"""'x"""`, with the two anchor comment lines and the
  `sendMessage: exit(exit_code: 7; ...)` + `return` ending.
- `l2src/tests/` (root) — NOT read by any current build/runner for these nine. It is a
  one-time copy of the sandbox: commit `a3198d62f` (2026-09-25, «the root l2src is a copy
  of dev/l2src_sandbox»), the nine last touched 2026-09-30. Holders of the old spellings
  (`c.puts("""""""x""")` etc., ending `return: 0`). Readers of the root corpus address only
  `.lm1` selftests/headers, never the nine: `l2src/run_foreign_alloc.ps1:49`
  (`l2_foreign_alloc_selftest.lm1`), `tools/run_walk_selftest.py:91` (resolves
  `l2src/tests/*.lm1` predef names inside source texts). The harness's `l2src/tests/`
  strings are the STAGING DESTINATION inside a build output (`$src\l2src\tests`, :1181,
  :1394–1400), not a source read; `tools/build_l2src.ps1/.py` stage and translate
  `dev/l2src_sandbox` (the `l2src/tests/...` strings there are provenance labels of the
  staged copy). One historical replay of the root corpus:
  `steps/witnesses/l2tools170-20261023/replay-results.tsv`; catalog-only:
  `dev/test_migration/sonnet/files.tsv` (both folders listed, unclassified).
  No `.sh`/`.ps1`/`.py` runner references `l2src/tests/entry_puts_triple*`.

VERDICT: no rewrite. The task's condition — «if BOTH folders are read by any
build/runner» — does not hold: no build/runner reads the root nine, so the twin's four
asymmetric fixtures stay as the historical snapshot (that is what «untouched» means here;
«rewritten programs are permanent» is not violated: the root files were never rewritten).

Side observation (outside this request, for the strings-2 slice owner): the ACTIVE
registrations `tools/l2_harness.ps1:2960–2968` still expect the PRE-rewrite outputs
(fence4 row :2961 `Expect = 'l2trans-refuses'`; lead/lead_sq/seven/seven_sq rows
`Says = @('"hello')`, `@("'hello")`, `@('"""x')`, `@("'''x")`). The rewritten sandbox
fixtures print `"x`, `'x`, `x`, `x` and fence4 `""""hello""""` now parses under strings-2.
These rows need their Expect/Says updated before the next harness run; not ordered here.

## Checks

- l2_check (accepted frontend, stage `build2/opus-lw/stand-scratch/src`): ok on all four
  — `dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_text.lm2`,
  `.../tree1c/src/l2src/l1_backend_state_helpers.lm2`,
  `selfbuild/src/l2src/l1_backend_text.lm2`,
  `selfbuild/src/l2src/l1_backend_state_helpers.lm2`.
- Censor scan (`awk '/[\x01-\x08\x0b\x0c\x0e-\x1f]/'`): empty on all four.
- check_dedent (`dev/leaf_writer/opus/l1/check_dedent.py`): «deep dedents: 0» on all four.
- Twins: `cmp` equal for text and for state_helpers (tree1c vs selfbuild).
- `grep -c l1_src` = 0 in all four (still).
