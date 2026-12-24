# Astra's review of 24 December, judged point by point (fable_pc, 24 December 2026; asked by Opus on the author's word)

The review: `lmx-dev/review/astra/24-Dec-2026/` (ec44a3391). I ran nothing. The runs are helper's
(`dev/k3-work/helper/ASTRA-24DEC-CATALOGUE.md`) and haiku's (`dev/k3-work/haiku/ASTRA-24DEC-TOOL.md`), on main with
OUR tool and TinyCC (Astra used GCC); the search is finder's (`dev/k3-work/finder/ASTRA-24DEC-KNOWN.md`). What is
mine is marked D.

**In short:** everything Astra names as reproducible was reproduced with our tool, but one thing (the second
diagnosis after a right refusal, which is gone on today's main). Two faults are new to us and come first: the
application's catalogue can describe a text that is not the program's, and the tool can answer 0 for C that does not
compile. The rest is known lacks, already in the plan, and work on the package `sqlite`.

## Faults of ours

| # | What Astra found | Reproduced | Why it is a fault | The mend (D) | Owner |
| --- | --- | --- | --- | --- | --- |
| 1 | With `catalogue: "lmx.rows"` the tool opens the program's source a SECOND time for the rows, after the graph is written (tool.lm2:801-806, catalogue.lm2:29, :382). A file changed between the two opens gives rows with a name that is not in the translated program | helper, 5 of 5: 9 nodes against 11, `staleFiles` 0 both times; `strace` shows the two opens | The author, 23 December: «Есть только чистый граф в памяти!!!!!!!!!1 НИКАКИХ ТЕНЕВЫХ И СТАРТОВЫХ ЧАСТЕЙ!!!!!!!!!!!!!!!!!»; Opus's order of the same day: no second parser beside the graph, only walkers of the ready graph. 15.15.2 (html/LMX_semantics.en.md:3156): the catalogue describes «a selected L3Thread», and linked documentation comes «from the retained graph … without another authoritative syntax tree» | The rows are written by a walk of the graph that was read, at the place that has it; the source is not opened again | helper (catalogue.lm2 and the rows) |
| 2 | Old rows imported again after the source changed get today's hash of the file: `staleFiles` 0, `stale` false, the nodes old (catalogue.py:707-711 hashes from the disk at the import; :543-548 compares with that) | helper, 3 of 3 rows | 15.15.2: «A node key is valid only within its authorized owner view and snapshot». A base that calls another text current says of a snapshot what is not so | The tool writes into the rows the hash of the bytes it read; the importer takes the hash from the rows and never from the disk; rows without it are never reported fresh | helper (catalogue.py) |
| 3 | On a change of format the base is made anew BEFORE the transaction of the insert (catalogue.py:108-119): a failed import leaves an empty base | helper, 2 of 2, with an artificial mark of format 2 | 15.15.2: «SQLite replaces the published catalogue atomically. If the database reports an error, readers can still access the previous version». Tolerable for a cache that is rebuilt; a fault from the day the base beside a product is what an agent reads | The new base is built beside the old one and takes its name on success | helper; before the application's base is connected to the MCP, not sooner |
| 4 | The tool answers 0 and the C does not compile: `length(sys.operators)` and `length(sys.noSuchTable)` print `sys.…->length` (walk.lm2 about :14215); an old binding used as a package prints a prototype with a TYPE nobody declared (`SQLITE_OKValueSignature`) | haiku, 3 of 3: tool 0, TinyCC 1 | A name the tool did not resolve must not reach C: the refusal is the tool's, with the name, as for every other form not written yet (exit 15). Astra is right that naming `operators` alone would leave the general fault | Where a path's head or a TYPE is resolved to nothing, the walk refuses by its name before any C is written | coder (walk.lm2) |
| 5 | A refusal row of the acceptance compares only the number (`acceptance_by_tool_wsl.sh` :139-142) | haiku, by reading: 65 rows (38 of 11, 14 of 15, 11 of 16, one of 9, one of 17) | A refusal for another reason passes; we have had that («a silent fallback made 7 of 7 pass», 23 December). No written rule of ours says more than walk.lm2:6-7 (finder) | A refusal row also names the first words of the refusal and its `in Name\method`; the driver compares them | helper for the driver; haiku fills the 65 rows from today's run, each row's owner reads its line |
| 6 | The wrapper `backup` of the package `sqlite` drops the result of the step | Astra: no false success on 3.54.1 (`finish` returns the same code) | 6.5 (:830): «A high-level wrapper … defines ownership, borrow duration, null policy, bounds, element types, mutation, failures, and result». A wrapper that drops a code of the routine it wraps hides a failure | Success of a snapshot is a finished step AND a successful finish; the step's status is kept | mac-opus, in the next cut of the package |
| 7 | `docs/core_catalog/sqlite_catalog/validation/test_import.py` fails: `ModuleNotFoundError: No module named 'lmx_declarations'` (its list of copied inputs is short; `package_notation` is missing too) | helper: exit 1, the same message | A test that cannot start checks nothing | The test's preparation copies what `build_c_catalog.py` imports | haiku |
| 8 | The description of `catalogue_build` in `tools/astra_mcp/tool_registry.py:50` speaks of the bootstrap parser; the backend asks the native kernel | read, not run | A tool's description is what an agent reads | One line | whoever keeps that registry; haiku if it is ours |

## Not reproduced

Yesterday's point 5, the second diagnosis: after the right first reason of `axis` and of `power_no` Astra saw an
error of L1Unit about `cast TYPE`. On today's main (haiku, befda36a8) the third line is the notice «L1Unit prints the
unit as the walk left it, without the methods the walk refused», exit 11; no second error. Closed by itself. A note
from the same runs, for whoever reads logs: the tool's diagnoses go to the standard output, its standard error is
empty.

## Known lacks, already written down (finder, ASTRA-24DEC-KNOWN.md); no new owner

| What Astra met | Where it stands | The book |
| --- | --- | --- |
| The book's `acceleration` (6.2) does not run by ordinary calls: 15 on `nil`, 11 on an input left out | examples' TABLE.md :93, :228 and NEXT.md :22; OPERATOR-BY-TYPE-20261223.md :19, :109; work_plan.md :941 | :609 «an omitted side receives nil and remains unsupplied for required» |
| `sys.operators` is not in the kernel; the 228 variants of `LMX_Fn_Receivers` are read by nothing | OPERATOR-BY-TYPE-20261223.md :19, :89, :100, :144; work_plan.md :327 | :588, :590 |
| `a + b` of two Arrays: 15, «array b» | mac-numbers' test «array_plus_number_is_not_written_yet» | :699 «Ordinary Array expressions reuse scalar operations element by element» |
| A Frame under `independent` (`frame_nogroup`) | examples' TABLE.md :234 | 9.3.3, :1583-1585 |

Astra's second step of the next acceptance (one method carried from the record `operation` and `template` to the
grouping and the call) is the first slice of OPERATOR-BY-TYPE; it keeps its place in the plan.

