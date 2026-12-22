# The Python bootstrap leaves: the design of the last step of stage 3 (fable_pc, 20 December 2026)

Ordered by Opus. Paper only: I ran nothing and I edited no code. **D** marks a derivation of mine, **for the lead** a
point to decide, **owed** a list that a helper is making. Sentences are quoted from the files I opened myself. The plan is cited by anchor, because its lines move.

The governing sentence: "The seed is the C snapshot of generation 2. Before anything is removed, the seed is restored
on a clean clone that has neither `build/` nor the bootstrap translator nor a product of the former line, and the
self-build of `src/` is repeated from it. Only after that the bootstrap translator and the former trees are removed,
and a clean clone starts from `seed/`." (`docs/spec/CORE.md:237-240`)

## 1. The snapshot

**Where.** `seed/`: "Из сборки в git лежит только Си-отпечаток ядра, с которого начинается самосборка: `seed/` для
цепочки L2" (`AGENT_RULES.md:211-212`). The seed of today is the former line's (`seed/README.md`: the C of stage a4e,
83 headers, `rt0/`, `base/`, `linux/`, scripts that need gcc); it goes with the former line, and the new seed is three
files (decided by the lead on 19 December, [GENERATIONS](GENERATIONS-20261219.md), section 7, point 5).

**For which targets.** The sources are one set; the unit is written for ONE target. `kernel/walk.lm2:2050`: "an `os:`
Structure of this level: the cells of the branch that the unit is built for … are cells of the level";
`kernel/target.lm2:3-6`: the target is "a constant of the kernel, chosen by its `os:` branch … a target other than the
kernel's own comes later as a field of the recipe". So the C that generation 2 writes on WSL is the linux C, and no
tool of today writes the windows C. What follows (**D**):

| Target | File | Made by | When |
| --- | --- | --- | --- |
| linux, LP64 | `seed/linux/lmx.c` | generation 2 on WSL | at the acceptance; it is the condition of the leaving |
| win, LLP64 | `seed/win/lmx.c` | the same tool on WSL, with the target as a field of the recipe | when the recipe has that field; no condition of the leaving |

The names `linux` and `win` are those of `kernel/target.lm2:15,19`. The windows C is no condition, because nothing of
the daily work runs a windows binary: the natives and the syntax checker are built and run on WSL
(`AGENT_RULES.md:183`, "Нативные проверки собирает закреплённый TinyCC 0.9.27 на WSL"; `tools/lmx_dev/native_syntax.py:58-61`),
and a full self-build never runs on Windows (`AGENT_RULES.md:194-196`). After the bootstrap is gone, the only road to a
windows tool is that cross translation; the bootstrap's `--target-os` is gone with it. **For the lead:** accept this,
or make the windows C once by the bootstrap's road before it leaves.

What differs between the two texts: the branch of `os:` — read by me, the lines above. The width of types — coder's
answer of 20 December, from the C of generations 2 and 3: the tool computes no number from a width. `sizeof(` stands
366 times and `offsetof(` 122 times as written, for the C compiler of the target; the suffixes and the casts are to the
TYPEs the sources name. One place is **not traced**: the translator builds its table of TYPEs at its start with the
`sizeof` of the machine it runs on. If the TYPE of a literal is chosen by that table, a tool on WSL chooses by LP64 for
a win target. So before the target becomes a field of the recipe, that table must take its widths from the target.
This is a task of the windows C, after the leaving.

**Corrected on 20 December by the author's words.** «Не надо никакие настройки нигде хранить -- Live Graph
сохраняетс toLmx и из него же восстанавливается, там этот introduction не для красоты словца написан -- мы его реализуем
_в точности как написано_». And the introduction: the C99 snapshot of the kernel «компилируется на целевой системе и
самостоятельно разворачивает остальное окружение» (`html/introduction.ru.md`). So the table and the script below are
too much: `seed/toolchain.env` and `seed/MANIFEST.sha256` are stores of settings beside the graph, and they are
**withdrawn**. The seed for a target is the C99 snapshot and the text of the kernel's graph that `sys.fromLmx`
restores (the author on `toLmx` and `fromLmx`, the same day); what the tool has to know stands in that graph, the
recipe included, which is LMX data already. The script compiles the C with the C compiler of the machine and starts
the tool; the pinned TinyCC is our discipline for the tests, not a part of the seed. The table and the script are left
as they were written, to show what was withdrawn.

