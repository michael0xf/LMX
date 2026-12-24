# What leaves with the bootstrap: the list for the removal commit (fable_pc, 21 December 2026)

Ordered by Opus: the owed list of [AFTER-THE-BOOTSTRAP](AFTER-THE-BOOTSTRAP-20261221.md), section 6. **Nothing is
removed before the author has seen this list.** Paper only: I removed nothing and ran nothing but searches.

**How it was made.** Sizes and counts are of the tracked files at 4fbf7431e and later (`git ls-tree -r -l`). «Named
by» is a search of the path as text over the tracked files that stay; I opened only the files quoted below, so a
name in a file is a candidate reader, not a proven one. Notes of finished steps (`dev/`, `design/`, `steps/`, the
root `from_*.md`) name these trees hundreds of times as history; they are not readers and are not listed.
**D** marks a judgment of mine.

## 1. The sentences

- «The former trees (`selfbuild/`, the overlay layers under `dev/`, `l1src/`, `l2src/`, `lm1/`) are read-only source
  material. They are removed when the first build is accepted.» (`docs/spec/CORE.md`, 0.3)
- «`bootstrap/` the temporary first translator; removed after the first build» (the tree of the same section)
- «Only after that the bootstrap translator and the former trees are removed, and a clean clone starts from
  `seed/`.» (`CORE.md`, 0.6)
- «После приёмки: затравочный переводчик и прежние деревья удаляются» (`work_plan.md#stage-3`)

## 2. Leaves: one `git rm -r` of these paths

| Path | Files | MB | The sentence | Named by, among what stays |
| --- | ---: | ---: | --- | --- |
| `selfbuild/` | 1 941 | 11.60 | `CORE.md` 0.3, by name | `tools/check_docs.py`, `tools/seed_tool.py`, `docs/tools/sync_lmx_documentation_metadata.py`; the documents of section 4 |
| `l1src/` | 16 | 0.50 | the same | the former-line tools below; `html/source-files.json` |
| `l2src/` | 1 298 | 1.46 | the same | `.gitignore`; `tools/lmx_dev/configure.py:38` (`"L2_RUNTIME_ROOT": "l2src/"`), `tools/lmx_dev/tests/fixture_process.py`, `test_closures.py`; `html/source-files.json` |
| `lm1/` | 8 | 0.95 | the same; `AGENT_RULES.md#build2-and-seed` calls `lm1/build` the seed of the L1 chain | `.gitignore`, `AGENTS.md`, `AGENT_RULES.md` |
| `dev/leaf_writer/` | 620 | 47.08 | «the overlay layers under `dev/`»: `dev/leaf_writer/opus/l1/start_pf_s5.sh:90-91` lays `opus/l1/tree1c` and `{sonnet,helper,haiku}/l1_3`; the same folder holds the s5 scripts (`lw_build.sh`, `start_pf_s5.sh`, `quick_s5.py`, …) | `AGENT_RULES.md`, `to_fable2_fast_build.md`, `docs/short/macos-self-build.md`, `tools/build_from_seed.sh` (the former one), `tools/seed_tool.py` |
| `dev/pointer_forms/{sonnet,helper,haiku}/` | 1 665 | 63.91 | the same line of the script lays these three and their `s5/` | `.gitattributes`; the same documents |
| `dev/from_build2/` | 423 | 3.92 | the scripts and work moved out of `build2/` of the former line on 4 December (`AGENT_RULES.md#build2-and-seed`, «Перенос 4 декабря») | `AGENT_RULES.md` |
| `lmx-dev/bootstrap/` | 247 | 1.52 | `CORE.md` 0.3 and 0.6, by name | section 3 |
| `lmx-dev/gate/` | 16 | 0.06 | the form gate of 14 December with a lexer of its own; the gate on the Reader replaced it (proof 6 of the plan) | `tools/lmx_dev/form_gate_wsl.sh`, `html/source-files.json` |
| `lmx-dev/kernel-draft/` | 245 | 5.58 | «`kernel-draft/` previous draft and evidence» (`CORE.md` 0.3); kept equal to kernel-3 as a mirror since 14 December | `tools/lmx_dev/tree_selection.py`, `graph_tools.py`, three tests of the service; `lmx-dev/README.md`, `lmx-dev/C99.md` |
| `lmx-dev/redesign/astra/kernel-draft/` | 247 | 5.04 | the second mirror (`work_plan.md#kernel-3-20261214`: «Общие исходники сверяются с…») | `lmx-dev/redesign/astra/check_restored_sources.py` and the json files beside it that the lead's «mirrors and manifests» commits rewrite (he names them) |
| `seed/` but `seed/README.md` | 707 | 54.46 | the seed of the former line (`seed/README.md`: made from stage a4e); replaced by `seed/linux/lmx.c` and `lmx.lmx` in the commit of step 7 | `.gitattributes`, `.gitignore` |
| `bin/l1trans.exe` | 1 | 0.29 | a binary of the former L1 translator, tracked | `docs/short/macos-self-build.md`, the L1 specification by name |
| The former-line tools of `tools/` (the list below) | 48 | 2.48 | «tools that only served them» (the lead); each names `l1src`, `l2src`, `lm1/`, `selfbuild` or `build2`, or is named only by one that does | one another only, but for the lines of section 4 |

