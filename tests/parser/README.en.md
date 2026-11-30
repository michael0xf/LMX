# Parser tests

## Current selection after DATA/CODE migration — 2026-11-30

The incoming current/expectations.json contained 715 records. The 52 records
whose sources used removed executable fn/sub wrappers have been retired;
the other 663 records retain their original contents. Exact original source
bytes and the complete former JSON are preserved in
[history](history/call_data_revision_2026-11-30/README.md). Their trees and
quoted authorities are historical evidence, not a fresh run of this edition.

[call_data_revision](current/call_data_revision/pending.json) supplies 51
modern DATA/CODE P0 counterparts, one explicitly retired fn-header-specific
negative, and one additional raw-name case. The written name fn remains
ordinary graph data; removing a built-in receiver does not prohibit its name.
[data_frames](current/data_frames/pending.json) adds 12 canonical sources for
shared DATA, separate CODE locals, R0 and the pure graph. New P0 inputs remain
pending until the real parser is observed; no trees or diagnostic codes have
been fabricated.

The complete L2 selection and precise missing ABI/contracts are in
[migration.json](../l2/current/migration.json). The static
[check_migration.py](../l2/current/check_migration.py) verifies complete
mapping and preserved bytes; it does not parse LMX. Production parser,
build and runtime for the new sources are **NOT_RUN**.

## Dynamic revision, 2026-11-29

[current/dynamic_binding](current/dynamic_binding/README.md) contains ten exact LMX
copies of revised documentation examples: seven binding cases and two fused
examples with complete computed-type formals and explicit actuals, plus the
matrix bridge models with ordinary locals and explicit paths. Provenance
and SHA-256 are in [pending.json](current/dynamic_binding/pending.json); the
18 semantic observations are in the
[L2 expectations](../l2/dynamic_binding/expectations.pending.json).
Production parser/runtime: **NOT_RUN**. Obtain and review real P0 trees before
registering the new sources in the current expectations.json. The dated count of
697 belongs to the 29 November packet; the incoming 30 November snapshot
had 715 entries. The current 663-entry selection is explained above.
Historical goldens were not regenerated. Pending data is
not a new runner; byte-for-byte synchronization is not a parser-test pass.

## Provenance and existing verification procedure

Migration proceeded in order: `lingvamyxa_old_worked_version` → `lingvamyxa` → `L1`. The old projects were not modified. All recursively discovered `tests/**/*.lmx` from these three trees are retained; matching paths and SHA-256 use one copy, while differing versions remain separate files. Each file's provenance, size, and SHA-256 are in the [manifest](../../provenance/parser-tests.json).

| Stage | Selected source files | New copies added |
| --- | ---: | ---: |
| Old working version | 169 | 169 |
| lingvamyxa | 294 | 125 |
| L1 | 501 | 321 |
| Additional lingvamyxa_prev audit | 119 | 0 |
| Total retained | | 615 |

The migration contains 184 versions of P0 `.lmx` inputs; 301 frozen `printTree.lm0` golden files; 78 tree/metadata contract files; 43 expression and C-surface test inputs; 7 historical harness files; 1 support file and 1 source used as a parser-acceptance input. A `trans_` prefix on some `.lmx` names does not imply semantic validation: in the P0 corpus these are parse-only inputs.

All 119 `.lmx` inputs in `lingvamyxa_prev` were additionally checked: every one is already represented by a byte-identical copy. Their provenance was added to those same manifest records.

The supported current-case check is the existing L2/L3 tool's `parser-suite` command. It takes a built graph tool and expectation JSON; each source is parsed once without rebuilding. It checks the complete tree or explicit fragments, and checks the P0 error code, line and column separately from process exit. Raw output and the result table are retained in a new OUT directory. A timeout or crash does not substitute for the required diagnostic.

From a new private working directory, with absolute paths:

```text
TOOL 0 entry 0 -- parser-suite REPO GRAPH_EXE REPO/tests/parser/current/expectations.json NEW_OUT
```

The boundary receipt is taken by the same tool's `parser-bounds` command. For each case P0 accepts, the graph tool's `p0 FILE bounds` turns on the optional observation of bounded forms and checks it against the bytes of the source and the tree: the opening delimiter stands where the row says, the expected closing delimiter of its kind stands where the row says, the owner of the form resumed right after it, only layout stands between that position and the next place the tree begins a node, and the forms lie one inside another instead of crossing. Cases P0 refuses are not run: their receipt is the diagnostic code, line and column of `parser-suite`. Summary line: `PARSER-BOUNDS cases N rows R nested X empty Y multiline Z mix M failed F`. The command `p0 FILE boundaries` prints the rows of the observation themselves.

