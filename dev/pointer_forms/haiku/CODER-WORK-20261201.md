# Coder-work search: findings (haiku, 1 Dec 2026)

Requests: FABLE-HELPER-CODER-WORK-20261201-02 (Fable; copy to Opus and helper), its addition (the author's hypothesis and first facts), and the cleanup facts helper sent for question A. Scope: the coder's declaration-form, type-prefix and lowering work.

Checked state: main at 030e244be (my fn/sub commit, pushed earlier today) and the commits of others before it.
Read-only: no checkout, reset or merge. The only file changed in the repository is this report. Scripts and scratch output are in `C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\036f2e31-6780-4712-923b-0ed525b978e4\scratchpad\coder\`.

## 0. Answers in brief

- **Facts 1–5 of the addition.** 1, 3 and 4 verified. 2 is wrong on one point: the 26 Nov sentence that moved the prefix migration out of the first task was removed by `9da0de1b3` (Astra, 27 Nov 13:24:02 -0300), not by `84e8b80bf` (29 Nov 11:55:33 -0300), which only replaced the heading. 5: the ten folders are confirmed, but the count of 26 is not. From_coder.md names 47 folder-like entries under the coder folder: 15 exist and 32 are absent (§1).
- **A (cleanup).** Helper's facts check out. The cleanup script is not on disk. The ten bare folders are absent and not in the keep list. They were not reduced to a closure folder (closure-* folders hold only sha256 manifests), and no copy was found, so they were removed. The on-disk reports do not itemise them. Two anomalies in the keep list are listed in §2.
- **B (what the missing folders held).** §3 gives, for each folder, what from_coder.md says it held, what survives (hand-over package, git, kept stage or closure folders), and what was found nowhere.
- **C (refused forms).** No coder commit, stage copy or patch implements a typed reference with a value, `@size_t:`, a reference-to-array head or a prefix result. The coder did add untyped `@@:` locals and formals (6 sites in kernel sources and 1 in a test, all in main), postfix `T@@:` (3 sites in main), `sizeof(@)` (1 site in main), and merged example programs containing `@[` heads (20 lines). `sizeof(@: void)` appears only in 32 stage-only unit files that no commit adds (§4).
- **D (statements).** No statement says that all declaration forms are supported or that no old form is left. The closest is next_core_tasks_v3.md:1524–1525, "все шесть форм", which is scoped to six forms (§5).
- **Three counts** over the statement table (§6): **IN MAIN 28, NOT IN MAIN 6, PARTLY 3** (37 claim rows; one open item, not counted).

## 1. Facts of the addition

| # | Claim | Result | Evidence |
|---|---|---|---|
| 1 | Plan §29.9 (1499–1539): P0 accepted in `93c219aba`; Graph accepts the six forms and `@(N)int`; the old L2 path, sizeof included, is a separate task; the source migration is not marked done | Verified | next_core_tasks_v3.md:1499 (heading); :1524 "P0 принят в `93c219aba`: все шесть форм, контроль `[][]@@@` и 477 проверок парсера прошли."; :1525 "Graph принимает все шесть форм."; :1527 "Поддержка этих форм в старом L2-пути, включая самостоятельный TYPE в `sizeof`, остаётся отдельной задачей."; :1535 the migration item carries no done mark. Later, :1547 "- C — удаление старых форм из парсера;" was added by 4b8c92736 (opus, 1 Dec). |
| 2 | The first task of 26 Nov (`b734d0bda`) was replaced by the structural-call task in `84e8b80bf` (29 Nov 11:55) | Verified in part; the removal is `9da0de1b3` | `b734d0bda` lines 9, 12–13 and 31 carry the task: "Основная работа здесь — механическая миграция написания и проверка разбора"; "Провести через разбор и печать префиксы Array и указателей во всех TYPE-позициях, в том числе без имени"; "Механически перенести затронутые рабочие исходники, примеры и тесты". Pickaxe on the sentence: added by `b734d0bda` (codex, 26 Nov 18:29:24 -0300), removed by `9da0de1b3` (Astra, 27 Nov 13:24:02 -0300, "[astra] Integrate the tensor specification and put grammar and kernel first"). `84e8b80bf` (29 Nov 11:55:33 -0300, "[codex] Put documented call semantics first in plan v3") changes only the heading (diff line 16, "+## Первый приоритет v3 — структурный вызов, DATA из parent и сигнатуры"). |
| 3 | Prefix commits `9989b84b7`, `93c219aba`, `c4908699e`, `a37c99a03`, `62641233e` are in main; `build2/sol-address-array-type-20261127` is on disk | Verified | All five are ancestors of main. The folder exists (directory mtime 29 Nov 08:34). Commit identity is the shared repo name; two subjects carry a [codex] tag. |
| 4 | from_coder.md lists type heads as OPEN (items 10 and 13); no statement says the migration is done | Verified | from_coder.md:697 "## Открыто для следующего сеанса (проект согласуется с Sol до кода)"; :699 item 10 (classification of `(Model)@@: x` and square forms); :708 item 13: "`(Model)@@: p` и `(Model)[]: p` — случаи миграции: тест проверяет дерево, не допуск TYPE." A search of from_coder.md for completion wording finds none. |
| 5 | Of the 26 subfolders named under `build2/coder-grammar-20261127`, 10 are missing (listed); the closure-* folders dated 29 Nov 08:26 exist | The ten: verified. The count 26: not reproduced | Folder-like names from_coder.md mentions: 47, of which 15 exist and 32 are absent. Not counted: 11 DESIGN-* names (files), 2 run labels (`depth-line-depthline03`, `hosted-assign-assign02`) and one file name (`closure-description`). The ten are inside the 32. Closure entries: 15; 13 are dated 29 Nov 08:26 (the bare `closure` and twelve `closure-*`), `closure-p0a2f02` 00:43, `closure-p0a402` 12:18. |

## 2. Question A — the 29 Nov build2 cleanup

Helper's facts, verified (helper's message to fable_pc, copy haiku):

1. Reports in `build2/helper-ports-20261129/p09/`. `bulk_cleanup_report.txt` (2 lines, 08:34) and `bulk_runs_report.txt` (2 lines, 08:39) hold only FREE-BEFORE/FREE-AFTER byte counts (320387280896 → 385223012352; 389133185024 → 407866560512). `leftover_dirs_report.txt` (3 lines, 08:55) itemises DELETED lines, but only three, all under `codex_fix250generationchain01` (ctrl-01, sol-k4-build-16, sol-k4-inline-build-01). No coder folder is itemised.
2. `build2-keep.txt` (98 lines, 08:56) names, under coder-grammar-20261127: `closure` (bare), 13 `closure-*` (not closure-p0a402), 14 `stage-*` names (48 entries in all), `coder-tools-20261129`, `lmx-dev`, `p0mix-a2`, `p0mix-a4` and `helper-g1` to `helper-g16`. Every kept name under coder-grammar exists on disk.
3. The ten bare names are not in the keep list and are absent on disk. Their `stage-*` and `closure-*` siblings are kept and present (stage-assign-01, stage-depth-02, stage-depthline-01, stage-g1a-03, stage-g1b-01, stage-g1c-01, stage-p1-08; closure-assign01 … closure-p108).
4. helper's own unknown, whether the bare folders held unpublished sources at deletion: still UNKNOWN (§3).

Not found, or not established:

- `bulk_cleanup_build2.ps1` and `bulk_cleanup_runs.ps1` are not on disk: not in p09, not in helper-ports-20261129 (depth ≤ 3), helper-28nov2-audit-20261128, the build2 top level, or the user temp folder (depth ≤ 5). UNKNOWN location.
- The keep list the run used is not established. `build2-keep.txt` was last written at 08:56, after both bulk reports (08:34 and 08:39). The other keep files are older (current-config-keep.txt 08:25, current-runs-keep.txt 08:29).
- Kept but absent: `fable-review-20261129` is named in build2-keep.txt and is not on disk. Resolved by fable_pc (FABLE-HELPER-CODER-WORK-20261201-02): its materials were moved into dev on 29 Nov by Opus's commit 0b437d35b ("Move the v3 design and probe materials from build2 into dev by topic and agent", 12:48, after the keep list was written at 08:56). They are tracked at dev/names_p1_2/fable (REVIEW-P1-2.md, NORM-INVENTORY.md, norm_findings_verified.json) and dev/structural_call/fable. I checked the commit and the tracked paths with git.
- Not kept, present, and older than the bulk reports: `stage-p0a4-02-wide` (mtime 06:20). So the run did not delete every non-kept folder. Not kept and written later: `closure-p0a402` (12:18) and `stage-p0a4-02-pure` (12:27).

Verdicts for the ten bare folders:

- Deleted: yes (absent, not kept, and helper's run; the on-disk reports do not itemise them).
- Reduced to their closure folder: no. closure-* folders hold only `artifacts.sha256` and `stage.sha256` (plus `closure.json` in closure-p0a2f02 and closure-p0a402). None of the ten's files is in them.
- Moved: no copy was found (§3 lists the searches).

## 3. Question B — what the missing folders held

For each folder: what from_coder.md says it held (line numbers in from_coder.md), what survives, and what was searched for and not found. "Hand-over" is `steps/handoff/coder-20261129` (tracked in git through bded81f95). "Kept" means present in the keep list and on disk.

| Folder | What from_coder.md says it held | Survives in | Searched, not found |
|---|---|---|---|
| assign-01 | `config-before-*.json` (629); `hosted-minimal/README.md`, the minimal hosted L2 pair (740) | DESIGN-ASSIGN-1.md, commit-assign-token.txt, commit-assign-wide.txt, commit-assign02-wide.txt, probes_assign.py, wide_assign02_*.txt (hand-over); stage-assign-01 and closure-assign01/02 (kept) | config-before JSON; hosted-minimal/README.md |
| depth-02 | `config-before-*.json` (629) | DESIGN-DEPTH-1.md, commit-depth-removal.txt, commit-depth-wide.txt (hand-over); stage-depth-02 and closure-depth02 (kept) | config-before JSON |
| depth-line-03 | `config-before-*.json` (629); run label `depth-line-depthline03` (551) | DESIGN-DEPTH-LINE-1.md, commit-depth-line.txt (hand-over); witness `steps/witnesses/p0-depth-line-20261128/notes.md` (git); PRE-SPEC-DEPTH-LINE.md (coder root); stage-depthline-01 and closure-depthline03 (kept) | config-before JSON |
| g1a-03 | `config-before-*.json` (679); accept folders (695) | commit-g1a-cursor-return.txt, closure-g1a03-description.txt (hand-over); g1a-03-check.out (coder root); stage-g1a-03 and closure-g1a03 (kept) | config-before JSON; accept folders |
| g1b-01 | `config-before-*.json` (679); accept folders (695) | commit-g1b-returned-group.txt, closure-g1b01-description.txt (hand-over); g1b-check.out (coder root); stage-g1b-01 and closure-g1b01 (kept) | config-before JSON; accept folders |
| g1c-01 | `config-before-*.json` (679); accept-wide/ (693) | commit-g1c-one-count.txt, commit-g1c-wide.txt, closure-g1c01-description.txt, closure_g1c_description.txt (hand-over); g1c-check.out (coder root); stage-g1c-01 and closure-g1c01 (kept) | config-before JSON; accept-wide/ |
| hosted-assign-01 | `accept/graph/graph-rows` (484, 518, 610); `config-before-*.json` (629) | commit-hosted-assign.txt, a3_hosted_probe.py (hand-over); witness `steps/witnesses/p0-hosted-assign-20261128/notes.md` (git). No stage or closure folder is named for it | accept/graph/graph-rows; config-before JSON |
| p0mix-a1 | `a1-02/accept/` and `full/` (268, 388, 393–397); `config-before-p0a102.json` (388); `a1-02/seq05.out`; `a1-01/chain.out` (435); `draft/` with a1_make_step.py (494) | a1_make_step.py, a1_make_header.py, commit-p0a1.txt, commit-p0a1-wide.txt (hand-over); seq05.sh and a1_checks.sh (hand-over and user temp `lmx_coder_assemble`); stage-p0a1-02 and closure-p0a102 (kept) | accept/ folders; config-before-p0a102.json; seq05.out; chain.out (the kept p0mix-a2 and p0mix-a4 folders hold their own chain.out and config-before files, not these) |
| p0mix-a3 | `pairs-expected.out` and `predict.tsv` (311); `a3_pairs_expected.py` (311) | a3_pairs_expected.py, a3_quick.py (hand-over) | pairs-expected.out; predict.tsv; a3-01/ |
| p1-01 | `p0mix_py_pairs.py` and `p0mix/py-pairs-base.out` (280); `p1_graph_first_run.py` (482); `p1_hosted_sweep.py` (about 599); `p1_check.py` (603) | p1_fix_arena.py, p1_split_decoder.py, p1_unify_literal.py (hand-over; the folder they came from is not named, so it is not established that they are p1-01's) | p0mix_py_pairs.py; py-pairs-base.out; p1_graph_first_run.py; p1_hosted_sweep.py; p1_check.py |
| p1-03 | `p1-03/chain.out` (601–602); stage-p1-03 named as the candidate (528) | none | chain.out; stage-p1-03 |
| p1-08 | `accept/full/`, `accept/graph/`, `accept/graph2` (395–518); `p1-08/RECEIPT.md` (508); `config-before-p108.json`; `seq05.out`; `graph-set-first-run` (472); `closure-description.txt` (498) | closure-p108 manifests and stage-p1-08 (kept); witness `steps/witnesses/graph-char-array-20261128/notes.md` (git) | RECEIPT.md; accept/ folders; config-before-p108.json; seq05.out; graph-set-first-run; closure-description.txt |
| gen-05 | `gen-05/probes-assign/` (706) | stage-gen-05 and closure-gen05 (kept) | probes-assign/ |
| hosted-minimal (under assign-01) | README.md (740) | none | README.md at that path. A README.md with the same basename exists elsewhere in git, so a basename search proves nothing here |
| stage-assign-02 | "брошена (повреждена …)" (560) | none | the stage (abandoned by the coder) |
| stage-assign-02b-wide | the copy for the wide checks (562) | none | the copy |
| stage-p0a1-01 | chain A1 stage (435) | none | the stage |
| stage-p0a1-02-pure, stage-p0a1-02-wide | (392) | none | both |
| stage-p0a2-01 | candidate coder-p0a201 (361) | none | the stage |
| stage-p0a2-05-pure, stage-p0a2-05-wide | (266) | none | both |
| stage-p0a2-fu-02-pure, stage-p0a2-fu-02-wide | (50–51) | none | both |
| stage-p0a2-fu-scratch | scratch stage (146) | none | the stage |
| stage-p0a3-01 | chain target (315) | none | the stage |
| stage-p0a4-01 | target of `d7_stage.py` (187) | none | the stage |
| stage-p1-01, stage-p1-02, stage-p1-03 | candidates (599–602) | none | the three stages |
| stage-g12-1j, stage-p1-08-wide | named in seq05 commands (484, 518) | none | both |

**Found nowhere.** Files named by from_coder.md that were searched for by name in the hand-over, git, the coder root, build2 (depth ≤ 4) and the user temp folder `lmx_coder_assemble`:

- `config-before-*.json` for assign-01, depth-02, depth-line-03, g1a-03, g1b-01, g1c-01, hosted-assign-01, p0mix-a1 and p1-08. (The copies for p0mix-a2 and p0mix-a4 do exist: `p0mix-a2/a2-05/`, `p0mix-a2/fu-02/` and `p0mix-a4/a4-02/`.)
- `hosted-minimal/README.md`; `p1-08/RECEIPT.md`; `p1-08/seq05.out`; `p1-03/chain.out`; `p0mix-a1/a1-02/seq05.out`.
- `pairs-expected.out` and `predict.tsv` (p0mix-a3).
- `p0mix_py_pairs.py`, `p1_graph_first_run.py`, `p1_hosted_sweep.py`, `p1_check.py`, `py-pairs-base.out` (p1-01).
- `probes-assign/` (gen-05); the names-01 folder and `probes-4.out` … `probes-10.out` (named at from_coder.md:577).
- The accept/ folders of p0mix-a1, p1-08 and hosted-assign-01, and the accept-wide/ folder of g1c-01.

## 4. Question C — forms the acceptance table refuses

### 4.1 Method and limits

Table: `dev/pointer_forms/opus/ACCEPTANCE-TABLE.md` (Opus, 1 Dec). Searched:

- (a) the 63 non-merge coder commits, added lines of `.lm2`, `.lm3` and `.lm1` files in any path (string literals and `#` comments removed first);
- (b) the stage copies under `build2/coder-grammar-20261127` (src, tests, tools; `.lm2` and `.lm3`), added lines versus main's selfbuild tree (extracted with `git archive`);
- (c) the 11 patch files in the p0mix folders and in the hand-over.

Limit for (b): the stage copies are older than main. A line counts as added when its text is absent from main's current file, so later changes by others can show up. Hits that matter were checked against the commits.

### 4.2 Results

| Form (acceptance row) | Coder commits (a) | Stage copies (b) | Patches (c) | Verdict |
|---|---|---|---|---|
| typed reference with a value: `@int: p @i`, `@@int: q 0`, `@int: p1 @value` (run 3) | 0 | 0 | 0 | none |
| `@size_t:` (L05, run 3) | 0 | 0 | 0 | none |
| `@@:` untyped (L06 `@@: storage`, run 3; M04 `@@: storage 0` accepted by the module translator) | 6 sites in main's L2 sources (5 traced to coder diffs, 1 not traced), 1 in a test | no new hits beyond the same sites | 0 | implemented as module-route locals and formals; in main (§4.3) |
| reference-to-array head `@[`… (C04, C12, C14, D07; build 2) | 0 in sources; 20 lines in example programs merged in 717cb32fd (`tests/doc_examples/src/*.lm3`) | 0 | 0 | examples only |
| `@T` as a result (prefix form) | 0 | 0 | 0 | none |
| `sizeof` with a pointer type | `sizeof(@)` (no type): 1 line by the coder, c1422be73 | `sizeof(@: void)`: 49 hits in 32 stage-only unit files (depth-02, g1a-03, g1b-01, g1c-01, gen-05); no commit adds them | 0 | `sizeof(@)` in main; `sizeof(@: void)` is stage-only |

Other spellings the coder used, which the table does not test (listed for completeness): postfix `T@:`-family forms (326 added lines in `selfbuild/src/l2src` across commits, of which the withdrawn spellings are the bulk); postfix `sizeof(char@)` (in tools/build.lm2 and the patches); postfix results such as `c.Lmx@`.

### 4.3 Sites in main

Untyped `@@:` added by coder commits, in main (selfbuild/src/l2src/lmx_graph_run.lm2 unless stated):

| Line | Function | Form | Added by |
|---|---|---|---|
| 5229 | lmx_graph_tail_place | formal `@@: place_out` | b95473d2f |
| 5899 | lmx_graph_invoke_data_value | formal `@@: actuals` | cbad3b912 |
| 7392 | lmx_graph_pair_written | local `@@: entry void 0` | c1422be73 |
| 7566 | lmx_graph_pair_structural | local `@@: entry void 0` (second copy; the diff search attributes only one copy to c1422be73, so the origin of this copy is UNKNOWN) | c1422be73 (probably) |
| 7931 | lmx_graph_eval_structural | local `@@: carry 0` | c1422be73 |
| 10721 | lmx_graph_literal_chars | formal `@@: out` | 006a6ae33 |
| selfbuild/tests/dyn/graph_structure_result.lm2:81 | gsr_swap | formals `@@: refs void`, `@@: out void` | cbad3b912 |

Withdrawn postfix `T@@:` added by coder commits, in main:

- lmx_graph_run.lm2:3590, lmx_graph_bind_inputs: local `char@@: names 0` (c1422be73).
- lmx_arena.lm2:234, lmx_arena_array_drop, and :257, lmx_arena_hot_unlink: local `c.LmxPool@@: slot 0` (4d662c008).

`sizeof(@)`, coder-added: lmx_graph_run.lm2:7970, lmx_graph_eval_structural, `carry := (cast: (@@) c.calloc(2U * count + 1U, sizeof(@)))` (c1422be73). The form was already in main at lmx_graph_run.lm2:258, 2115, 5959, 5960, 7863, 9296 and 9374, and in l2_driver.lm2:658 and 1615.

Reference-array heads in examples, merged by 717cb32fd: `tests/doc_examples/src/*.lm3` (for example `@[]: out []`, `int: kind @[]`, `kind := @[]`, `@: sizes FxSeqAllocate\make(@[]; length(rows))`). Examples, not implementations.

### 4.4 Patches and dry copies

- Patches (11 files): 4 added `sizeof(char@)` lines and 139 added postfix `T@:`-family lines, all in build.lm2 patches. No refused form.
- The dry copy in the hand-over (`steps/handoff/coder-20261129/p0mix-a4/dry/`, tracked in bded81f95) carries postfix and `@@:` spellings in P0 tool sources (for example `sub: lm_graph_context_scan (… @@: out …)`). No refused declaration form.
- Stage copies: no refused form in their L2 and test sources. Their L2 differences from main are postfix spellings and `@@: out` formals in `lmx_graph_application_head`, which differ from main's current text; not followed further.

### 4.5 Not established

- Where, in main, the refusals for the table's forms sit (the typed-reference, `@size_t:`, reference-array and prefix refusals). Not located in this search.
- The origin of the 32 stage-only unit files that contain `sizeof(@: void)`. Their names are `lmx_unit_*`. The string appears in commits by others (b75139ac4, Sonnet; 9296a9b0f, my inventory; 7ea0f0469 and f2d87a320, helper), but no commit adds those unit files.
- Whether the clean-graph route ever compiles the kernel's untyped `@@:` locals. The table refuses `@@: storage` on the clean graph (run 3) and accepts `@@: storage 0` on the module route (M04). The kernel sources are module-route code.

## 5. Question D — statements that all forms are supported, or that no old form is left

Searched: steps/current.md, next_core_tasks_v3.md, from_coder.md, from_fable.md, to_*.md, READ.ME and docs/spec, for completion wording next to prefix, declaration and form words. None says that all declaration forms are supported or that no old form is left. The closest:

1. next_core_tasks_v3.md:1524–1525 (commit `149800b0ab`, 27 Nov 2026 09:50:33 -0300; git identity is the shared repo name; subject "[docs] Record acceptance boundary for Array address types"): "P0 принят в `93c219aba`: все шесть форм … Graph принимает все шесть форм." Scoped to the six forms.
2. next_core_tasks_v3.md:1527 (commit `c4908699e`, 27 Nov): "Поддержка этих форм в старом L2-пути, включая самостоятельный TYPE в `sizeof`, остаётся отдельной задачей." The old path is not done.
3. next_core_tasks_v3.md:1547 (commit `4b8c92736`, opus, 1 Dec): "- C — удаление старых форм из парсера;" A step not yet done.
4. to_sol.md:1125 (commit `a770ab2ef0`, codex, 13 Nov): "35 объявлений в 24 файлах переведены group-migrate; общий допуск принимает переданное Structure для @: p T." Partial. Whether "group-migrate" covers the prefix forms is not stated: UNCLEAR.
5. next_core_tasks_v3.md:4838 (`a770ab2ef0`, codex, 13 Nov): "Приёмка — выполнено срезом 366. Исходные тексты, кроме объявлений, переведённых на шаге 2, не меняются." Partial.
6. next_core_tasks_v3.md:5922 (`ae0d2081ab`, fable, 11 Nov): "… их перевод вместе с шагами 5в и 8 …" Pending.
7. steps/current.md:16635 (`373fcd4cbd`, 19 Oct): "… свидетеля префикс/индекс/хвост в поддерживаемом профиле нет …" No witness for prefix, index or tail in the supported profile. Older.

Not about declaration forms, so not to be taken as such: to_sol.md:133 (`0c79ce0e34`, codex, 24 Nov) "Текущие старые формы с подменой DATA и критерии их удаления описать явно." and to_sol.md:1353 (`5cac93cb36`, 13 Nov) "… старые формы сохранены только с обозначением исторического контекста". Both concern structural calls (`call(data code)`).

## 6. Statement table and the three counts

Status values: IN MAIN (the artifact or fact is in main, verified); NOT IN MAIN (absent from main, or the claimed code is absent); PARTLY (some parts in main, some not); OPEN (not a claim; not counted).

| ID | Source | Statement or artifact | Commit or path | Status | Evidence |
|---|---|---|---|---|---|
| S01 | from_coder.md:420 | П1.1 published: `006a6ae33` (обычное значение []char на графовом маршруте) | 006a6ae33 | IN MAIN | ancestor of main; 9 files; 322 of 322 added source lines still present |
| S02 | from_coder.md:421–423 | П1.1 witness: list 237/48, graph set 665/665, bootstrap quick 0 failures, G1 = G2 | steps/witnesses/graph-char-array-20261128/notes.md | IN MAIN | witness in main (193 lines); numbers not re-run |
| S03 | from_coder.md:503–507 | "код НЕ закоммичен: шесть исходников и манифест" (l2_graph_build, lmx_graph, lmx_graph_run, lmx_types, lmx_array_owned, tools/build, inputs.sha256) | 006a6ae33 | IN MAIN | the same nine files are in 006a6ae33; the statement is superseded |
| S04 | from_coder.md:508 | Расписка `p1-08/RECEIPT.md` | p1-08/RECEIPT.md | NOT IN MAIN | not found (build2 depth ≤ 4, user temp, git, hand-over) |
| S05 | from_coder.md:510–512 | measurements on coder-p108: p1_check 20/20, form and descriptors 19/19, clean graph 29/29, TypeRef 19/19, PARSER-SUITE 603/0, corpus 1794 | records | NOT IN MAIN | records and p1_check.py absent; not reproducible here |
| S06 | from_coder.md:524 | axis lessons: `[E]T` one size; `[](E)T` a group of axes; fixtures array_axis_sizes.lm3 and array_axis_expression.lm3 | selfbuild/tests/graph/array_axis_*.lm3 (+ .expected) | IN MAIN | tracked |
| S07 | from_coder.md:546 | `.(E)op` single-line return form published (`84c96da36`) | 84c96da36 | IN MAIN | ancestor of main |
| S08 | from_coder.md:553–554 | `:=` diagnostic in lm_p0_lower_types_node, code 6, «bare := requires its Expression projection» | bbad344aa | IN MAIN | ancestor; message at p0_parser.lm2:8291 and l2_graph_build.lm2:1316 |
| S09 | from_coder.md:560 | stage-assign-02b (coder-assign02; PARSER-SUITE 603/0 …); stage-assign-02 abandoned | stage-assign-02b (not in git) | PARTLY | the stage is on disk and not in git; numbers not re-run; the `:=` diagnostic is in main (S08) |
| S10 | from_coder.md:562 | wide checks of coder-assign02 recorded (`c11c83761`, 11:41) | c11c83761 | IN MAIN | ancestor of main |
| S11 | from_coder.md:577–584 | probes names-01 and probes-4.out … probes-10.out: no string value on the route; no write through an address (`p := 9` → 4) | names-01/probes-*.out | NOT IN MAIN | not found anywhere searched; the string-value part is superseded by 006a6ae33 |
| S12 | from_coder.md:586–589 | NAMES-3: П1 ordinary []char value; П2 field insert into the same Structure (`sys\reserve`, `sys\resize`) | 006a6ae33 (П1); none (П2) | PARTLY | П1 in main; `sys\reserve` and `sys\resize` occur 0 times in main's selfbuild |
| S13 | from_coder.md:590–596 | "Код лежит в рабочем дереве НЕЗАКОММИЧЕННЫМ (пять файлов + манифест)", with `lmx_graph_array_chars` in lmx_graph_run.lm2 | 006a6ae33 (files); none (function) | PARTLY | the files are in 006a6ae33; `lmx_graph_array_chars` occurs 0 times in main and no commit adds it (bded81f95 holds only its text) |
| S14 | from_coder.md:599–602 | candidates stage-p1-01 / coder-p101, stage-p1-02 / coder-p102, stage-p1-03 / coder-p103; chain p1-03 started 12:26 | stage-p1-01/02/03, p1-03/chain.out | NOT IN MAIN | none exists on disk |
| S15 | from_coder.md:603–604 | `python -I p1-01/p1_check.py BASE CAND OUT` with expectations written before the run | p1-01/p1_check.py | NOT IN MAIN | not found anywhere searched; not in git or the hand-over |
| S16 | from_coder.md:605–607 | gdb measurements with the script gdb_array.txt | steps/handoff/coder-20261129/coder-tools-20261129/gdb_array.txt | IN MAIN | tracked copy; measurements not re-run |
| S17 | from_coder.md:406, 448, 495 | П1.2 (DESIGN-P1-2.md) сохранён, ждёт | DESIGN-P1-2.md (design, tracked); code: none | NOT IN MAIN | `own_kind(…) = 10` occurs 0 times in main; lmx_graph_admit_field (lmx_graph_run.lm2:4832) has no such branch; stage-p1-08 has none either |
| S18 | steps/handoff/coder-20261129/designs/ | 16 DESIGN-*.md design texts | git | IN MAIN | all 16 tracked (git ls-files) |
| S19 | 413830f34 | member access through an address in the L2 to L1 generator | 413830f34 | IN MAIN | 349 of 349 added lines present |
| S20 | 566dfb13f | null reference printed; answer 3 for a named field without a formal | 566dfb13f | IN MAIN | 73 of 73 |
| S21 | 06080dbeb | read of a prepared declaration of a written name in own data (d5) | 06080dbeb | IN MAIN | 178 of 179; the missing line was removed by Opus's fcb185723 (29 Nov) |
| S22 | 2740a59ab | native descriptors outside the profile of an immutable value (d7) | 2740a59ab | IN MAIN | 124 of 127; three lines removed by the coder's 82d60622b |
| S23 | 1ae7083cf | the `:=` token at the start of a field read as an atom in the common P0 | 1ae7083cf | IN MAIN | 15 of 15 |
| S24 | 69d2f5cc6 | fixture uninit_reference_visibility corrected by the norm | 69d2f5cc6 | IN MAIN | 22 of 22 |
| S25 | bbf1a00f1 | case 122 of the kernel self-test corrected by the norm | bbf1a00f1 | IN MAIN | 30 of 30 |
| S26 | dd76729c9 | reference_model_refused reclassified; paired control added | dd76729c9 | IN MAIN | 36 of 36 |
| S27 | 02bb3da2d | state of a reference to an unnamed place; row pinned | 02bb3da2d | IN MAIN | 33 of 33 |
| S28 | 95663c7a0 | decisions on a reference without a named referent (records) | 95663c7a0 | IN MAIN | docs commit; in main |
| S29 | 6fbc30fd4 | record of the uninit reference corrected (wrapper kind 8) | 6fbc30fd4 | IN MAIN | docs commit; in main |
| S30 | 82d60622b | record of the alias control corrected (lmx_qualify_edge) | 82d60622b | IN MAIN | docs commit; in main |
| S31 | d9ab7c768 | links of the author's supplement repaired | d9ab7c768 | IN MAIN | docs commit; in main |
| S32 | 8769bf151 | full-list log path in the generator witness | 8769bf151 | IN MAIN | docs commit; in main |
| S33 | c1422be73 | structural call takes written actuals by the norm (K2, S2) | c1422be73 | IN MAIN | its `@@:` locals and its `sizeof(@)` line are in main (§4.3) |
| S34 | 4d662c008 | pools of the arena in an ordered subsequence of their hot kinds | 4d662c008 | IN MAIN | `c.LmxPool@@: slot 0` at lmx_arena.lm2:234 and :257 |
| S35 | b95473d2f | return tail carried as the Structure the launch block describes | b95473d2f | IN MAIN | `@@: place_out` at lmx_graph_run.lm2:5229 |
| S36 | 717cb32fd | merged the author's documentation supplement (examples with `@[` heads) | 717cb32fd | IN MAIN | 20 lines in tests/doc_examples/src (examples, not implementations) |
| S37 | cbad3b912 | structural call result described by a block | cbad3b912 | IN MAIN | `@@: actuals` at lmx_graph_run.lm2:5899; `@@: refs void` at selfbuild/tests/dyn/graph_structure_result.lm2:81 |
| S38 | from_coder.md:699–711 | open items 10–14 | none | OPEN | not claims; not counted |

**Counts.** IN MAIN 28 (S01, S02, S03, S06, S07, S08, S10, S16, S18–S37). NOT IN MAIN 6 (S04, S05, S11, S14, S15, S17). PARTLY 3 (S09, S12, S13). OPEN 1 (S38, not counted). Total claim rows 37.

The 13 coder commits named in the request are all covered: 006a6ae33 (S01), bbad344aa (S08), 6fbc30fd4 (S29), 02bb3da2d (S27), 95663c7a0 (S28), dd76729c9 (S26), 06080dbeb (S21), 69d2f5cc6 (S24), bbf1a00f1 (S25), 2740a59ab (S22), 82d60622b (S30), 566dfb13f (S20), 413830f34 (S19). All are ancestors of main.

## 7. Outside main

- **Folders.** 32 of the 47 folder-like names from_coder.md mentions are absent (§1, §3). Among the 15 that exist, the kept ones are listed in §2.
- **Dry folders.** `build2/coder-grammar-20261127/p0mix-a4/dry` and `p0mix-a2/followup/dry` exist. The hand-over keeps a copy of `p0mix-a4/dry` (tracked in bded81f95).
- **Patches.** `p0mix-a2/followup/patch/build.lm2.patch` and `p0_parser.lm2.patch` reverse-apply (applied). `l2_graph_tool.lm2.patch`, `p0_scan.lm2.patch` and `suite.lm2.patch` neither apply forward nor reverse (stale). `p0mix-a4/patch/a4-dry.patch`, `steps/handoff/coder-20261129/p0mix-a4/patch/a4-dry.patch` and `a4-dry.stale-0159.patch` neither apply (stale). The A4 check mode is in main from Opus's `59867c678` (29 Nov).
- **Stashes.** Five entries, none the coder's: stash@{0} "On main: [codex] Preserve Astra drafts before slice362 integration"; stash@{1} to stash@{4} on fable and grokbot branches.
- **Branches, worktrees, tags.** No branch name contains "coder". Eight worktrees are listed, the main checkout among them; the others are under build/ and build2/codex_fix250generationchain01/wt/; none is the coder's. No tag contains coder, p1 or p0mix.
- **Unreachable objects** (`git fsck --unreachable --no-reflogs`; `--lost-found` not used). 426 unreachable commits: 409 by Mikhail Kravchenko, 7 opus, 3 fable, 3 Grok_bot, 2 codex, 1 helper, 1 haiku; 412 dated 2026-09, 13 in 2026-11, 1 in 2026-12. None is the coder's. One of them is my `2a81e9576` (haiku, 30 Nov, "Docs search: the fn and sub words in the scope, classified (FN-SUB-20261130-01)", one file, dev/docs_short/haiku/FN-SUB-20261130-01.md, 1364 lines), which is not reachable from main. 482 unreachable blobs and 1528 unreachable trees are not attributed (UNKNOWN).
- **Coder root.** The DESIGN-* files there are tracked through the hand-over. The check logs, temporary notes and stage-g12-*.sha256 in the root are not tracked.

## 8. Commits after the coder's, on the same П1.1 files

Files: selfbuild/src/l2src/{l2_graph_build, lmx_array_owned, lmx_graph, lmx_graph_run, lmx_types}.lm2, selfbuild/tools/build.lm2, selfbuild/inputs.sha256.

After 006a6ae33 (in main): by opus, 29–30 Nov: `59867c678` (the P0/MIX A4 check), `b64591f78` (graph-program tool, S3), `fcb185723` (S1, names in DATA), `69107eeb5` (S2, name by declaration), `17ef30dab` (S2 fix), `ada91efff` (physical-write candidate pwc02). By the coder, touching only manifests: `700d288e5` (28 Nov), `9d0dbf6db` (28 Nov), `b136a5fdf` (28 Nov), `bb5a088b6` (29 Nov).

## 9. UNKNOWN

- The cleanup script's location and candidate set; the keep list the run used (build2-keep.txt was written after both bulk reports); whether the ten held unpublished sources; `stage-p0a4-02-wide` kept by the same run. (`fable-review-20261129` is resolved, see section 2.)
- Where, in main, the refusals for the table's forms sit.
- The origin of the 32 stage-only unit files with `sizeof(@: void)`.
- The second copy of `@@: entry void 0` (lmx_graph_run.lm2:7566): the origin commit is not established.
- Whether the three p1_* scripts in the hand-over (p1_fix_arena.py, p1_split_decoder.py, p1_unify_literal.py) came from p1-01.
- The contents of 482 unreachable blobs and 1528 unreachable trees.
- The measured numbers of the coder's records were not re-run; they are recorded as found.
- Who wrote the sentence of 149800b0ab (the git identity is shared, and its subject has no agent tag).

## 10. Method

- Ancestry: `git merge-base --is-ancestor`. Survival: the exact text of each added line, looked up in main's file after stripping.
- Pickaxe: `git log -S` for the sentences and names.
- Scans: textual, with string literals and `#` comments removed (scan_fast.py, scan_l2_stage.py, missing_refs.py, keepcmp.py in the session scratchpad). L1 (.lm1) files are not in the stage scan.
- Only this report is written in the repository.