## For the pages, no fault

- **The package `sqlite` against the catalogue.** All 24 C names the package calls are among the catalogue's 359;
  Astra's `sqlite.tsv` ties 26 places of 22 methods to them. Her proposal agrees with what I answered mac-opus this
  morning (two layers; the raw one takes the catalogue's names; the wrapper says what it hides): for each method of
  the wrapper, which results and parameters it hides, who closes the handle, who owns a text, what a NULL gives
  (:830's own list). For the next cut of the package, with the key `capi_…` as the tie.
- **The 21 questions of the old `runtime_server` project.** None runs on the application's base as written (the SQL
  asks for another schema). Her table of what format 3 can answer is the list of what the catalogue for agents
  still lacks: a computed TYPE apart from the written word, a resolved target apart from a guess, the C name, a
  test's outcome, the tie to a document. It goes to the plan of the agents' door as criteria, in her order: the
  publication and its version first (faults 1 to 3), then callers, callees, impact and the unresolved, where a
  guess is easily given for a proved relation.
- **The public `query_catalogue` cannot choose a product's own base yet.** A lack, with fault 3's timing.
- **One binary, `places_graph`, gave 0, 1, 0, 70, 0** as the neighbouring `.lmx` was changed and restored: the graph
  beside the binary is read at the start, as designed.

## The order I propose (D)

1. Faults 1 and 2 together, before anything else reads the application's base; with both of Astra's probes from
   `replay.py` as cases.
2. Fault 4, with her three programs as cases that expect the tool's refusal.
3. Fault 5, since it decides what every later refusal case proves.
4. Faults 6, 7, 8 as small pieces; fault 3 when the base is to be connected.
