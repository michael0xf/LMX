# The first build against its eight conditions (fable_pc, 22 December 2026)

Ordered by Opus: `docs/spec/CORE.md` 0.7, «The first build is accepted when all of the following hold», each item
against the facts. Main at 42b7af23c; the seed and `src/` of 5c1b153e7.

**What I looked at, and what I did not.** I read the tree (the seed's C, `src/`, the tests, the acceptance table, the
scripts) and the pages of the daily cycle in the VM (`~/lmx-daily/`, written by `tools/lmx_dev/daily_wsl.sh`), which
are the only receipts of runs; they are outside git. **I ran nothing myself.** The third page (commit cef2b0545,
started 02:25) was still running when I wrote this: it had its first two lines, and its acceptance was not yet
written. Where a fact is someone's message and I saw no receipt, the row says so.

## The verdict in one table

| # | Condition | Would I sign | In one line |
| --- | --- | --- | --- |
| 1 | The form gate is zero | **No** | a fixed depth stands in `src/`; the gate did not run on `src/tests` |
| 2 | Generations 2 and 3 equal | **Yes** | the page of 02:25, and the seed's hash |
| 3 | The five conditions | **Yes, with one reservation** | all five hold for the product; the former parser's sources still lie in `src/` |
| 4 | The base self-checks | **Seven of eight** | no check of «stable addresses when the arena grows» is named |
| 5 | Tests from rules, in current forms | **No** | 185 records not compared; expectations «not written yet»; two tests on the former parser; `parser_random` red |
| 6 | Call semantics in generations 1 and 2 | **Not yet** | the cases exist; three of the listed ones I did not find; one generation's run seen |
| 7 | No check passed over | **In part** | the recipe and the tool: yes; a source that needs an executed check refused: not shown |
| 8 | The seed restores on a clean clone | **Yes** | the page of 02:25 |

So the first build is not accepted by 0.7 as it reads today. Items 2, 3 and 8, the ones the removal of the bootstrap
rests on, hold.

## 1. The form gate is zero: no

«No file of `src/` contains a form or a carrier of the gate list».

- **A fixed limit stands in `src/`.** The list refuses «A fixed limit of a table, a depth or a rank». In
  `src/kernel/translator/walk.lm2:44` the walk sets `state\room := 512U` once; it is compared at 14 places and never
  grows; past it the walk notes `depth`. The gate program's row 6 looks only for an Array TYPE with a numeric extent
  (`src/tests/form_gate.lm2:29-33`), so it cannot see this, and «0 findings» does not cover the row. I did not look
  for others of the kind beyond a search; `kernel/tool` prints a path of «at most sixteen levels» by its own comment.
- **The gate ran over 103 files, and `src/` has 209 `.lm2` files.** The script reads `lmx-dev/kernel-3`: the kernel,
  the tool's program and the recipe (`tools/lmx_dev/form_gate_wsl.sh:3-5`). `src/tests` holds 108 `.lm2` files. No
  sentence exempts the tests, and item 5 asks that they be «written in the current forms only».
- The fact that does stand: «no finding, no refusal» on the 103 files is the message of commit 5c1b153e7. The daily
  cycle does not run the gate, so I saw no receipt of it.

Missing: the room sized from the count; the gate over `src/` itself, tests included; its table kept with the page.

## 2. Generations 2 and 3 are equal: yes

- The page of 22 December 02:25, commit cef2b0545: «the generations are equal (208 s); C of generation 2 sha256
  174ccac4d27ca739, 1910258 bytes». The script builds the second product in `b/3` and the third in `b/4`, two build
  folders with different paths, and compares the C and the text (`generations_wsl.sh`, head).
- The same page: «the clean clone reproduces the seed, twice (115 s)».
- The seed in the tree is the file the commit names: `sha256sum seed/linux/lmx.c` begins 1573846313db, as the
  message of 5c1b153e7 says, 1,910,258 bytes.

A note, no objection: generation 1 of these runs is the tool compiled from the seed, not the Python bootstrap of the
table in 0.6. That is what «it is never an input of generations 2 and 3» asks.

## 3. The five conditions: yes for the product, one reservation