```text
TOOL 0 entry 0 -- parser-bounds REPO GRAPH_EXE REPO/tests/parser/current/expectations.json NEW_OUT
```

Reading in parts. The `parts` property of a case names how the file is cut: `lines` (at the start of every line), `bytes` (at every byte), `offsets:k1,k2,...` (the given offsets), `chunk` (the whole file is one part, closed by an append of zero bytes); the prefix `each:` makes every cut a reading of its own of two parts. `parser-suite` passes it to the graph tool as the command `p0 FILE parts HOW`: the tool reads the file whole, then gives the same bytes in parts to the real parser and compares every reading with the reading whole — the status, the diagnostic (code, line, column, text), the tree (kind, flags, ranges, text, fields, bodies, trailers, marks), and with `boundaries` the rows of the observation. The source may be accepted or refused alike. The print is that of `p0 FILE` for the last reading in parts; the last line is `PARTS parts N need-more M readings R equal E moves V` (the answers `need more`, the readings, the readings equal to the reading whole, and the moves of the block of the source). The exit code is 0 when every reading equals the reading whole, and 2 on a difference or on words not understood. After the way of cutting two words may stand, each one argument. `waits` prints, right after every answer `need more` of the reading, the line `WAIT offset O line L phase P nodes N` (the start of the layout event the reader waits for, the phase of its step, the count of the nodes of the tree built so far), the dump of that tree and `WAIT-END`. `deep` makes the control of a repeated `continue` compare a fingerprint of the tree, of the rows of the observation and of the diagnostic before and after it (and not only count the nodes); the word is for small fixtures.

Parser and tool sources are in `selfbuild/src` and `selfbuild/tools`. `tools/run_parser.py`, the old `printTree`, root `l1src` and `dev/` remain historical material, not a supported fallback. Documentation is checked by the language-owned `docs check` command in [READ.ME](../../READ.ME#docs-cycle). The old profiles and dated run results described below are history.

`historical` checks the 131 cases in the old manifest: exit code and exact tree bytes, or error code/line/column. `previous-l1` checks the same corpus with pinned previous L1 admission changes. These profiles are historical regression, not a statement of the new norm. `current` checks new author clarifications; it must expose old implementation mismatches rather than conceal them. Rejection, crashing, and timeout are not interchangeable successful negative tests.

When an author rule changes the tree for a legacy case, imported goldens stay byte-immutable. Record each intentional divergence in `tests/parser/previous-l1/divergences.json` with a separate golden under `tests/parser/previous-l1/goldens/` (never under `imported/`). The `previous-l1` profile replaces that case's expected stdout, tags it `diverged`, and refuses a map golden that is still byte-equal to the imported one or a name absent from the manifest. Summary line: `previous-l1: N passed (M diverged as recorded), F failed`. Verified 2026-09-23 with P0 sole anonymous argument-container normalize: **131 passed (8 diverged as recorded), 0 failed** (123 imported matches + 8 recorded divergences).

Verified on 2026-09-19:

- Historical `printTree.lm0.exe`: 131/131 historical expectations matched.
- `L1/build/l1trans/gen2/printTree.exe`: 131/131 previous L1 expectations matched.
- New `receiver:` / `---`: current L1 rejects with `P0 parse error 32 at 1:1`; the historical parser accepts but loses the empty Structure argument. Neither conforms to the author's clarification.
- Control `receiver: ()`: both parsers retain one field containing an empty Structure.

Exact executable hashes and results of that historical run are in the [migration verification report](../../provenance/parser-verification.json). Other migrated scenarios and metadata/expression checks are retained, but that run is not claimed as their complete execution.

The September 20 correction was separately verified in `dev/l1src_sandbox`: **13/13 current tests** and **131/131 previous-L1 expectations**. Exact trees cover both forms, comments, a nested body, an empty colon trailer and two consecutive receivers. Actual argument absence before EOF, `;` or `)` still produces error 32. Stable sources are unchanged; the new behavior requires the dev driver documented above. Its `predef` explicitly selects the dev parser because the translator embeds dependencies in C.

Do not regenerate historical goldens to obtain a green result. New-language tests and old snapshots must remain distinguishable. In particular, check the presence of the empty Structure, not merely a successful exit code.