**The seed, three files and one more:**

| File | What |
| --- | --- |
| `seed/linux/lmx.c` | the C of generation 2, one unit |
| `seed/MANIFEST.sha256` | the SHA-256 of every `lmx.c`, in the form `sha256sum -c` reads |
| `seed/toolchain.env` | `TCC`, `TCC_SHA256`, `TCC_LIBDIR`, `LIBATOMIC`, `LIBATOMIC_SHA256`, `CFLAGS`, `LDFLAGS`, and the commit of the sources |
| `seed/README.md` | the command below, and how the pinned TinyCC is installed |

`toolchain.env` holds the values that stand today as Python constants (`tools/lmx_dev/native_syntax.py:61-67`); the
service then reads the same file, so the pin is written once (**D**). The pinned TinyCC is not in git: it stands at
`/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc`. The command that installs it must be in the README, or a clean
clone on another machine cannot start. I did not find that command (searched the name of the folder over the tracked
files outside `old/` and `steps/`: only uses, no install). **Missing.**

**The script,** `tools/build_from_seed.sh`. The name stays, because `AGENT_RULES.md:218` names it; the text of that
rule and of `seed/README.md` is rewritten in the same commit. The line of the tool is the one generation 2 ran with on
20 December, four arguments: the recipe, the folder of the sources, the program file, the folder of the product
(coder).

```sh
#!/bin/sh
# The tool from seed/ on a clean clone (WSL Ubuntu), and the proof that the seed writes itself.
set -eu
T=${LMX_SEED_TARGET:-linux}; O=${1:-build/seed}
. seed/toolchain.env
(cd seed && sha256sum -c MANIFEST.sha256)
[ "$(sha256sum "$TCC" | cut -d' ' -f1)" = "$TCC_SHA256" ]
[ "$(sha256sum "$LIBATOMIC" | cut -d' ' -f1)" = "$LIBATOMIC_SHA256" ]
mkdir -p "$O/out"
"$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$O/lmx" "seed/$T/lmx.c" "$LIBATOMIC" $LDFLAGS
"$O/lmx" src/tool/recipe.lm2 src/kernel src/tool/tool-program.lm2 "$O/out"
cmp "seed/$T/lmx.c" "$O/out/lmx.c" && echo "SEED REPRODUCES ITSELF"
```

## 2. What leaves the kernel

**The measure.** A file of `kernel/` is in one of four states:

| State | Meaning | What happens |
| --- | --- | --- |
| reached | the unit of the tool reaches it | stays: it is the first build |
| component ahead | not reached, but it is the part of a component of `CORE.md` 0.4 written for a later stage | stays; its tests must be translated by generation 2 (section 3) |
| mixed | a file of the old road of which the unit reaches a few methods | the reached methods move to the file of their component; the rest leaves |
| old road | not reached, and a reached file already does its work | leaves, with its tests |

"Component ahead" is read from the row `thread` of `CORE.md` 0.4: "Message as the owner of an arena, Thread, the start
of R0 under the stub, roots; then mail, `sys.endturn`, saving of a Thread, collection. The first build has the first
four in their smallest form". So mail, the executor, children, settle and collection stay though the tool reaches
none of them.

**Why the old road leaves before the acceptance, and not after it (D).** Two sentences. The final check, which is gate 3
of the acceptance (`CORE.md:252-254`): "разбор один: ни построитель, ни транслятор, ни прежний frontend своих разборов
выражений или записей не держат" (`work_plan.md#final-check`, condition 1). And: "После каждой успешной полной самосборки на WSL
исходники, которые её дали, обновляются в `src/`" (`AGENT_RULES.md:199`), where `src/kernel/` has "one folder per
component of §0.4" (`CORE.md:105`). The tool reads the folder whole, so a second parser that lies in the folder is
a source "that produced" the build and would go to `src/`, where no component holds it. So the order is: the old road
leaves `kernel/`, then the accepted build, the seed and `src/`, then the bootstrap. This also gives every step of the
leaving two producers to check with, the bootstrap and the tool.

