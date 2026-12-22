# What the service and the daily checks stand on when the bootstrap is gone (fable_pc, 21 December 2026)

Ordered by Opus, as the plan of the last commit. Paper only: I ran nothing and edited no code. **D** marks a
derivation of mine, **for the lead** a point to decide, **owed** a list a helper is to make. Sentences are quoted from
files I opened. It continues [BOOTSTRAP-LEAVES](BOOTSTRAP-LEAVES-20261220.md); what that page decided is not repeated.

Read: `dev/k3-work/coder/seed/BOOTSTRAP-USERS.md` and `build_from_seed.sh` (60a8f5b6d); `tools/lmx_dev/README.md`,
`USAGE.md`, the heads of `acceptance_by_tool_wsl.sh`, `natives_by_tool_wsl.sh`, `syntax_build_wsl.sh`, the list of
methods of `new_sources.py` and `server.py`; `lmx-dev/kernel-3/kernel/tool.lm2:1-36`, `kernel/sys.lm2:1-40`,
`tests/syntax_check.lm2:1-40`, `recipe.lm2`, `tool-program.lm2`; `docs/spec/CORE.md` 0.3, 0.6, 0.7;
`AGENT_RULES.md#full-builds-on-wsl`, `#build2-and-seed`; `work_plan.md` (the state of 20 December, the two orders of
6 December, the end of stage 3); `design/lmx-dev-tools/README.md`, sections 3 and 5.

## 0. The sentences that decide

- «The seed is the C snapshot of generation 2. Before anything is removed, the seed is restored on a clean clone that
  has neither `build/` nor the bootstrap translator nor a product of the former line, and the self-build of `src/` is
  repeated from it. Only after that the bootstrap translator and the former trees are removed, and a clean clone
  starts from `seed/`.» (`docs/spec/CORE.md`, 0.6)
- «После каждой успешной полной самосборки на WSL исходники, которые её дали, обновляются в `src/` и коммитятся
  вместе с отпечатком.» (`AGENT_RULES.md#full-builds-on-wsl`)
- `src/` is «the source of the working self-build; the only input of a build», with `kernel/<component>/`, `tool/`,
  `tests/` (`CORE.md`, 0.3).
- The service stays Python: «адресное исключение для инструмента разработки; Python не становится языком ядра или
  входом B2/B3. MCP-проверки исходников не исполняют LMX» (`work_plan.md#kernel-draft-order-20261206`). So only its
  producer changes.
- «После приёмки: затравочный переводчик и прежние деревья удаляются, команды сборки в инструкциях агентов заменяются
  командами новой линии.» (`work_plan.md#stage-3`)
- «every expected result is derived from a rule of the documents, never fitted to a run» (`CORE.md`, 0.7, item 5);
  «Matching generations alone cannot identify a binding error» (item 6).

## 1. One producer: the tool made from the seed

**D.** After the removal there is one producer of C, and it has one command, the one it has today
(`kernel/tool.lm2:26-27`): the recipe, the folder of the components, the program file, the folder of the product.
Nothing is added to it: no command word, no flag, no environment variable («The tool reads no environment variable»,
`tool.lm2:17`). Every check below is that command on a prepared folder, or a small LMX program that the same command
translated.

The tool of the service is the one compiled from `seed/` (the accepted kernel), not a generation 2 of the working
tree. Ground: once the bootstrap is gone, generation 1 of any step IS the seed's tool translating the new sources
(`BOOTSTRAP-USERS.md`, first row). So «the seed's tool translates it» is the first thing every kernel source must
satisfy, and it is the stable producer: its pin changes when the seed is refreshed, not after every edit.

A consequence that already held with the bootstrap («The bootstrap translates only the forms that the first build
uses», `CORE.md` 0.6): a form the seed's translator does not write enters the kernel's own sources only after a
refresh of the seed whose kernel writes it. First the kernel learns the form, is accepted and becomes the seed; then
its sources may use it.

## 2. The steps, in order, each with its proof

While the bootstrap still lives every step has two producers to compare. Steps 1–6 use that; step 8 ends it.

