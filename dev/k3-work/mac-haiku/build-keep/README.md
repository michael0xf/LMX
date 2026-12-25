# build-keep: what was in mac-haiku's build folder

Kept from `build/mac-haiku/` before its run folders were removed (25 December 2026), on the author's rule: run folders are removed once read,
and the authored files and the results that git did not have are kept here, with their paths relative to `build/mac-haiku/`.

- `forms/` — the form test programs (`programs*`) and their run results (`runs/*.txt`), the `table-*.tsv` are tracked elsewhere in this folder.
- `routes-results/genG/` — the batch programs of the route experiment (`attempts/`), the log and the observed table.
- `c-calls/`, `c205-run/`, `sljit-run/`, `rows/`, `profile/` — result tables and summaries of the runs named by the folder.
- `real/fake_probe_zero.py` — a probe script.
- `commander-help-72a6c2f31-215955/` — four files of the commander help check (its sources, not tracked under these names; `endpoint.md` is tracked elsewhere).

Copies of the repository's own trees and generated builds were not kept: they are reproduced from git.