| Condition | The fact |
| --- | --- |
| The parse is one | The seed's C holds one reader: `Reader_arena_source_count` 12 times, and none of `parse_begin`, `parse_append`, `parse_continue`. Every read of a program in the kernel and the tool goes through `Reader\\arena_source_count\\read` (`src/kernel/graph/l1_graph.lm2:101`, `parser_service.lm2:103`) |
| The graph is one and clean | the tool joins every source into one text and reads it once into one root (`src/tool/tool-program.lm2`, «read ONCE into the arena»); the Builder's pass is inside the Reader, so no second graph is made |
| The flat node, the reserve in a table | `struct KernelLmx { parent; length; storage; }`, three fields and no more (`seed/linux/lmx.c:130-134`; `src/kernel/cdoor/layout.lm2:14-17`); the reserve is found in the arena's table (`src/tests/arrays.lm2:66-67`, case `arrays`) |
| The program is the graph and native methods | the same three fields: a node has no native field; the product is one C unit |
| The graph pointer is a local of R0 | `seed/linux/lmx.c:39847-39851`: `l_R0_R0_R0(KernelLmx * thread)` declares `KernelLmx * lm0_graph`, the only assignment to that name in the file, and passes it down; 192 signatures take it as a parameter |

**The reservation.** The SOURCES of the former parser still lie in `src/kernel/parser` (`parser.lm2`, `fields.lm2`,
most of `source_document.lm2`). The product does not hold them, since translation follows calls; two tests do
(`p0_colon`, `parser_set`: the reading in portions). `CORE.md` 0.1 row 4 says «One parser». They leave with the
author's answer on portions; until then the tree has two.

## 4. The base self-checks: seven of eight

| The check | The case and the place |
| --- | --- |
| layout and alignment of a value record | `physical`: `src/tests/physical.lm2:119-123` (the value and the TypeRef word before it), `:47-49` |
| `uninit` of a scalar and of a pointer as a TypeRef alone | `physical`: `:79` (no bytes), `:89-93` (the record takes one word of the chunk), `:50` |
| the instance descriptor of an Array declared without an initializer | `places`: `src/tests/places.lm2:177-183` (`d :[]int`, `f :[2][3]int`) |
| records of different types interleaved in one chunk | `physical`: `:104-118` (an int, a real and a pointer record in one chunk) |
| **stable addresses when the arena grows** | **not found as a check.** It holds only by implication: `base` works in chunks of 512 bytes and `types_arenas` in chunks of 64, and both read earlier records after later ones. One assertion is missing: an address taken, the arena made to take a new chunk, the address and the value compared |
| one TypeRef for equal normalized requirements | `types_arenas`, case 2; `physical:77` |
| rows of the name table | `base`: `src/tests/base.lm2:25-29`; `names`, `names_index`, `name_identity` |
| the reserve of a dynamic Array in its table | `arrays`: `src/tests/arrays.lm2:66-67`, `:104-111` |

That these cases PASS: the pages before the seed show 63 of 66 with `parser_random` and `walk_check` red; the page of
the seed's commit had no acceptance yet when I read it.

## 5. Tests from rules, in the current forms: no