| # | Step | Who (as today) | Proof |
| --- | --- | --- | --- |
| 1 | `build_from_seed.sh` stands in `tools/` in place of the script of the former line; its sources are `src` by default | Coder | on a tree with no `build/`, no `lmx-dev/bootstrap`, no Python: exit 0, «SEED REPRODUCES ITSELF» (shown on 60a8f5b6d with `lmx-dev/kernel-3` as the sources) |
| 2 | `generations_wsl.sh` starts from the seed's tool; the switch `LMX_GENERATIONS_FROM_BINARY` becomes the only road and its name goes | Coder | **the last use of the bootstrap:** on one commit the chain started by the bootstrap and the chain started by the seed's tool give the same C and the same text for generation 2, byte for byte. That shows the seed's tool is a generation 1 |
| 3 | The form gate and the syntax checker are translated by the tool from a program file of one root line each | Coder | the gate: the same lines as `form_gate_wsl.sh` gives today (clean, refused, findings, wrong, crashed); the checker: the same answer on every file of `tests/parser/` and on the fences of `html/LMX_grammar.en.md`, by the binary made by the bootstrap and by the one made by the tool |
| 4 | The natives: the table by the tool is the only acceptance | Sonnet, Haiku | proof 5 of the plan complete: every line of `tools/lmx_dev/acceptance_cases.tsv` PASS or N/A with its reason; today 46 of 55 |
| 5 | The service's phases on the tool (section 3) | to give out | the fixtures of section 3, each answer from both producers on the same file before the bootstrap goes |
| 6 | The graph tools of the service (section 4) | for the lead | section 4 |
| 7 | The sources laid out as `src/`; the accepted full self-build on that layout; `seed/` and `src/` in one commit (section 5) | Opus, Coder | section 5 |
| 8 | The removal, one commit (section 6) | Opus | section 6 |
| 9 | The instructions (section 7), in the commit of step 8 | Opus, helpers | every command of section 7 run once as written |

## 3. The phases of `check_file`

| Phase | Runs | Answer |
| --- | --- | --- |
| syntax | the native of `SyntaxCheck\run` (`tests/syntax_check.lm2`), as today. Its C is written by the seed's tool from the sources of the checkout, so that it reads what the current Reader reads; its pin records the tool's hash where it records the bootstrap's today (`native_syntax.py:91-95`) and goes stale after an edit of the Reader, as today | unchanged: `passed`; `refused` with `line:column: message`; `unavailable` with the state of the pin. The producer is `kernel-3 reader`; the second name goes when P0 goes |
| static | the tool's one command on a prepared folder; the C is not kept | `passed` at exit 0; `refused` at exit 9 (the parser: the file and the line) and exit 11 (the operator's `errors`: the rule and the place); every other exit (2–8, 10, 12, 13, 14) is `notRun` with the tool's own line, never `passed`. **Corrected on 21 December after Astra's review:** exit 13 exists (`kernel/tool.lm2:444-458`: the text of the program could not be written); at 13 the C IS written, so the service and the acceptance script must read the tool's exit code and never judge by the presence of `lmx.c` |
| translate | the same run; the C and the manifest of the inputs are kept and named in the receipt | as static, plus the path of the C |

- The prepared folder is the one `acceptance_by_tool_wsl.sh` already makes for a case: the kernel, the file with the
  files of its test modules, the recipe `components: kernel test`, the program file of one root line `Entry()`.
  The service calls that preparation; it does not write a second one. `--entry` keeps its meaning. A file with no
  `--entry` and no root code has nothing to translate: `notRun`, with that reason.
- Static and translate are one run because the tool calls `sys.compile` once and «compile is translate and its next
  phase» (`kernel/sys.lm2:36`). This is the lead's decision 4 of 20 December: no `sys.check`, the static phase is
  served by the errors of `sys.translate`. A run that stops before the C is not added: no document asks for it.
- All three phases run in WSL, as syntax does now. Nothing of the tool runs on Windows until the windows C exists
  (decision 1 of 20 December). With no VM the answer is `unavailable`.
- The receipt keeps its fields; `producer` is the SHA-256 of the seed's `lmx.c`, and the stale check of the server
  hashes the seed where it hashes `lmx-dev/bootstrap` (`server_state.py:94`).

**Dropped with the bootstrap, nothing in their place:** `bootstrap_worker.py`; the tool and command `bootstrap`
(`server.py:120`, «запуск прежней настроенной связки»); `bootstrap-check.json` and `module-ledger.json` of
`lmx-dev/kernel-3` and of `lmx-dev/gate` (the closure and the entry are the recipe and the program file); the status
`PENDING_KERNEL3` and the historical expectations; the producer name `python-bootstrap`; the batch of the acceptance
(`run_batch`, `new_sources.py:520`); `--target-os`.

**The fixtures of step 5 (D).** Four small files are enough, each with the rule that gives its answer: one that
translates; one the Reader refuses; one the walk refuses with a note (for instance `return_local_address`); one
whose recipe names an executed check (exit 7, `notRun`). The twelve tests of the service that build fixtures on the
bootstrap are rewritten on these, not ported one by one.

## 4. `catalogue_build`, `query_catalogue`, `graph_diff`

They stand on the bootstrap's graph export (`graph_worker.py:42`, «Каталог графовых фактов использует собственный
поддержанный bootstrap frontend», `tools/lmx_dev/README.md`). Their project says what they are to be: «схема
повторяет записи чистого графа и не вводит других структур … Второго парсера нет»
(`design/lmx-dev-tools/README.md`, section 3). So the only honest source after the removal is the kernel's own graph,
and a Python reader of LMX text is excluded.

