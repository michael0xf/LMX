# The 105 modules of kernel-3 by component (fable_pc, 18 December 2026)

Ordered by Opus. A table only; nothing is moved before the generations are equal. The components are the thirteen
rows of `docs/spec/CORE.md:140-154` ("A component is one folder of `src/kernel/`", `CORE.md:132`).

**How it was made.** The component of a module is my decision from its head comment and its imports, as Haiku's
table gives them (`dev/k3-actors/haiku/MODULES-20261218.md`), set against the row of the component in CORE. I did not
read the 105 files for it. A note stands where the choice is doubtful, with the sentence or the import that decides
it; a plain row has none. Lines are Haiku's count.

**The column "reached".** The number of methods of the module that the one program running the chain today
reaches: `FlatDriver\arena_to_int\unit` of `tests/flat_driver.lm2`, 1 275 methods in 69 modules, of which 64 are of
`kernel/` (Haiku's census, `dev/k3-actors/haiku/CENSUS-FLAT-CHAIN-20261218.md`, section 6). It stands in for the
tool's program, which does not exist yet. **«not in the first build»** marks a module that it does not reach.

## arena

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `arena` | 517 | 27 |  |
| `checkpoint` | 77 | **not in the first build** | "mark and revert" is in the row of `arena` |
| `ownership` | 160 | 8 | "attachment of a donor arena" is in the row of `arena` |
| `tables` | 109 | 1 | the service tables of an arena; `names` and `calls` both import it, so it stands before `names` |

4 modules, 863 lines; reached: 3 modules, 36 methods.

## types

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `conversion_index` | 179 | 7 | "the conversion table" is in the row of `types` |
| `conversion_table` | 215 | 9 |  |
| `frame_types` | 58 | **not in the first build** | doubtful: a local description made for one call ("local Structure requirements" in the row of `types`); its user is the frame of a call, so `binding` is the other candidate |
| `types` | 1600 | 77 |  |

4 modules, 2052 lines; reached: 3 modules, 93 methods.

## records

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `array_commit` | 79 | **not in the first build** | doubtful: Array storage, but its one use is the dynamic evaluation of `actual_attempt` (`interpreter`) |
| `array_snapshot` | 98 | **not in the first build** | doubtful, as `array_commit` |
| `arrays` | 303 | 5 | "storage of Structures and Arrays, fixed and dynamic allocation, resize" |
| `record_words` | 28 | 1 |  |
| `records` | 222 | 9 |  |
| `runtime_records` | 77 | 8 |  |

6 modules, 807 lines; reached: 4 modules, 23 methods.

## names

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `names` | 581 | 31 |  |

1 modules, 581 lines; reached: 1 modules, 31 methods.

## parser

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `fields` | 1448 | **not in the first build** | the old P0's field reader; goes with it |
| `literal` | 783 | 28 | "literals" are in the row of `parser` |
| `numbers` | 50 | 2 |  |
| `operations` | 532 | 31 | the table of signs that the one-pass parser reads by |
| `parser` | 1773 | 8 | the old P0; goes when the one-pass parser has replaced it |
| `parser_service` | 225 | 4 | the parser as a Thread; it imports `thread` modules, and the order of the table is "not a strict order of dependencies" (`CORE.md:133`) |
| `reader` | 1673 | 57 | the one-pass parser |
| `scan` | 1603 | 27 |  |
| `square_parts` | 111 | 4 |  |
| `text` | 76 | 8 |  |

10 modules, 8274 lines; reached: 9 modules, 169 methods.

## graph

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `admission` | 596 | 30 | doubtful: its head comment says "The translator's admission", but `builder`, `fold`, `literal` and `printer` import it, and the row of `graph` says the builder "records primitive values" |
| `builder` | 859 | 23 |  |
| `fold` | 755 | 20 | "The builder uses the common grouper to fold known built-in expressions" |
| `graph` | 70 | 2 |  |
| `graph_transfer` | 448 | 1 | doubtful: the copy of a graph into another arena; its users are `child`, `message` and `reparent`, so `thread` is the other candidate |
| `printer` | 1300 | 51 | "`sys.toLmx` and `sys.fromLmx`" are in the row of `graph` |
| `syntax_graph` | 89 | **not in the first build** | "the constructors shared with the generated loader" |
| `sys` | 25 | 1 | the operators `fromLmx` and `toLmx` |

8 modules, 4142 lines; reached: 7 modules, 128 methods.

## expression

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `expression` | 1501 | 45 | the old grouper; goes with the old path |
| `operand` | 104 | 6 | "operator shapes and priorities" |
| `operator_registry` | 268 | 8 |  |
| `static` | 873 | 38 | doubtful: its head says "The integers that a translator knows before the program runs", but `fold` (`graph`) imports it |

4 modules, 2746 lines; reached: 4 modules, 97 methods.

## binding

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `binding` | 4817 | 156 | the old Binding; a bridge until the walk binds calls |
| `binding_control` | 82 | 2 |  |
| `modifiers` | 65 | **not in the first build** | "The binder's walk supplies one ordinary association head per modifier" |

3 modules, 4964 lines; reached: 2 modules, 158 methods.

## translator

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `calls` | 74 | **not in the first build** | "native descriptors and their table" |
| `extent` | 300 | 8 | doubtful: old path (stage 3, P4), imports `Binding` and `Expression`; `builder` calls it three times, which the actor map lists as a place to cut |
| `lower` | 2087 | 7 | old lowering; goes with the old path |
| `lower_call` | 997 | **not in the first build** | old lowering |
| `lower_callback` | 55 | **not in the first build** | old lowering |
| `lower_control` | 39 | **not in the first build** | old lowering |
| `lower_ref` | 1757 | **not in the first build** | old lowering |
| `lower_synth` | 267 | 1 | old lowering |
| `lower_text` | 164 | 8 | the text buffer `LowerOut`; the walk's writer uses it too |
| `lower_unit` | 761 | **not in the first build** | old lowering (`LowerPlan`) |
| `lowered` | 77 | **not in the first build** | the library that lowered code calls |
| `translation` | 179 | **not in the first build** |  |
| `translation_map` | 212 | **not in the first build** |  |
| `translation_packet` | 135 | **not in the first build** |  |
| `translation_result` | 72 | **not in the first build** |  |
| `translation_service` | 281 | **not in the first build** | the translator as a Thread |
| `translation_worker` | 145 | **not in the first build** |  |
| `typing` | 1334 | 21 | old path (stage 3, P4); goes with it |
| `walk` | 2315 | 101 | the one walk that writes a method (`CORE.md:829`) |

19 modules, 11251 lines; reached: 6 modules, 146 methods.

## l1

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `l1_callee` | 66 | 6 |  |
| `l1_cname` | 129 | 9 |  |
| `l1_emit_decl` | 758 | 45 |  |
| `l1_emit_expr` | 1367 | 59 |  |
| `l1_emit_fn` | 594 | 26 |  |
| `l1_emit_header` | 371 | 22 |  |
| `l1_emit_stmt` | 963 | 48 |  |
| `l1_graph` | 245 | 15 |  |
| `l1_headers` | 952 | 28 |  |
| `l1_path` | 90 | 3 |  |
| `l1_platform` | 129 | **not in the first build** |  |
| `l1_state` | 326 | 4 |  |
| `l1_text` | 306 | 4 |  |
| `l1_unit` | 117 | 3 |  |

14 modules, 6413 lines; reached: 13 modules, 272 methods.

## cdoor

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `callback` | 115 | **not in the first build** | doubtful: the LMX side of `sys.c\callback`; its packet lives in a Thread's arena, so `thread` is the other candidate |
| `cdoor_records` | 16 | **not in the first build** |  |
| `l1_receivers` | 348 | 14 | "the receivers that print C declarations"; named `l1_` because the L1 writer calls them |
| `layout` | 1117 | in the first build as declarations: it holds records, not methods, and the modules import it (`import: @layout`) | doubtful: the records of the kernel's own layouts (`KernelLmx`, `ThreadFields`, …), which every component imports; `cdoor` by "The facts of the C interface are records written in LMX" (`CORE.md:210`) |
| `thread_tls` | 5 | declarations only (three `sys.c\tls` variables, no method); whether the tool's program needs them I have not traced | doubtful: five lines, the `sys.c\tls` record of the current Thread; `thread` is the other candidate |

5 modules, 1601 lines; reached: 1 modules, 14 methods.

## interpreter

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `actual_attempt` | 210 | **not in the first build** | "one dynamic evaluation of one occurrence" |

1 modules, 210 lines; reached: 0 modules, 0 methods.

## thread

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `child` | 208 | **not in the first build** |  |
| `collection` | 653 | **not in the first build** |  |
| `deliver` | 261 | 3 |  |
| `execution_roots` | 46 | **not in the first build** | "roots" |
| `executor` | 424 | not reached today; the stub's `main` takes its smallest part ([design](BUILD-TOOL-20261218.md), (a)) | "the start of R0 under the stub" |
| `executor_mail` | 291 | not reached today; the stub's `main` uses its payload of the launch values | |
| `manager` | 199 | **not in the first build** |  |
| `manager_running` | 96 | **not in the first build** |  |
| `message` | 177 | 7 |  |
| `orphan` | 222 | **not in the first build** |  |
| `post` | 828 | 17 |  |
| `process_deadline` | 98 | **not in the first build** |  |
| `reparent` | 482 | **not in the first build** |  |
| `retention` | 282 | 3 | collection roots |
| `running_lane` | 73 | **not in the first build** |  |
| `running_work` | 319 | **not in the first build** |  |
| `schedule` | 68 | 1 |  |
| `service` | 322 | **not in the first build** |  |
| `settle` | 202 | **not in the first build** |  |
| `thread` | 847 | 7 |  |
| `thread_mail` | 155 | 1 |  |
| `turn` | 71 | **not in the first build** |  |

22 modules, 6324 lines; reached: 7 modules, 39 methods.

## No row of the table holds it (silent)

| Module | Lines | Reached | Note |
| --- | ---: | --- | --- |
| `clock` | 57 | 2 | **silent**, with `platform`; its users are the schedule and the limits of a Thread, so proposed `thread` |
| `counts` | 38 | 1 | **silent**, with `memory`: the counters that `Memory` counts; proposed `arena` |
| `memory` | 194 | 26 | **silent**: the kernel's own wrappers of C doors (allocation, atomics) are in no row; proposed `arena`, which is its first user ("allocation plumbing", `CORE.md:176`) |
| `platform` | 238 | 11 | **silent**: wrappers of the C library and of the OS (files, streams, sleep); proposed `cdoor`, doubtful because that row holds records and receivers, not wrappers |

4 modules, 527 lines; reached: 4 modules, 40 methods.

## Totals

| Component | Modules | Lines | Reached modules | Reached methods |
| --- | ---: | ---: | ---: | ---: |
| arena | 4 | 863 | 3 | 36 |
| types | 4 | 2052 | 3 | 93 |
| records | 6 | 807 | 4 | 23 |
| names | 1 | 581 | 1 | 31 |
| parser | 10 | 8274 | 9 | 169 |
| graph | 8 | 4142 | 7 | 128 |
| expression | 4 | 2746 | 4 | 97 |
| binding | 3 | 4964 | 2 | 158 |
| translator | 19 | 11251 | 6 | 146 |
| l1 | 14 | 6413 | 13 | 272 |
| cdoor | 5 | 1601 | 1 | 14 |
| interpreter | 1 | 210 | 0 | 0 |
| thread | 22 | 6324 | 7 | 39 |
| no row (silent) | 4 | 527 | 4 | 40 |
| **all** | 105 | 50755 | 64 | 1246 |

## Reached today, leaving before generation 1

These are in the reach of today's driver, and the lead's decisions of 18 December take them out of the tool's
program.

| Modules | Reached methods | Why they leave |
| --- | ---: | --- |
| `parser`, `parser_service`, `sys`, `post`, `deliver`, `schedule` | 8 + 4 + 1 + 17 + 3 + 1 | The L1 text is read by the one parser in the same Thread, not by `sys.fromLmx` through the parser service (one Thread, `CORE.md:154`). Whether each of the six is reached only through that call I have not traced. |
| `binding`, `binding_control`, `expression`, `typing`, `extent`, `lower`, `lower_synth` | 156 + 2 + 45 + 21 + 8 + 7 + 1 | The old path, kept as a bridge for the calls of the L1 unit; its removal is a step before generation 1 and a condition of "one clean graph". `extent` is also called by `builder`. |

## What the table shows

- **Four modules fit no row:** `memory`, `counts`, `platform`, `clock`, the kernel's own wrappers of C doors and of
  the operating system. The lead decides their folder; my proposals are in the notes.
- **Eleven doubtful rows**, each with its note: `frame_types`, `array_commit`, `array_snapshot`, `admission`,
  `graph_transfer`, `static`, `extent`, `layout`, `callback`, `thread_tls`, `parser_service`.
- **The names of files do not follow the components.** `l1_receivers` is `cdoor`; `lower_text` is used by the new
  writer though its name is of the old lowering; `parser` is the old P0 and `reader` is the parser.
- **41 modules are not reached today.** Most are of `thread` (15 of 22: mail between Threads, scheduling, children,
  collection, which `CORE.md:154` puts after the first build) and of `translator` (13 of 19: the old lowering's
  parts and the translation as a Thread).