- **185 records are not compared.** `parser_set` reads 1,081 records and says of 185 of them «operations, not
  compared» (`src/tests/reader_check.lm2:109`, `:183`; commit ec9f21b6b: «737 equal, 106 not written yet, 185
  operations NOT COMPARED here, 45 held by the Reader's own check, 8 stream records of the former parser not run»).
  A record that is not compared has no expected result at all.
- **Expectations that say «not written yet».** `src/tests/reader-own-reference.txt` holds 6 records whose expected
  result is `REFUSED 99 … form not written yet`, and `parser_set` counts 106 more as passing by that code. Such an
  expectation is the present state of the Reader, not a rule: the documents give those forms a meaning.
- **Two tests still drive the former parser** (`src/tests/p0_colon.lm2`, `src/tests/parser_set.lm2`: `parse_begin`,
  `parse_append`).
- **`parser_random` is red**, its generator under mend (146 pairs to 4 by helper's count).
- **The expectations moved on 21 and 22 December.** For those I opened, the commit names its sentence: the numerals
  (html semantics :199), `#` (grammar 2.7 and the author's word of 21 December), composite TYPE heads (4.1, 4.2,
  5.3), skipped positions (:410), the square operations (5.7). `walk_check` turned green in 10f37d47f by a change of
  the TEST (it now spells an operation as `sys.toLmx` writes it); I did not judge whether that is the rule or the
  run. `extents` and `parser_output` I did not open record by record.
- **Read afterwards, at the lead's word.** `walk_check` (10f37d47f) moved by rule: one record by the spelling of a
  numeral (html semantics :199), and the test's printing of a group now goes through the Writer, the expectation
  untouched; which change made its two long-known records pass is not named anywhere. `extents` (7d92ea3df) moved by
  rule: an extent that holds a call is known at runtime (html semantics :1942). `parser_output`'s sample `r :@[2]q`
  did NOT: it expects `atom "]q"` inside the Square, the former parser's carrier, cited from records of
  `parser-set-reference.txt`, where nine atoms begin with `]`. No atom can be so named (grammar :148, a bracket
  separates words), and the base is a part of the head (:913).
- A stale line: `src/tests/places.lm2:169-170` says `context:` lives apart «because the bootstrap of the first build
  translates no context: input».

Missing: the 185 compared (helper's oracle); every `REFUSED 99` expectation replaced by the graph of the form or
taken out of the passing count and said; the two tests off the former parser; one list of the expectations moved,
each with its sentence.

## 6. Call semantics in generations 1 and 2: not yet

Found in `src/tests/places.lm2`, case `places`:

| Listed in 0.7 | Where |
| --- | --- |
| a sibling reading a current value through an omitted formal | `:164-168` (`change_example`) |
| a sibling overwriting its own formal with and without explicit supply | `:142-152` (`read(7)`, `write(9)`, `check(n := 1)`) |
| a helper writing a free outer name | `:156-158` (`edit\\set`), `:171-175` |
| recursion using its own input after return | `:153-155` (`n\\shared(5) = 120`) |
| single evaluation | `:159-163`, `:171-175` (`single_eval`, `sibling_tick`) |
| frame versus graph | the case `places_graph` |

Not found by me in `places*.lm2`: «an uninitialized source filled in the active frame», «independent calls», «the
actual parent of a referenced body». They may stand elsewhere (`running`, `flat_calls`); each needs its place named.

**«In generations 1 and 2».** The daily acceptance translates the cases by ONE binary, the product of the
generations (`generations_wsl.sh`: «the acceptance by product 2's binary follows»). The message of 5c1b153e7 speaks
of a second run, by the binary compiled from the seed on the clean tree, 67 of 69; I saw no receipt of it. The item
asks the cases under both, because «Matching generations alone cannot identify a binding error».

Missing: the three cases named; the acceptance of the call cases by both binaries on one page.

## 7. No check of a build is passed over: in part

- The recipe records the empty list: `src/tool/recipe.lm2:13`, `checks:` with no cell. **Holds.**
- The tool refuses a recipe that names an executed check, exit 7 (`src/tool/tool-program.lm2:127-128`, `:640-641`).
  **Holds.**
- The tool calls `sys.compile` for the entry and writes the product from its answer; the operator installs nothing.
  **Holds** (`tool-program.lm2`, «THE PROGRAM COMPILED BY THE OPERATOR»).
- «The first translator refuses a source that needs an executed check; it never skips the check». **Not shown.** I
  found no place in `src/kernel/translator` that knows the form `test`, and no case that gives the tool a called
  method with a `test` and expects a refusal. Until one is shown, a `test` written in the DATA of a called group may
  be passed over in silence, which is the thing the item forbids.

Missing: that one case, with the exit the rule gives.

## 8. The seed restores on a clean clone: yes

The page of 02:25: «the clean clone reproduces the seed, twice (115 s)». `tools/build_from_seed.sh` compiles
`seed/linux/lmx.c`, translates `src/` and compares the product with the seed. Opus writes that he repeated it from an
empty folder; the page is the receipt I saw.

One thing beside it: `seed/linux/` still holds the former line's files next to `lmx.c` (`MANIFEST.tsv`,
`PRODUCTS.tsv`, `base`, `c`, `headers`). They leave with the bootstrap; a clean clone does not need them.

## What I would do with this

1. The removal of the bootstrap does not wait for the whole of 0.7: it rests on items 2, 3 and 8 and on 0.6's
   paragraph on the seed, and those hold.
2. «The first build is accepted» is a sentence of the contract, and by the letter it is not true yet. The shortest
   way there: the walk's room by the count and the gate over `src/tests` (item 1); one assertion (item 4); one case
   with `test` (item 7); the three call cases named and both binaries on a page (item 6). Item 5 is the long one and
   has its owners already.
3. Keep the daily page and the gate's table in git, one file a day. Every «yes» above rests on a page that the next
   cleaning of `~/lmx-daily` removes.