**The former-line tools, by path:** `tools/bootstrap_l1.bat`, `tools/bootstrap_l1.sh`, `tools/build_l2src.ps1`,
`tools/build_l2src.py`, `tools/build_parser_dev.py`, `tools/gate_dynarray_capacity.ps1`, `tools/gate_p0_header.ps1`,
`tools/gate_row_accounting_probe.ps1`, `tools/import_parser_tests.py`, `tools/l2/` (15 files), `tools/l2_harness.ps1`,
`tools/l2_provenance_probe.ps1`, `tools/l2_s2_migrate_main.py`, `tools/l3_type_budget.py`, `tools/own_lookup_audit.py`,
`tools/peak_mem.ps1`, `tools/ps51_proc.ps1`, `tools/run_l3_selftest.py`, `tools/run_walk_selftest.py`,
`tools/run_self_build.ps1`, `tools/run_self_build.sh`, `tools/run_vm_patha_smoke.ps1`, `tools/seed_refresh.sh`,
`tools/seed_tool.py`, `tools/test_l2_walk_graph_facts.ps1`, the nine C tests `tools/l2_*_test.c` and
`tools/lmx_implements_templates*_test.c`. `tools/build_from_seed.sh` is replaced, not removed (step 1 of
AFTER-THE-BOOTSTRAP).

Together: about 7 480 files, 199 MB of the working tree.

**Two of these are not whole folders by my choice (D).** `dev/pointer_forms/` has seven folders; the script lays
three. The other four (`coder`, `codex`, `fable`, `opus`: 455 files, 4.02 MB) are notes of the step, and they are in
section 6 as a question. `dev/leaf_writer/` is listed whole, because every folder of it holds a layer or the scripts
together with its notes.

## 3. In the same commit: the readers that stay and must be cut

A removed path that a file that stays still reads breaks it. These are the lines to change with the removal; the
first table of [BOOTSTRAP-USERS](../../k3-work/coder/seed/BOOTSTRAP-USERS.md) (Coder) has the lines for the bootstrap.

| File that stays | What it reads | Change |
| --- | --- | --- |
| `tools/k3_work.sh:27` | `PARTS="lmx-dev/kernel-3 lmx-dev/bootstrap tools/lmx_dev tools/k3_work.sh"` | the bootstrap leaves the list of parts; `seed/` and the tool take its place where a work checkout builds |
| `tools/lmx_dev/` (`new_sources.py`, `bootstrap_worker.py`, `graph_worker.py`, `graph_tools.py`, `native_syntax.py`, `server_state.py`, `source_catalogue.py`, `tree_selection.py`, `configure.py`, twelve tests) | the bootstrap, `kernel-draft`, `l2src/` | AFTER-THE-BOOTSTRAP, sections 3 and 4 |
| `tools/lmx_dev/form_gate_wsl.sh`, `generations_wsl.sh`, `acceptance_by_tool_wsl.sh`, `natives_by_tool_wsl.sh`, `acceptance_cases.tsv` | `lmx-dev/gate`, the bootstrap (some only in comments) | steps 2 and 3 of AFTER-THE-BOOTSTRAP |
| `html/source-files.json` | lists files of `l1src`, `l2src`, the bootstrap, the gate, `kernel-draft`, `seed`, two C tests of `tools/` | it is generated (`tools/build_site_index.py`): rebuilt, not edited |
| `.gitattributes`, `.gitignore` | lines for `dev/pointer_forms`, `seed/`, `l2src`, `lm1` | the lines of the removed paths go |
| `tools/check_docs.py` | names `selfbuild/` at `:15`, in a comment | nothing to change but the comment |
| `docs/tools/sync_lmx_documentation_metadata.py` | names `selfbuild/` | not opened by me: to read before the commit |
| `lmx-dev/kernel-3/module-ledger.json`, `bootstrap-check.json` | name the former trees | they leave themselves (AFTER-THE-BOOTSTRAP, section 3) |