**The measure has a runner.** `dev/k3-actors/coder/first-native/unit_reach.py` makes the C name of every method of
every file and looks for it in the product; its table is
[REACH-20261220](../coder/first-native/REACH-20261220.md) (coder; the C of generations 2 and 3, 1228 functions, all
accounted for). Of 113 files 68 are reached and 45 are not. A file of the old road leaves when the table gives it no
method in the unit.

**The unit is not free of the old road.** It holds (coder's table; I read the heads of `extent.lm2` and of the table,
not every line):

| Old file | Methods in the unit | What brings them in |
| --- | --- | --- |
| `binding.lm2` | 80 of 179 | `typing.lm2` 18 call sites, `expression.lm2` 16, `lower.lm2` 16, `extent.lm2` 8, `l1_emit_expr.lm2` 7, `l1_emit_stmt.lm2` 2; the walk 21 and `unit.lm2` 4 |
| `expression.lm2` | 45 of 81 | `typing.lm2` 37, `extent.lm2` 6, `lower.lm2` 6 |
| `typing.lm2` | 21 of 60 | `extent.lm2` 7, and nothing else that is reached |
| `binding_control.lm2` | 2 of 2 | `l1_emit_stmt.lm2` 1, `binding.lm2` 1 |
| `l1_callee.lm2` | 6 of 7 | `l1_emit_expr.lm2:1082`, `:1501` |
| `lower.lm2`, `lower_synth.lm2` | 13 of 51, 1 of 5 | the walk 8 and 2, `unit_declarations.lm2` 6, `unit.lm2` 1 |
| `parser.lm2` | 8 of 100 | the Reader 14 call sites: the document (`open`, `close`, the diagnostic, the position, `append`) |

Not old road, though the names say so: `static.lm2` (38 of 40) is the arithmetic of a static integer, and the fold of
the Reader stands on it (`fold.lm2` calls it 14 times; `reader.lm2:457` calls `Fold\list_to_int\run`); `lower_text.lm2`
is the sink of the L1 text for the walk, the unit, the translator and the tool. Both stay; the second under a name of
the new route (the lead, section 5).

**Five bridges carry all of it (D).** A bridge is a place where a file of the new route calls a group of the old one.
Cut them, and `unit_reach.py` must show zero for the seven files above.

| # | Bridge | What is cut | Why it is the old road and not a component |
| --- | --- | --- | --- |
| 1 | `builder.lm2` → `Extent` → `Typing` → `Expression`, `Binding` | the Builder takes the count of a TYPE head from what the Reader has grouped and folded | `extent.lm2:3-8` says of itself: "the log that the one grouper of Expression reads … is written here from the records themselves … only the walk over the nodes is written again here". That is a second grouping of an expression in the builder, which the final check excludes: "ни построитель, ни транслятор … своих разборов выражений или записей не держат" (`work_plan.md#final-check`, condition 1) |
| 2 | `l1_emit_expr.lm2`, `l1_emit_stmt.lm2` → `Binding`, `BindingControl`, `L1Callee` | the writers of C stop reading the binding log | a call is written by the C name of the callee (L1, section 12; `work_plan.md#kernel-3-state-20261219`, «Сделано») |
| 3 | the walk, `unit.lm2`, `unit_declarations.lm2` → `Lower`, `LowerSynth` | the thirteen methods and `array` move beside the walk, without the calls into `Binding` and `Expression` that `lower.lm2` makes | they print a TYPE, a place and a value as L1 text; that is the translator's |
| 4 | the walk, `unit.lm2` → `Binding` | `door`, `modifier`, `position`, `index` move to the files the lead named (section 5) | leaf questions about a word and a list |
| 5 | the Reader → `Parser` | the eight methods of the document move to a file of their own | the Reader's source document is no parser |

