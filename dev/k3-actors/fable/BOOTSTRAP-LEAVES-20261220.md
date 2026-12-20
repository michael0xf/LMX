# The Python bootstrap leaves: the design of the last step of stage 3 (fable_pc, 20 December 2026)

Ordered by Opus. Paper only: I ran nothing and I edited no code. **D** marks a derivation of mine, **for the lead** a
point to decide, **owed** a list that a helper is making. Sentences are quoted from the files I opened myself.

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

What differs between the two texts: the branch of `os:` — read by me, the lines above. The width of types — **owed**
(coder): whether the tool writes any number or C type that it computed from a width (a folded `sizeof`, an offset, the
TYPE of a literal). If the C compiler decides every width, the two texts differ by the `os:` branches only.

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
rule and of `seed/README.md` is rewritten in the same commit. The launch values of the tool are written as in
[GENERATIONS](GENERATIONS-20261219.md), section 1; the exact line is **owed** (coder: the command of 07:29).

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
выражений или записей не держат" (`work_plan.md:5018-5019`). And: "После каждой успешной полной самосборки на WSL
исходники, которые её дали, обновляются в `src/`" (`AGENT_RULES.md:199`), where `src/kernel/` has "one folder per
component of §0.4" (`CORE.md:105`). The tool reads the folder whole, so a second parser that lies in the folder is
a source "that produced" the build and would go to `src/`, where no component holds it. So the order is: the old road
leaves `kernel/`, then the accepted build, the seed and `src/`, then the bootstrap. This also gives every step of the
leaving two producers to check with, the bootstrap and the tool.

**The mixed files are the real work.** The walk is not free of the old road (Sonnet's grep of `kernel/walk.lm2`,
20 December; I read `walk.lm2:853` and the heads of the files, not every call):

| Old file | What the walk still calls | Where it belongs by `CORE.md` 0.4 (D) |
| --- | --- | --- |
| `binding.lm2` (4817 lines) | `Binding\arena_name_to_int\door`, `…\modifier`, `Binding\arena_list_child_to_size_t\position`, `Binding\arena_list_slot_to_size_t\index` | `cdoor` (is a head a door), `modifiers.lm2`, the list helpers of `records` |
| `static.lm2` (873) | `Static\arena_left_right_to_ref_lmx\arithmetic`, `Static\arena_type_to_ref_lmx\promoted` | `types`: "the conversion table, the table of completed directed TYPE pairs" |
| `lower.lm2` (2087), `lower_synth.lm2` | five methods of `Lower`, `LowerSynth\arena_slot_to_int\array` | `translator` |
| `lower_text.lm2` (164) | `LowerOut`, 158 call sites: the sink of the L1 text | `l1`; the whole file stays under a name of the new route |
| `expression.lm2` (1501) | the constants `Expression\kinds`, `\sorts`, `\forms` | `expression`, beside the rows of `operations.lm2` |

`typing.lm2`, `binding_control.lm2`, `fold.lm2` and the other `lower*.lm2` are not called by the walk (the same grep).
Whether another reached file calls them is in coder's list (**owed**).

The lookup of a name and the notes of a refusal are the walk's own (`Walk\state_to_int\find`, `…\note`). `CORE.md` 0.4
says of `binding`: "Both consumers use it." Giving that lookup a group of its own is the interpreter's stage; it is no
condition of the leaving.

**The order, so that every step builds.** One rule: a file leaves in the commit after which no remaining file names
one of its groups, and its tests leave in the same commit. Haiku's table gives the layers (**owed**); by the names and
by Sonnet's grep I expect:

1. The mixed files give up their reached methods (five small moves). The C names change, so each move is checked by
   the full chain: generation 1, 2, 3, the texts of 2 and 3 equal.
2. `translation*.lm2`, the service of the old route, with their tests.
3. The other `lower*.lm2` and `lowered.lm2`; `l1_callee.lm2` and the binding log inside the L1 writers. The writers
   are reached, so this step also takes the full chain.
4. `typing.lm2`, `fold.lm2` if nothing reaches it, `binding_control.lm2`, what is left of `binding.lm2`,
   `static.lm2`, `expression.lm2`.
5. P0 last: `parser.lm2`, `parser_service.lm2` and what serves only them. Two things hold it today. The generated L1
   is still read through the parser service until the switch to the Reader is published. And the syntax checker
   falls back to it: "kernel-3 reader, or P0 where the reader writes no form yet" (`tools/lmx_dev/native_syntax.py:41`).
   So P0 leaves when the Reader reads every form the checker is asked for; the rare forms are in work at Haiku and
   Helper (`work_plan.md:94`).
6. The ready C text of the atomics is step 6 of the plan (`work_plan.md:69`) and is not part of this order.

**The check of a step that removes only unreached files (D):** the C of generation 2 after the step equals the C
before it byte for byte, or differs only in lines the removed files gave themselves (their `include` items:
`kernel/unit.lm2:104`, "items of the files first"). One translation, 35 seconds, and the natives that stay give the
same exits. While the bootstrap lives, each removal also updates `bootstrap-check.json`, `module-ledger.json` and the
mirrors.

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
acceptance line "Самопроверки этапов 1 и 2 проходят на поколении 2" (`work_plan.md:1570`).

## 4. The moment

The bootstrap and the former trees leave after ALL of these, in this order. The first seven are the acceptance
(`CORE.md:245-281`; `work_plan.md:1563-1575`); the eighth is the sentence at the top.

| # | Proof | Runner on main today |
| --- | --- | --- |
| 1 | The old road is out of `kernel/` (section 2); the sources are the components of 0.4 | — (the steps of section 2) |
| 2 | The form gate is zero (`CORE.md:247-248`) | **none**: `lmx-dev/gate/` is the gate of 14 December with a lexer of its own; the gate on the Reader is [the task of 19 December](FORM-GATE-TASK-20261219.md) |
| 3 | Generations 2 and 3 equal byte for byte, on WSL, in two directories (`CORE.md:249-251`) | **no script on main** (searched the tracked names); the run of this morning is coder's |
| 4 | The five conditions by facts (`CORE.md:252-254`) | **none**. One parse can be shown on the C of generation 2: no function of P0 in it (**D**) |
| 5 | The base self-checks and the call semantics, in generations 1 and 2 (`CORE.md:255-258`, `:261-266`) | the natives of [EXPECTED-E4-E6](EXPECTED-E4-E6-20261218.md) by the bootstrap; by generation 2 **none**; two cases of the base were missing on 18 December (`uninit` as a TypeRef alone; stable addresses when the arena grows) |
| 6 | No check is passed over; the empty list is in the recipe; a source that needs an executed check is refused (`CORE.md:267-273`, the list at `:271`) | the empty list: `lmx-dev/kernel-3/recipe.lm2:10`; the negative control: **none found** |
| 7 | Every native that stays is translated by generation 2 with the same exit (section 3) | **none** |
| 8 | The seed restores on a clean clone and writes itself (`CORE.md:237-240`, `:281`); the sources go to `src/` in the commit of the seed (`AGENT_RULES.md:199-200`) | **none**: the script of section 1 |

After 8, one commit removes `lmx-dev/bootstrap/`, the former trees and the old seed, and replaces the commands in the
instructions of the agents ("команды сборки в инструкциях агентов заменяются командами новой линии",
`work_plan.md:1577-1578`). `lmx-dev/old/` stays: it is the archive.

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
