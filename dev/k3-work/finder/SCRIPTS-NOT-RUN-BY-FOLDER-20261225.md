# Scripts nobody runs, by folder (finder, main 7c8493e9a at the pull; read only)

Nothing removed. Per-file table: `dev/k3-work/finder/SCRIPTS-NOT-RUN-REFINED-20261225.tsv`. The earlier list (413) stays as it was: `SCRIPTS-NOT-RUN-20261225.tsv`.

## What was taken out of the 413 first

- RUN-BY-PATTERN: 76 — named by a `discover -s DIR -p PATTERN` command in a documented command or a JSON verification record (docs/core_catalog/tools/ARGUMENT_HELP_ROUND2.md:105, docs/spec/reference/operation_forms/README.md:14-15, tools/lmx_dev/VERIFICATION.md:20, tools/astra_mcp/README.md:129, html/site-search.README.md:132, steps/claude-bridge.md:14, tests/validation/repair_20261214/support_checks.json).
- RUN-BY-REVIEWER: 15 — tests of lmx-dev/js-parser and tests/viewer: run by the reviewer at every index. This comes from the reviewer's statement; no caller in the repository.
- RUN-BY-HAND-DOCUMENTED: 25 — named inline in a documented command (backticks in prose, e.g. docs/core_catalog/sqlite_catalog/README.ru.md:302 for emit_schema.py). A person runs them by hand, so they are not in the list of nobody.
- EXCEPTION-BROWSER: 2 — lexer.mjs and what the browser imports from it (the static import closure from html/*.js and lmx-dev/js-parser/highlight.mjs; `./x.mjs` imports are followed here).
- Left: 295 in 34 folders. Of these, 14 are writers whose output the site refers to.

Method limits: no caller found by name in the roots (AGENTS.md, AGENT_RULES.md, READ.ME, to_*.md, steps/current*, .github, .mcp.json, check/build scripts, top-level tools, reader files), nor in a documented command line, nor by a discover pattern. Directory loops in library code were not counted as runs (they are the code's own globs).

Classes: **A** makes something that still stands (the script writes an output a page of ours refers to; rebuilding that page needs it); **B** a check nobody runs; **C** the trace of finished work.

## Folders

| folder | files | lines | last commit that touched one of them | what they were for | class |
|---|---:|---:|---|---|---|
| `docs/spec/patterns` | 103 | 9146 | e642a2901 2026-12-18 Acceptance tool: the guard counts 61 types | example programs and validators of the pattern comparison; regenerate_publication.py and rebuild_manifests.py make the pattern publication manifests (21 site pages link the folder) | C |
| `lmx-dev/redesign/sonnet` | 45 | 10298 | 00d0c7607 2026-12-20 kernel-3: bridges 1 and 3 to the former road are down: the Builder reads the extents the R | probes, samples and generators of the kernel-3 redesign by Sonnet (several marked RETIRED) | C |
| `lmx-dev/redesign/haiku` | 28 | 5225 | 2787720cd 2026-12-14 redisign 5 | probes and inventories of the kernel-3 redesign by Haiku, for the ABI and the first build | C |
| `docs/core_catalog/tools` | 18 | 3748 | 9ed9cbd2d 2026-12-16 Publish kernel package paths with one dot at the first boundary. | generators of the core catalogue (rebuild_core.py, argument_*semantics.py, apply_package_notation_docs.py write outputs the site refers to); check_* are checks nobody runs; one-off audits are traces | A+B+C |
| `docs/spec/comparision` | 17 | 1587 | c2ae59ed5 2026-12-14 redisign 4 | rebuild* refresh the comparison extracts and pages (5 site pages link the folder); validate/check scripts are checks nobody runs | A+B |
| `docs/com.mtk.map/validation` | 12 | 3179 | 1118e79e0 2026-12-24 [astra] MCP and Commander through one L3 text endpoint: the owner runs in kernel-3, the Py | TEMPORARY wrappers that checked a Mix draft of the old application; commander_help.py writes an example file (one output the site refers to) | C |
| `tools/lmx_dev` | 10 | 1384 | 50bf6699d 2026-12-25 tools: a wrong row of the acceptance is red; the daily cycle holds the whole place only fo | check and probe tools of the MCP service (unit_reach.py, bounds_check, verifiers); daily_wsl.sh is the daily full cycle, named by no caller in the repository | B |
| `docs/spec/tools` | 7 | 2080 | 57d36ea7a 2026-12-13 Align graph values, typed context and shared operator calls across the LMX docs and Astra  | reference models and checks of the array and expression rules (v0.4 tensor contracts) | B |
| `claude_chat` | 6 | 929 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | bridges of the Grok and Codex message channels (1 December 2026 and earlier) | C |
| `tests/parser/imported/02-lingvamyxa` | 6 | 816 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | PowerShell runners of the imported old L1 parser corpus | C |
| `tools/lmx_dev/tests` | 5 | 248 | dcec91ba4 2026-12-24 tools: the door of a running program: arguments of the start, later answers of one documen | support doubles of the tests run by discover (fake door, recorder, slot fixtures) | B |
| `lmx-dev/js-parser` | 4 | 597 | b308e67dc 2026-12-25 js-parser: a path is grouped by the table of operations, as the kernel's Reader does it | JavaScript parser modules of the reference parser not reached from the reader (cli, index, model, regions and the like) | B |
| `claude` | 3 | 56 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | batch starters of the Claude chat sessions (1 December 2026) | C |
| `docs/runtime_server/native` | 3 | 267 | 1118e79e0 2026-12-24 [astra] MCP and Commander through one L3 text endpoint: the owner runs in kernel-3, the Py | hand-run node checks of the runtime server (session, network, policy, provider); check.sh does not name them | B |
| `tools/lmx_dev/previous-lmx-implementation` | 3 | 776 | 4e0072d05 2026-12-11 [codex] move lmx-dev runtime to build and venv | verifiers of the previous lmx-dev implementation (moved to build and venv on 11 December 2026) | C |
| `docs/core_catalog/bridge` | 2 | 235 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | tests of generated gates (shim, profile gate); nobody runs them now | B |
| `lmx-dev/redesign/astra` | 2 | 186 | 2787720cd 2026-12-14 redisign 5 | one-shot source migrations of the restored trees (14 December 2026) | C |
| `lmx-dev/review/fable-20261207` | 2 | 97 | 2787720cd 2026-12-14 redisign 5 | measurement and emit probes of the bootstrap, 7 December 2026 | C |
| `lmx-dev/review/fable/tools` | 2 | 121 | 06268bfb4 2026-12-14 [fable] Appendix on the leftovers of removed forms (census by haiku) and a correction of r | census of removed forms, 14 December 2026 | C |
| `tests` | 2 | 232 | 2787720cd 2026-12-14 redisign 5 | repair helper of 14 December and a test of the retired grok bridge | C |
| `tests/parser/imported/03-l1` | 2 | 274 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | PowerShell runners of the imported L1 parser | C |
| `docs/c99_archive/tools` | 1 | 141 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | retention audit of the C99 archive (30 November 2026) | C |
| `docs/core_catalog/types` | 1 | 28 | 4d3f9e9da 2026-12-07 html | check of the C ABI types of variadic arguments | B |
| `docs/spec/examples` | 1 | 217 | 57d36ea7a 2026-12-13 Align graph values, typed context and shared operator calls across the LMX docs and Astra  | demo of two operands with native GPL libraries | B |
| `docs/spec/reference` | 1 | 60 | 57d36ea7a 2026-12-13 Align graph values, typed context and shared operator calls across the LMX docs and Astra  | executable specification model; a check | B |
| `docs/tools` | 1 | 112 | 2787720cd 2026-12-14 redisign 5 | documentation projection of the expression catalogue; the output is not confirmed on the site | A? |
| `fable_chat` | 1 | 261 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | agent starter of the Fable chat (1 December 2026) | C |
| `lmx-dev/libraries/number/tests` | 1 | 50 | 0e2ced3a1 2026-12-25 kernel-3: a place that has no value yet is read by no program in silence; the method hande | one test of the numbers library run on the Mac by hand | B |
| `lmx-dev/redesign/fable` | 1 | 221 | 2787720cd 2026-12-14 redisign 5 | census of frames of the kernel, one probe | C |
| `lmx-dev/review/astra/23-Dec-2026` | 1 | 151 | 1a22686f8 2026-12-23 Review kernel-3 for Fable on 23 December 2026 | replay of 23 December observations | C |
| `lmx-dev/review/astra/24-Dec-2026` | 1 | 242 | ec44a3391 2026-12-24 Review kernel-3, draft reuse and MCP catalogues for Fable on 24 December 2026 | replay of 24 December review | C |
| `memory` | 1 | 118 | 96289d2d8 2026-12-01 [helper] L1.3: the deferred reach loads its row; a computed NUMBER copies into the frame l | one-off send script | C |
| `tests/doc_examples/tools` | 1 | 20 | 18f6b4a70 2026-12-15 Make documentation generators host-independent | unit test of a finished merge of documentation sources | B |
| `tests/l2/current` | 1 | 51 | 2787720cd 2026-12-14 redisign 5 | combiner of reviewed migration maps | C |

## Generators: does a page that stands on the site depend on them

Checked: each writer's tracked output literals, and whether the output's basename appears in html/. 14 writers name an output the site refers to; for these, losing the script means the page can no longer be rebuilt from its source (the output stays until someone rebuilds it):

- `docs/com.mtk.map/validation/temporary/commander_help.py` — writes docs/com.mtk.map/lmx_commander/examples/keys.lmx; docs/runtime_server/fixtures/catalogue/queries/00_validate.sql; site refers to html/commander-service.en.md; html/search-index/manifest.json
- `docs/com.mtk.map/validation/temporary/web.py` — writes html/reader.js; html/viewer.css; site refers to html/examples.html; html/examples.html
- `docs/core_catalog/tools/apply_package_notation_docs.py` — writes docs/core_catalog/bindings/help/base_cmpfit.md; docs/core_catalog/bindings/help/base_cmpfit.ru.md; docs/core_catalog/bindings/help/documents_gumbo.md; site refers to html/operators/math-fit.en.md; html/operators/math-fit.ru.md
- `docs/core_catalog/tools/rebuild_core.py` — writes docs/core_catalog/core/selfbuild_index.lmx; docs/spec/L2_spec_en.md; docs/spec/LMX_semantics.en.md; site refers to html/search-index/manifest.json; html/LMX_semantics.en.md
- `docs/spec/patterns/tools/rebuild_manifests.py` — writes docs/spec/ARCHIVE_MANIFEST.json; docs/spec/patterns/LMX_Fn_Receivers/MANIFEST.json; site refers to html/search-index/manifest.json
- `lmx-dev/redesign/astra/migrate_restored_sources.py` — writes lmx-dev/redesign/astra/restoration_manifest.json; lmx-dev/redesign/astra/restored_source_migration.json; tests/migrate_repair_20261214.py; site refers to html/search-index/manifest.json; html/search-index/manifest.json
- `lmx-dev/redesign/haiku/parser-port/author-set/steps_map.py` — writes tests/parser/current/expectations.json; site refers to html/search-index/manifest.json
- `lmx-dev/redesign/haiku/stage-0/freeze_inventory.py` — writes lmx-dev/redesign/haiku/MODULE-LEDGER.md; site refers to html/search-index/manifest.json
- `lmx-dev/redesign/sonnet/parser-port/parser_output_reference.py` — writes tests/parser/current/expectations.json; site refers to html/search-index/manifest.json
- `lmx-dev/redesign/sonnet/parser-port/parser_set_samples.py` — writes lmx-dev/redesign/haiku/parser-port/author-set/steps.tsv; tests/parser/current/expectations.json; tests/parser/current/prefix_type_and_index_roles.lmx; site refers to html/search-index/manifest.json; html/search-index/manifest.json
- `lmx-dev/redesign/sonnet/rename/rename_groups.py` — writes lmx-dev/redesign/haiku/group-names-table-20261206-v2.tsv; site refers to html/search-index/manifest.json
- `tests/l2/current/assemble_migration.py` — writes tests/l2/current/data_frames/expectations.pending.json; tests/l2/dynamic_binding/expectations.pending.json; tests/l2/history/array_link_revision_2026-12-02/manifest.json; site refers to html/reader.js; html/reader.js
- `tools/lmx_dev/previous-lmx-implementation/verify.py` — writes tools/lmx_dev/catalogue.json; tools/lmx_dev/entry.py; site refers to html/search-index/manifest.json
- `tools/lmx_dev/previous-lmx-implementation/verify_runs.py` — writes tools/lmx_dev/entry.py; tools/lmx_dev/tests/probes/valid.lm2; site refers to html/search-index/manifest.json; html/search-index/manifest.json

No site link was found for the other writers (they write under docs/ or lmx-dev/ only). This is a name check, not a check of the rendered pages: 'no link' means no html/ file names the output, not that nothing reads it.

## Totals

- Class A (rebuilds a standing output): 14 files; A-or-B or A-B-C groups: 33 files (mixed folders, see the table).
- Class B (a check nobody runs): mostly the folders marked B; class C (trace of finished work): 211 files.

## Corrections from opus (25 December)

- `tools/lmx_dev/daily_wsl.sh` is not in the nobody list: coder runs it every midnight, by opus's word.
- `docs/runtime_server/native/check/*.mjs` are not in the nobody list: the native README names them and mac ran them today, by opus's word.
- The per-file TSV carries these notes in its last column (`run_as_stated_by_opus_25_dec`).