Bridge 1 is the only one that is a design and not a move. `[2 * 3]int` is folded by the Reader today
(`docs/spec/CORE.md` 2.1, as `fold.lm2:3-13` cites it: operands that "are all known integers"). `[sizeof(int)]char`
is not, since the fold has no `sizeof` among its signs (coder). **For the lead:** the count that holds a `sizeof` is
either left as written for the C compiler, as the 366 other `sizeof` of the unit are, or the fold learns `sizeof`.
I take the first: it is what the unit does everywhere else, and the table of widths of bridge 1 would otherwise be
the host's (section 1).

**The order, so that every step builds.**

1. The five bridges, one commit each. The unit changes, so each is checked by the full chain: generation 1, 2, 3 and
   the texts of 2 and 3 equal (`tools/lmx_dev/generations_wsl.sh`, coder), and the natives that stay.
2. `unit_reach.py` again: `binding`, `binding_control`, `expression`, `typing`, `extent`, `l1_callee`, `lower`,
   `lower_synth`, `parser` have no method in the unit.
3. The files leave, with their tests, in the commit after which no remaining file names one of their groups: first
   `translation*.lm2`, `lower_call`, `lower_callback`, `lower_control`, `lower_ref`, `lower_unit`, `lowered`, which
   are not reached today; then `typing`, `extent`, `binding_control`, `lower`, `lower_synth`, `l1_callee`,
   `expression`, `binding`. The second measure, for the files the unit does not reach: no remaining file names the
   group (section 6, Haiku's table 1A, column b).
4. P0 last: `parser.lm2`, `fields.lm2` ("The field reader of P0", `kernel/fields.lm2:3`), `parser_service.lm2`. Two
   things hold it. The generated L1 is read through the
   parser service until the switch to the Reader is published. And the syntax checker falls back to it: "kernel-3
   reader, or P0 where the reader writes no form yet" (`tools/lmx_dev/native_syntax.py:41`). So P0 leaves when the
   Reader reads every form the checker is asked for; the rare forms are in work at Haiku and Helper
   (`work_plan.md#kernel-3-state-20261219`, «Параллельно»).
5. The ready C text of the atomics is step 6 of the plan (`work_plan.md#kernel-3-state-20261219`, step 6) and is not part of this order.

**The check of a step of 3 and 4 (D):** the files it removes are not reached, so the C of generation 2 after the step
equals the C before it byte for byte, or differs only in lines the removed files gave themselves (their `include`
items: `kernel/unit.lm2:104`, "items of the files first"). One translation, and the natives that stay give the same
exits. While the bootstrap lives, each removal also updates `bootstrap-check.json`, `module-ledger.json` and the
mirrors.

**The 45 files not reached.** Fourteen are the old road and leave in step 3 and 4: the six `lower_*` and `lowered`,
the six `translation*`, `parser_service`, `fields`. The other thirty-one are components ahead and stay: the Thread
with its mail, children, executor and collection, the arrays, the callback, `cdoor_records`, `modifiers`,
`syntax_graph`, `frame_types`, `sys`, `service` and the rest of coder's list. `parser_service.lm2` and the
`translation_*` shells were written as actors around the old parser and translator and are old road. `service.lm2` is
not one of them (section 6).

## 3. What takes the place of the bootstrap in the daily work

| Service today | Made by | After the bootstrap | Generation 2 serves it? | Missing |
| --- | --- | --- | --- | --- |
| `check_file`, phase syntax | the native Reader; its C is written by the bootstrap and built by `tools/lmx_dev/syntax_build_wsl.sh` | the same binary; its C is written by the tool from a program file of the checker | yes, once that unit is written whole | the program file; the checker's unit reaches P0 until step 5 |
| phase static | the bootstrap's own check of its subset | `sys.check(@S)`: "Check names and statically known requirements for the selected calls and the data affecting them." (`html/LMX_semantics.en.md:3767`) | no | `kernel/sys.lm2` has `translate` and `compile` (lines 31-40) and no `check`; a note of the walk must carry the file and the line (not verified by me) |
| phase translate | the bootstrap writes C | `sys.compile([@S])`, which "ends with the C text" (`CORE.md:274-276`) | yes, for an entry that is the root of a program file | an entry that is a method (`--entry 'Example\run'`): the service writes the program file of one line |
| native | TinyCC on WSL | the same | yes | nothing |
| the acceptance driver | `lmx-dev/bootstrap/check_kernel_draft.py`, per case | the same driver outside `lmx-dev/bootstrap/`, with the tool as the producer | only for the cases whose forms the walk writes | the list of the natives that stay and that the walk does not write whole yet; the batch mode, or every case pays one reading of the kernel |
| the pin of the syntax checker | `syntax_check_kernel3.pin.json`; it goes stale after every edit of the Reader | the same pin, rebuilt by the tool | yes | nothing new |
| `graph_diff`, `catalogue_build` and the other tools that open the bootstrap's graph | `tools/lmx_dev/graph_tools.py`, `graph_worker.py`, `bootstrap_worker.py`, `new_sources.py`, `source_catalogue.py`, `server_state.py` name the bootstrap | the graph as the kernel's Printer writes it | not looked at | Haiku's table 2 (**owed**) names the lines |

The largest missing item is the fifth row. The tool has written one unit whole, its own. The tests of the components
ahead (mail, executor, Threads, collection) are translated only by the bootstrap today. Before it leaves, generation 2
must translate every native that stays, and each must give the exit it gives from the bootstrap. This is also the
acceptance line "Самопроверки этапов 1 и 2 проходят на поколении 2" (`work_plan.md#stage-3`, «Приёмка»).

## 4. The moment

The bootstrap and the former trees leave after ALL of these, in this order. The first seven are the acceptance
(`CORE.md:245-281`; `work_plan.md#stage-3`, «Приёмка»); the eighth is the sentence at the top.

| # | Proof | Runner on main today |
| --- | --- | --- |
| 1 | The old road is out of `kernel/` (section 2); the sources are the components of 0.4 | — (the steps of section 2) |
| 2 | The form gate is zero (`CORE.md:247-248`) | **none**: `lmx-dev/gate/` is the gate of 14 December with a lexer of its own; the gate on the Reader is [the task of 19 December](FORM-GATE-TASK-20261219.md) |
| 3 | Generations 2 and 3 equal byte for byte, on WSL, in two directories (`CORE.md:249-251`) | `tools/lmx_dev/generations_wsl.sh` (coder; in its first runs on 20 December, on main with coder's next commits); it writes `verdict.txt` |
| 4 | The five conditions by facts (`CORE.md:252-254`) | **none**. One parse is shown by `unit_reach.py`: no method of `parser.lm2`, `expression.lm2` or `extent.lm2` in the C of generation 2 (**D**) |
| 5 | The base self-checks and the call semantics, in generations 1 and 2 (`CORE.md:255-258`, `:261-266`) | the natives of [EXPECTED-E4-E6](EXPECTED-E4-E6-20261218.md) by the bootstrap; by generation 2 **none**; two cases of the base were missing on 18 December (`uninit` as a TypeRef alone; stable addresses when the arena grows) |
| 6 | No check is passed over; the empty list is in the recipe; a source that needs an executed check is refused (`CORE.md:267-273`, the list at `:271`) | the empty list: `lmx-dev/kernel-3/recipe.lm2:10`; the negative control: **none found** |
| 7 | Every native that stays is translated by generation 2 with the same exit (section 3) | **none** |
| 8 | The seed restores on a clean clone and writes itself (`CORE.md:237-240`, `:281`); the sources go to `src/` in the commit of the seed (`AGENT_RULES.md:199-200`) | **none**: the script of section 1 |

After 8, one commit removes `lmx-dev/bootstrap/`, the former trees and the old seed, and replaces the commands in the
instructions of the agents ("команды сборки в инструкциях агентов заменяются командами новой линии",
`work_plan.md#stage-3`, the last paragraph). `lmx-dev/old/` stays: it is the archive.

**For the lead, in one list.**

1. The windows C: after the leaving, by the target in the recipe (my reading), or once before it.
2. The old road leaves before the accepted build, not after it (section 2).
3. The five moves of the mixed files: who makes them, and the names of the files that receive them.
4. `sys.check` and the driver on the tool: before the leaving, as rows 7 and the static phase need them.
5. The install command of the pinned TinyCC for the README of the seed.

## 5. Decided by the lead (Opus, 20 December)

1. The windows C comes by the target as a field of the recipe, on WSL, after the leaving. It is no condition.
2. The old road leaves `kernel/` before the accepted build.
3. Sonnet makes the five moves, by the table of section 2: `door` and the registries to the C doors, the modifiers to
   a file of their own, the list helpers to records, `arithmetic` and `promoted` to types, the sink of the text under
   a name of the new route.
4. No `sys.check` before the leaving. The static phase of the service is served by `sys.translate`, whose `errors`
   carry the rule and the node; the place in the file is printed by coder's tool. The driver with the tool as its
   producer is made before the leaving, by coder (row 7 of section 4).
5. The install of the pinned TinyCC is being looked up by the lead.
6. The scripts of rows 3, 5, 6, 7, 8 of section 4 are given out when coder's verdict on the generations is there.
7. Section 2 and its measure (zero methods by `unit_reach.py`) are accepted; the five bridges are in
   `work_plan.md#old-road-bridges`.
8. Bridge 1: a count that holds `sizeof` stays as written, and the fold learns nothing new. The lead's ground: "The
   builder knows built-in operations and folds final primitive computations … A frame-dependent value, call or user
   operation remains a computation Structure" (`docs/spec/kernel-implementation.en.md:96`; I opened it, and `:95` beside
   it: "A computed form keeps its complete written Structure"); a width belongs to the
   target machine, so for the tool it is no known integer.
9. `service.lm2`, `parser_service.lm2` and the `translation_*` shells are old road. The split into Threads starts from
   `sys.compile` in a Thread of its own, started by the one road (reserve, publish, executor).
10. Before a shell leaves: where a test of the shells is the only one that runs a method of mail, executor or settle,
    that method gets a test of its own. The list is asked of Haiku (table 3 of BOOTSTRAP-USERS).
11. Executors: Sonnet takes bridges 1, 3 and 4, Haiku 2 (after the switch of the L1 reading to the Reader) and 5.
    Sonnet sends the design of bridge 1 to fable_pc before writing it.

## 6. What Haiku's tables add (20 December)

[BOOTSTRAP-USERS](../haiku/BOOTSTRAP-USERS-20261220.md), three tables, a read-only search; I read tables 1 and 2 and
the heads of the files named below.

**A correction of mine.** I counted `service.lm2` as a shell of the old parser by its name, without opening it. It is
the registry of the services of a Thread (`Service: member … status`, `kernel/service.lm2:4-14`), and `child`,
`deliver`, `executor`, `executor_mail`, `manager`, `manager_running`, `orphan`, `running_lane` and `thread` call it.
It stays. The lead's decision 9 stands for `parser_service.lm2` and the `translation_*` files only. In its place the
old road has `fields.lm2`, the field reader of P0, which names `Parser` on 87 lines and which the unit does not reach.

**The second measure.** `unit_reach.py` sees only what the unit holds. A file that stays and is not reached can
still name a group that leaves, and it breaks on the day its own test is translated. Column (b) of table 1A lists
those names. Besides the five bridges, these files that stay name a group that leaves (lines with the name, comments
included):

| File that stays | Names |
| --- | --- |
| `executor.lm2`, `sys.lm2` | `ParserService` 1 each; `sys.lm2` also `Binding` 1 |
| `operator_registry.lm2` | `Binding` 6 |
| `operand.lm2`, `operations.lm2`, `reader.lm2`, `actual_attempt.lm2` | `Expression` 2, 4, 1, 1; `Binding` 1 and 2 in the first two |
| `translator.lm2`, `tool.lm2`, `l1_graph.lm2`, `scan.lm2` | `Parser` 4, 3, 2, 2 (the document, bridge 5); `translator.lm2` also `Binding` 1 |
| `l1_state.lm2`, `l1_unit.lm2`, `builder.lm2` | `Binding` 1 each; `builder.lm2` also `Static` 1, which stays |
| `layout.lm2` | the records of the old road: `Binding` 30 lines, `Expression` 6, and one each for `Typing`, `Lower`, `LowerRef`, `LowerPlan`, `Parser` |

So a file of the old road leaves when both hold: `unit_reach.py` gives it no method, and no file that stays names its
group. The records of `layout.lm2` leave in the commit of the file they serve.

**The tests.** 46 files of `tests/` name a group of the old road (table 1A, column c); 79 files name none. The tests
of the L1 writers (the fourteen `tests/l1_*.lm2`) name `ParserService` on one line each:
they read their source through it. They stay and are moved onto the Reader before the parser service leaves.

**Table 2, the service.** Six files of `tools/lmx_dev` stand on the bootstrap: `new_sources.py` (the route of the
phases syntax, static, translate; it starts `bootstrap_worker.py`), `graph_worker.py` (`from bootstrap import
read_source_files`: the graph export), `graph_tools.py`, `native_syntax.py:91-95` (the pin records the hash of the
bootstrap as its producer), `server_state.py`, `source_catalogue.py`. Twelve tests of the service build fixtures on
it. Some thirty scripts under `lmx-dev/redesign/` and `lmx-dev/review/` call it too; they are working files of
finished steps and are not carried over.

**Table 3, what only the shells run** (made again by Haiku with the seven real shells, 5c16e43af; my first brief
had `service.lm2` among them). 44 methods of the components that stay are called by path from the shells and their
16 tests. Two of them have no other caller at all, in `kernel/` or in `tests/` (I checked both with a search):

| Method | Its callers |
| --- | --- |
| `Deliver\arena_postman_letter_destination_donor\send` (`kernel/deliver.lm2:56-61`) | `parser_service.lm2:88`, `translation_service.lm2:211` |
| `Post\arena_box_model_match_result\select_owned` (`kernel/post.lm2:643`) | `translation_service.lm2:86`, and four lines of `tests/translation_service_mail.lm2` |

When the shells leave, these two are called by nobody. **Decided by the lead (20 December):** both leave with the
shells, each in the commit after which nobody calls it; `select_owned` with its alias `OwnedMatch` and the four lines
of its test. `ThreadMail\arena_item_model_admit_result\select` stays: it is the direct receive of
`html/LMX_semantics.en.md:3033`.

Five more have no test outside the shells' set that calls them by path, but a file that stays calls them, so a
staying test may run them through it: `Deliver\letter\read`, `Deliver\record_to_ref_lmx\thread`,
`Thread\arena_parent_count\reserve`, `Thread\item_to_int\lane_ended`, `Thread\parent_child\keep`. A search by path
cannot say whether they are run. The lead: whoever removes the shells shows it by a run, with a counter in a copy of
the C of the natives that stay; a method that no native runs gets a test.

## 7. A correction of 21 December: `parser_service.lm2` stays

Sections 2 (step 4, and the paragraph on the 45 files not reached), 5 (decision 9) and 6 count `parser_service.lm2`
as old road. The lead corrected it on 21 December: the parser in a Thread of its own is the author's design
(`kernel/parser_service.lm2:3`, «design/stage-2-parser/PARSER-THREAD.md; the author, 8 December»; `executor.lm2:129`,
R0 starts it for `sys\fromLmx`; the author, 18 December: «парсеров может быть много запущено одновременно»). The
file stays and goes onto the Reader. The `translation_*` shells and `fields.lm2` left as written. So in table 3 of
section 6 `Deliver\arena_postman_letter_destination_donor\send` keeps a caller, `parser_service.lm2:88`.
The trace of what leaves with P0 is in [FILE-TO-COMPONENT](FILE-TO-COMPONENT-20261221.md).