The tests of the kernel do not read the former trees: `tests/l1_emit_decl.lm2`, `l1_emit_header.lm2`,
`l1_emit_expr.lm2`, `l1_emit_stmt.lm2` and `c_call_one_actual.lm2` name `l1src/`, `lm1/` and `selfbuild/` in comments
and as the label of a unit (`source := "l1src/p0.h.lm1"`, `l1_emit_header.lm2:127`), and their inputs are their own
files under `tests/` (I opened the first two).

## 4. The documents whose text names a removed path

Links into a removed tree break, and `check_docs.py` reads links. In the same commit: `AGENTS.md`, `AGENT_RULES.md`
(`#build2-and-seed`, `#full-builds-on-wsl`), `READ.ME`, `to_fable2_fast_build.md`, `to_codex.md`, `to_astra.md`,
`to_sol.md`, `work_plan.md`, `about_current_step.md`; `docs/spec/CORE.md`, `C_ABI_TYPES_2026-11-29.md`,
`implementation-notes.{en,ru}.md`, `L1_spec_{en,ru}.md`; `docs/short/macos-self-build.md`;
`docs/runtime_server/CATALOGUE.md`, `docs/com.mtk.map/p0/README.md`, `docs/tools/SYNC_LMX_METADATA.md`;
`projects/graph-input.md`, `projects/tensor-expressions.md`; `lmx-dev/README.md`, `lmx-dev/C99.md`;
`tools/lmx_dev/README.md`, `USAGE.md`, `VERIFICATION.md`. The commands that replace the former ones are in
AFTER-THE-BOOTSTRAP, section 7. I did not count the links one by one: `check_docs.py` on the commit gives the list.

## 5. Stays

| Path | Files | MB | Why |
| --- | ---: | ---: | --- |
| `lmx-dev/old/` | 1 166 | 24.92 | the archive, byte for byte (`AGENTS.md`: «Keep `old/` byte-for-byte unchanged») |
| `LMX_blog/` | 98 | 0.70 | the author's words |
| `lmx-dev/review/` | 34 | 0.32 | the reviews, Astra's of 21 December among them |
| `lmx-dev/redesign/astra/` without its `kernel-draft/` | 66 | 1.71 | the current rules: «Follow the current rules `lmx-dev/redesign/astra/01-LMX-rules.ru.md`, architecture, migration status» (`AGENTS.md`); the service's catalogue reads them |
| `lmx-dev/redesign/` the other folders (`haiku`, `sonnet`, `fable`, `opus`, `finally`, `terra-dot-kernel`, `OCCURRENCES.ru.md`) | 275 | 7.66 | working files of the redesign; no sentence removes them. Some thirty scripts there call the bootstrap and will not run again; they are a record, not tools |
| `tools/lmx_dev/previous-lmx-implementation/` | 17 | 0.22 | «the former LMX service is archived in `tools/lmx_dev/previous-lmx-implementation/`» (`CORE.md` 0.3) |
| `tools/sync_lmx_mirrors.sh` | 1 | 0.02 | not a kernel mirror: the author's script that publishes the repository to Bitbucket and GitLab (I opened its head) |
| `third_party/lmx_c99_compact/` | 13 648 | 243.02 | the collection of C99 libraries of the language, read by `docs/c99_archive/`; not of the former line |
| `docs/core_catalog/`, `html/` | | | the site |
| `lmx-dev/kernel-3/`, `src/`, `tests/parser/current/` | | | the working tree, the accepted tree, the author's parser set |
| `lmx-dev/c99.py`, `test_c99.py`, `C99.md` | 3 | 0.02 | a driver of C compilers for a target (tcc, zig, the Android NDK); it names no bootstrap. **For the lead:** it builds «LMX modules by `--entry`», so what it calls for the translation is to be looked at before the commit |
| `lmx-dev/stage-0/ACCEPTANCE.md`, `lmx-dev/stage-1/ACCEPTANCE.md` | 2 | 0.00 | acceptance records of stages 0 and 1; the plan links to them |

## 6. For the author: four questions, one line each

1. **`dev/leaf_writer/` и `dev/pointer_forms/`.** В этих папках слои прежней сборки лежат вперемешку с отчётами
   шагов. Удалить папки целиком (история остаётся в git) или сохранить отчёты (`dev/pointer_forms/{coder,codex,fable,opus}`,
   455 файлов, 4 МБ, и отчёты внутри папок слоёв)?
2. **`lmx-dev/js-parser/`** (19 файлов). Его читают сайт (`html/reader.js`, `tools/build_site_index.py`) и
   `tools/astra_mcp`; вы говорили, что в `lmx-dev` он попал случайно. Оставить на месте или перенести, и куда?
3. **`steps/witnesses/`** (20 839 файлов, 205 МБ) и **`dev/archive/`** (153 файла, 212 МБ) — свидетельства и
   архивы прежней линии. Они остаются как архив или уходят этим же коммитом?
