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

## Fault 1, the design: a file is a document, and whose cells are whose is the build's own datum (24 December; asked by Opus; D; nothing run)

**The fact (helper):** tool.lm2:208-226 reads each source once and joins them, a new line between, into one text;
the graph is built from the joined text and no cell knows its file; so catalogue.lm2:29 opens and reads each file
again to tell which node is whose.
**The sentences.** html/LMX_grammar.en.md:1166: «The document end completes short and vertical forms. Open brackets,
quotes, and paired text or comment fences must still be closed»; :671: «If a blank line or the document end comes
first, they remain in the current block»; :623 (a comment runs to «the current document end»). The author,
7 December: no shadow structures, formatting is never kept. The author, 8 December
(LMX_blog/2026-12-08-mix-anchors-in-strings.md), on where a place of the text is kept: «якоря из парсера хранят
буквально номер символа. В дальнейшем тот же потроитель чистого графа просто заведет отдельный L3 Thread с таблицей
адрес-якорь». 15.15.2: «Compilation resolutions, test outcomes, and native artifacts have separate evidence».
**So:**
1. **A file is a document of the grammar, and the join loses its end.** With one joined text a bracket left open
   at the end of one file takes the next file in, and a mark at the end of one file goes to the first item of the
   next; by :1166 and :671 each is settled at the document's end. The tool hands the reader the files one at a
   time; the root of the program is the documents' cells one after another, in the recipe's order.
2. **Then which root cells are whose needs no note in the reader:** it is the number of cells the root has after
   each document, which the tool that called the reader has in its own hands. The rows are a walk of the root's
   cells from one boundary to the next (Opus's walk), and every node inside takes the file of its root cell.
3. **Where that knowledge lies:** in the tool, beside its list of sources, for as long as the build; not in a cell
   and not in the recipe's text. A file is how the text is kept, not a fact of the program: `sys.toLmx` writes one
   text, and the catalogue of a graph built at run has no files at all (15.15.2). It is evidence of the build.
   Finer knowledge (the character at which a node began), if a row ever needs it, is the author's table
   address→anchor in the reader's own Thread, with the names (share 4), never a cell.
4. **The hash of fault 2 comes from the same reading:** the bytes of a file are hashed when they are read, once.
**To be told by helper before writing:** what the tool does today with a file that ends inside an open bracket (a
case of two files); and whether the builder already continues a root from a second text (tests/builder_continue.lm2
suggests it does). The change must leave the kernel's own graph and C the same: no kernel file ends inside a form.

**helper's two facts and design (dev/k3-work/helper/fault1-design/DESIGN.md, 24 December; his runs).** (a) The join
does lose a document's end: with the first file ending inside `return: (` WITHOUT a final line end and the second
file's `7)` indented deeper, the two are READ AS ONE FORM; the first file alone is refused, «unclosed parenthesized
form». And where a file ends with its line end the join's own new line makes a blank line that the file does not
have, and the refusal names that line. (b) The builder continues a root from a second text already
(`Builder\arena_root_bytes_count_refusal\continued`, builder.lm2:133; the acceptance row `builder_continue`), and the
tool uses it for parts and for the program file. So reading file by file is the same entry called for each file;
the fallback is not needed.
**Decided for him (D):** the hash and the length stand in the `S` row, one row a file, with the path LAST as the rest
of the line (`S number hash length path`), not in a second row keyed by the path: one fact of a file in one place.
A row without them is of the old format and is never reported fresh. A refusal names the file's own line. The
numbering restarts at each boundary, so a link to a Structure of another file comes out as today's rows have it;
it is neither invented nor hidden by code of its own, and the count of such links in the kernel goes into his
report. The proof is his check 2: the rows of every kernel file byte for byte as before.

## The second review of 24 December (lmx-dev/review/astra/24-Dec-2026-2/README.md), judged on Opus's three points

Read whole. I ran nothing but a byte count of the two files she names. D, mine, unless quoted.
**1. A body of one expression: taken, and widened.** Her tables (Linux x86-64, GCC; her runs): on the base tool
`total := 7` as the only line under `cycles\iterate:` is ACCEPTED and answers 7; `total := total + item` is refused 15
«name item», the right status for the wrong reason; with sonnet's five modules both are refused 11 by the right words.
So a refusal alone proves nothing. The rows of the slice: `[total := total + item]` → 6; `total := 7` and `(total :=
7)` → refused 11 with the words «the call names an input the method does not have total» compared; `total := total +
item` → the same refusal by the name `total` (the book 7.6.2: «Checks that need no argument evaluation run first»);
the `each` control with an answer other than 15 (a program's 15 and the translator's status 15 are two stages); and
her second complaint of L1Unit about `cast` after the refusal is to be explained. Sent to sonnet.
**2. The generator: taken as a rule.** The books are generated from provenance/grammar.json and
provenance/semantics-book.md; today's patches changed html alone and a render took them out. From now a change of the
book is one patch over html and its source, checked by the render giving the html byte for byte. Sent to mac-opus.
Two faults of working files stop tools/check_docs.py, both verified by me by bytes: speed's
memo/kernel-3/kernel/printer.lm2 (990 CRLF and a lone CR) and helper's rows-21/rows-21.tsv line 12 (the byte 7 where
`\a` stood). Sent to both; helper is to look at the script, which would also turn `\t` and `\n` of a path.
**3. SLJIT.** One owner of native entries in the running Thread's arena: taken (this page's and the SLJIT page's
decision). The case 973 and «no retry by the interpreter after an entry into machine code»: taken. **A mark for a
body changed at the same address: none**, by the book in words, html/LMX_semantics.en.md:3208: «Edits do not
automatically clear native entries. Explicit compilation prepares the update; successful compilation followed by
`endturn` guarantees its next entry … Before that boundary executable-edit timing is unspecified … without hidden
snapshots or rollback.» Her cases (a body changed in place, an import changed) are wanted, pinning only what the
book guarantees: the new code after `sys.compile` and `endturn`.
Her fourth point (the interpreter reads beyond an allocated area in `Records\value\type_of` under AddressSanitizer)
is with mac-opus by Opus's word.
**Correction of point 2 above (the same evening; from mac-opus, checked by me in the code).** The generator
(tools/lmx_dev/doc_render_worker.py:24-47) renders docs/spec/LMX_grammar.*.md and docs/spec/LMX_semantics.*.md from
provenance/; it does not write html/. Astra's «обе книги» are the two documents of docs/spec, which I misread as the
books of html/. So what a render took back were today's changes of docs/spec made in the .md alone. The rule (now in
dev/k3-work/texts/START.md): a change of docs/spec is one patch over the .md, provenance/ and ARCHIVE_MANIFEST.json,
checked by the render byte for byte; a patch of the book of html/ goes apart through html-review/. speed removed its
CRLF file (ab8e0ec9b).