They are no condition of the leaving: `CORE.md` 0.6 and 0.7 do not name them. **For the lead,** two ways:

1. At the removal the three tools answer `unavailable: no producer` and return later.
2. Before the removal one small LMX program, built by the tool as the syntax checker is, prints the rows of the table
   `node` for a file (parent, index, kind, head, type, value). `graph_diff` and the query `forms` need that table
   alone; `decl`, `ref` and `csym` wait for a part of the walk that tells them.

I take the first: the second is new work that no proof of the leaving needs, and its form can be chosen better when
the walk can also give `decl` and `ref`. Not looked at by me: whether the clean graph keeps the line of a node; if
not, `line` and `col` of the table are empty in either way.

## 5. The seed and `src/`

**The layout comes first (D).** The C of the unit depends on the order of the files (the tool joins «every file of every component in the order of
the recipe, then the program's own file», `kernel/tool.lm2:382`; the files of a folder go by their names, `:133`), and `src/kernel/` has «one folder per component of §0.4». The recipe already carries the
line for it (`recipe.lm2:3-4`: `components: arena types records names parser graph expression binding translator l1
cdoor thread`). So the seed must be the C of a self-build run ON that layout, or the first `build_from_seed.sh` over
`src/` will not reproduce it. The order:

1. A table of the 97 files of `kernel/`, each with its component (**owed**; the components are the rows of
   `CORE.md` 0.4). **For the lead:** the working tree `lmx-dev/kernel-3/kernel/` takes the same folders in that
   commit. Then a refresh of `src/` is a copy of a tree, with no table to keep in step, and the recipe is one file.
2. The full self-build on that layout, on WSL: generations 2 and 3 equal, the form gate, the table of the natives.
3. `seed/linux/` := the files generation 2 wrote; `src/` := the sources that gave them (`kernel/`, `tool/` with the
   recipe and the program file, `tests/`). One commit, made by whoever ran the build; the lead publishes it.
4. The proof on a clean tree. «Nobody makes new clones or worktrees of the repository» (`AGENTS.md`), so the clean
   clone of `CORE.md` 0.6 is an export of the commit: `git archive HEAD seed src tools/build_from_seed.sh` unpacked
   into a new folder of the VM, and the script run there. Exit 0 is proof 8. **For the lead:** accept the export as
   the clean clone.

**The files of the seed** are what the script compares: today `lmx.c` and `lmx.lmx`. When the program that builds
the kernel's graph by commands is part of the unit (the author, 20 December), the binary no longer reads the text
when it starts; the script changes in that commit, and nothing else of this page does.

**After every accepted full self-build** (the rule of `AGENT_RULES.md#full-builds-on-wsl`, at least daily, in the
WSL clone after `git pull --ff-only`): the cycle is steps 2–4 above, started from the current seed. Where it is
green and the working tree differs from `src/`, the same one commit refreshes both. Where it is not green, nothing
is refreshed and the first difference is reported. One owner runs it and makes the commit (**for the lead**: who;
today it is Coder's script and Haiku's windows).

## 6. The commit of the removal

It goes after step 7 is published and proven. It removes, and nothing else:

| Leaves | Why |
| --- | --- |
| `lmx-dev/bootstrap/` | the governing sentence; its archive is `lmx-dev/old/bootstrap/` (`CORE.md` 0.6) |
| the former seed: everything in `seed/` but `linux/lmx.c`, `linux/lmx.lmx` and the README; `tools/seed_refresh.sh` and `tools/build_from_seed.sh` of the former line (replaced in step 1) | «the former trees» |
| `lmx-dev/kernel-draft/` and `lmx-dev/redesign/astra/kernel-draft/`, with the manifests that pair them | they are copies kept equal to `kernel-3` by hand («Общие исходники сверяются с…», `work_plan.md#kernel-3-20261214`); after step 7 the second copy of the sources is `src/`, and it is made by a build, not by a mirror |
| `lmx-dev/gate/` | the gate of 14 December with a lexer of its own; the gate on the Reader took its place (proof 6) |
| `bootstrap-check.json`, `module-ledger.json`; `bootstrap_worker.py`; the lines of section 3 | their reader is gone |
| the other trees of the former line (`lm1/build`, `selfbuild/`, the s5 scripts and what else `CORE.md` and the plan call the former line) | **owed:** the list, each with the sentence that names it former and with a search that no file that stays reads it |

`lmx-dev/old/` stays, byte for byte. Not judged by me: `lmx-dev/js-parser`, `lmx-dev/c99.py`, `lmx-dev/stage-0`,
`lmx-dev/stage-1`, `lmx-dev/review`, `lmx-dev/redesign` outside the mirror; the owed list says for each whether
anything that stays reads it.

**Proof of the commit:** (a) a search for `lmx-dev/bootstrap`, `bootstrap.py`, `kernel-draft` and `python-bootstrap`
over the tracked files outside `lmx-dev/old/` and the archives finds nothing but history notes; (b) the export of
that commit passes `build_from_seed.sh`; (c) `service_status` lists no file of the bootstrap and is not stale;
(d) the table of the natives and the form gate give what they gave on the commit before.

## 7. The instructions

The new line has five commands. Each instruction that orders the bootstrap is rewritten to name them.

| Purpose | Command |
| --- | --- |
| The tool from the seed, and that the seed writes itself | `sh tools/build_from_seed.sh` (WSL) |
| A step of the kernel: generations 2 and 3 equal | `tools/lmx_dev/generations_wsl.sh <checkout>` |
| The natives | `tools/lmx_dev/acceptance_by_tool_wsl.sh <checkout> <tool> <out> [case …]` |
| The form gate | `tools/lmx_dev/form_gate_wsl.sh` |
| A source file | `entry.py check FILE --phase syntax\|static\|translate`, spelled as today |

| File (lines of 892e0d5de, from coder's list) | Change |
| --- | --- |
| `AGENTS.md:53` | the paragraph «Temporary Python bootstrap» becomes one on the seed and the tool; «Remove the bootstrap only after B2/B3 and clean seed restoration» is done |
| `AGENT_RULES.md:57-58, :104, :109`; `#build2-and-seed` (the commands of the former seed, `gcc`, `start_pf_s5.sh`, `seed_refresh.sh`); `#full-builds-on-wsl` (`bootstrap(profile="selfHost")`) | the commands of the table above; the cycle of section 5 |
| `to_fable2_fast_build.md:71-84, :275` | the seed and its refresh |
| `READ.ME:18, :588-589`; `steps/current.md:38, :47, :51` | the same |
| `tools/lmx_dev/README.md`, `USAGE.md` | the table of the phases of section 3; `rebuild-syntax` names the tool; the generations command loses «бутстрапом этого checkout» |
| `seed/README.md`, `src/README.md` | what the two folders hold now, and the one command |
| `work_plan.md` | proofs 5 and 8 shown; the queue of 14 December names no mirror |
| `to_astra.md:143`, `to_codex.md:293`, `to_sol.md:23, :26` | the lines that order the bootstrap |
| `docs/spec/CORE.md` 0.6 | the paragraph on the temporary bootstrap is in the past tense; both editions |

## 8. How a change is proven without the old producer

The pair «before» and «after» is two tools: the seed's tool, which is the accepted kernel, and generation 2 of the
changed sources, which the seed's tool made. A change is accepted by four things, none of them a comparison with a
producer that is gone:

1. **The seed's tool translates the changed sources.** That is generation 1; a refusal here ends the step.
2. **Generations 2 and 3 of the changed sources are equal,** C and text.
3. **The natives of the table give the exits the table derives from the rules,** from generation 2. This is what
   catches an error that reproduces itself; the equality of 2 does not (`CORE.md` 0.7, item 6).
4. **The difference of the C is explained.** For a change that is to leave the product alone (a move, a file that
   leaves): the C of generation 2 equals the seed's, or differs only in the lines the change names. For a change of
   the translator: the C the seed's tool writes from the new sources and the C generation 2 writes from them differ
   exactly where the new translator writes differently, and the author of the change says where.

The seed is refreshed only by an accepted build, so «before» is always an accepted tool, and a wrong refresh is
undone by git. No second copy of an old seed is kept.

## 9. For the lead, in one list

1. Section 1: the service's tool is the seed's, and a new form enters the kernel's sources one refresh after the
   kernel learns it.
2. Section 4: the three graph tools answer `unavailable` at the removal (my reading), or the rows program first.
3. Section 5: the working tree takes the component folders in the commit that lays out `src/`; the export of a
   commit is the clean clone; who runs the daily cycle and makes the commit of the seed.
4. Owed, to give out: the table file → component; the list of the former trees with their readers.

## 10. Decided by the lead (Opus, 21 December)

1. Accepted: the service's tool is the seed's; a new form enters the kernel's sources one refresh after the kernel learns it.
2. The first way: `catalogue_build`, `query_catalogue` and `graph_diff` answer `unavailable: no producer` at the removal and return later on the kernel's own graph.
3. The working tree takes the component folders in the commit that lays out `src/`. An export of the commit (`git archive`) is the clean clone. Coder runs the daily cycle; the lead publishes the commit of the seed.
4. The table file → component: fable_pc, as a part of the architecture. The list of the former trees with their readers: helper, after the numerals.