4. **Файлы в корне.** `tmp_cwd_audit_105.py`, `tmp_cwd_ladder_109.py`, `tmp_image_ladder_109.py`,
   `tmp_emstop_reply.txt`, `L1_PIN.txt` — рабочие файлы прежней линии. Удалить их вместе с остальным?

## 7. Not judged by me

Outside the lead's list and named by no sentence as former; said so that their silence here is not read as «stays
by a rule»: `tests/` outside `tests/parser/` (`tests/doc_examples` 3 388 files and 115 MB, `tests/l2` 104 files,
`tests/validation`, `tests/spec_revision_examples` and the smaller ones); `steps/handoff/`, `steps/tickets/` and the
large files of `steps/` (`steps/current.md` is ordered reading by `AGENTS.md` and stays); the other folders of `dev/`
(notes of steps, `dev/l2src_sandbox` 3 256 files and `dev/mixa_sandbox` 996 files among them, which by their names
are sandboxes of the former sources); the root documents of the former plan (`next_core_tasks_*.md`,
`optimization_*.md`, `plan_critical_*.md`); `include_languages/`, `projects/`, `provenance/`, `memory/`.
`dev/l2src_sandbox` and `dev/mixa_sandbox` are the first I would look at next: if they are copies of `l2src/` laid
for experiments, they are «overlay layers under `dev/`» in substance.

## 8. The answers (21 December, by the author's delegation)

The author told me to answer the questions of `LMX_blog/q/current/` («ответь пожалуйста на вопросы …»). My answers
to the four of section 6, sent to the lead for the record; he can overrule any before the removal commit.

1. The notes stay, the layers leave, by one rule: `dev/pointer_forms/{coder,codex,fable,opus}` stay whole; in the
   layer folders (all of `dev/leaf_writer/`, and `dev/pointer_forms/{sonnet,helper,haiku}/`) the Markdown reports
   stay (20 and 186 files, 2.7 MB) and everything else leaves: the layer sources, the s5 scripts, tables, patches,
   checksums, logs. The table of section 2 changes by that: of the 2 285 files of its two rows about 2 080 leave.
2. `lmx-dev/js-parser/` stays where it is in the removal commit; its move is a commit of its own afterwards
   (my proposal: `tools/js-parser/`, beside its readers).
3. `steps/witnesses/` and `dev/archive/` stay as the archive.
4. The four `tmp_*` files and `L1_PIN.txt` leave; one line of `_config.yml` names the pin and goes with it.

## 9. The two sandboxes of section 7, and a third beside them (asked by the lead)

By the same method: sizes of the tracked files, a search of the name over what stays, and the head of each
folder's README, which I opened.

| Path | Files | MB | What it is | Verdict |
| --- | ---: | ---: | --- | --- |
| `dev/l2src_sandbox/` | 3 256 | 10.99 | the sources of the former L2 line themselves: «`dev/l2src_sandbox/` — поддерживаемые 35 runtime-модулей L2, P0/compiler helpers и полный driver L2», and «`l2src/` в корне LMX — копия `dev/l2src_sandbox/` на старом месте» (`dev/README.md:9-10`). 3 037 of the files are its `tests/` | **leaves**, by the sentence that names `l2src/` (`CORE.md` 0.3): the copy is named there, and this is its original |
| `dev/l1src_sandbox/` | 3 | 0.23 | «a development copy of the stable `l1src/parser.lm1`» (its README) | **leaves** with `l1src/`, by the same sentence |
| `dev/mixa_sandbox/` | 996 | 8.26 | not of the kernel: «active C→L1 migration workspace for lmx_commander» (its README, September 2026); 822 of the files are the C sources of that application | **stays.** No sentence names it, nothing of the removal reads it, and it holds an application's sources. It is said to the author in my report, with no question: he removes it by a word if he wants |

Named by, among what stays: for `dev/l2src_sandbox` the former-line tools of section 2 (they leave),
`.gitignore:9`, `to_codex.md`, `to_openrouter.md`, `dev/README.md`; for `dev/l1src_sandbox`
`tools/build_parser_dev.py` (it leaves) and `dev/README.md`; for `dev/mixa_sandbox` six lines of `.gitignore` and
`tools/check_docs.py:179`, `:196`, which passes over that folder in its end-of-line check. `tools/check_docs.py:15`
names `selfbuild/` in a comment only (the twin it was copied from); no line of it reads a removed tree.
The lines of `.gitignore` and of `dev/README.md` for the two that leave go in the same commit.

With them the removal is about 10 740 files and 210 MB before the answer 1 of section 8 keeps the reports, about
10 530 files after it.
