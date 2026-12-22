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

## The second judgement (22 December, main f4e597d37; asked by the lead)

**What I looked at.** The tree at f4e597d37, the one page of the daily cycle that is in git
(`dev/daily/2026-12-22.md`, commit adcaf3e44 of 04:00), and the messages of the kernel commits after it. **I ran
nothing.** A fact that only a commit message carries is marked «message»; the page of tonight will be its receipt.

| # | Condition | Signed | In one line |
| --- | --- | --- | --- |
| 1 | The form gate is zero | **No** | the only page is red; `src/` is older than the mends; tests have findings |
| 2 | Generations 2 and 3 equal | **Yes** | the page: «the generations are equal» |
| 3 | The five conditions | **Yes, the same reservation** | the former parser's sources still stand in the kernel |
| 4 | The base self-checks | **Yes** | eight of eight: `stable` is in `tests/physical.lm2` and in the page's commit |
| 5 | Tests from rules, in current forms | **No** | 21 + 14 not compared; one random mismatch; three expectations of `REFUSED 99`; one test on the former parser |
| 6 | Call semantics in generations 1 and 2 | **Yes** | the three cases are named; four call cases PASS under product 1 and product 2 on one page |
| 7 | No check passed over | **Yes, on tonight's page** | five cases of `test:` in the table; two were in the page's commit, three came after it |
| 8 | The seed restores on a clean clone | **Yes** | the page: «the clean clone reproduces the seed, twice» |

Five of eight signed, one more on its receipt. The first build is not accepted yet by 0.7: items 1 and 5.

### 1. The form gate: not signed

What is done: the gate reads all of `src/` (the page: «of 110 test files»), and its row 6 asks depths and tables.
The walk's `state\room := 512U` is now a first size that `grown` doubles (`walk.lm2:294-309`), no limit.

Why not: the only receipt is the page of 04:00, and it is red: «findings 30, wrong 8, refused 5», six findings of
row 6 in kernel files, 13 test files with findings, and eight of the gate's own probes judged wrongly. The mends
came after it (2d3f5a326 «four fixed limits are gone»; 4ffd0c67f «finds nothing in the kernel's 101 files»,
message). And the item speaks of `src/`: «No file of `src/`». `src/` was laid at 03:51 from kernel 6c1449b40, before
those mends, so the files of `src/` in git today still hold the limits.

The shortest list:
1. `src/` laid again from the accepted kernel;
2. one page of the gate over that `src/` with 0 findings in the kernel's and the tool's files;
3. the tests: `src/tests` is `src/`, and item 5 asks them «in the current forms only». Each finding in a test file
   is mended in the test, or shown false and mended in the gate; «listed apart» is a list of work, not a pass;
4. the gate's own probes: 0 wrong, and none refused by the Reader with 99 (a probe that is not read proves nothing
   about its row).

### 4. The base self-checks: signed

`stable` (`tests/physical.lm2:240`, called at :510): a record, the storage of an Array and the spelling of a name
keep their addresses and bytes while the arena opens new chunks, and the arena still owns each. It is in the commit
of the page, and `physical` passes there (69 of 71, the one failure `parser_random`).

### 5. Tests from rules: not signed, and what number I would accept

The count (message of bd37c0e31): 1,081 records, 849 equal, 178 refused as expected, 33 not written yet, 21 not
compared, 0 wrong; the stream 104, 23, 8, 14. Since my first judgement 185 «not compared» became 21, every one
moved by a text written from the documents, and the Writer's check names what it only counted
(`tests/printer-known.txt`).

By the words of the item, «every expected result is derived from a rule of the documents, never fitted to a run»:

- **Not compared: only zero.** A record on that list is one the Reader READS and whose graph differs from the text
  beside it. That is a disagreement nobody has judged, and the judgement is what the sentence asks. 21 of the set
  and 14 of the stream. They are few and named: the places of the conditional's refusals, the absent operand (ruled
  today, so they leave), 415, the Mix records, seven imported `invalid_disabled_*`, the stream's commas.
- **Not written yet: need not be zero.** The first build is not the whole language: the bootstrap translates «the
  forms that the first build uses» (`CORE.md` :230), and «After the first build every extension stage is accepted by
  the evidence table» (0.7, its last line). A record of a form outside those is no failed test of the first build,
  on three conditions, each checkable:
  1. its text in the reference is the rule's, so that `99` is never an EXPECTATION and never counted as a pass (the
     count today is told apart; the three records of `reader-own-reference.txt` whose expected text is
     `REFUSED 99 … not written yet` break this and have to carry the rule's graph or its refusal);
  2. every such record stands under a named form with its sentence (READER-FORMS, the V and R lists), so that the
     number is a list of forms and not a count;
  3. no file of `src/` uses such a form, which the self-build shows by reading `src/`.
  With those, 33 and 8 are acceptable and so is any number; without the second, no number is.
- **`parser_random`: zero.** Its sources are of forms the Reader claims to read; one mismatch is a fault (fifth has
  it), and the daily cycle is red by it.
- **The former parser.** `tests/p0_colon.lm2` still drives it (`parse_begin`, `parse_append`); `parser_set.lm2` no
  longer does. It leaves with the parser, which waits for the author's answer on a source read in portions.
- **The current forms.** The gate's findings in 13 test files are this item's too (list of item 1, line 3).

The shortest list: the 35 judged; the three `REFUSED 99` expectations; `parser_random` at 0; the list of «not
written yet» by form; `p0_colon` with the parser's question; the tests clean under the gate.

### 6. Call semantics: signed

The three cases I had not found are named in `tests/places.lm2`: «an uninitialized source filled in the active
frame» (:188), «independent calls» (:194), «the actual parent of a referenced body» (:198), all in the commit of
the page. The page shows `places`, `places_graph`, `places_context` and `running` PASS under product 1 (the tool
compiled from the seed) and product 2, side by side; the script makes the cycle red where one differs
(`daily_wsl.sh:95-105`).

### 7. No check passed over: signed on tonight's page

Five cases in `acceptance_cases.tsv` (:74-78): `test:` in the DATA of a called method refused (15); with an
expression beside its reference refused; a `test` Frame that cannot be told said aloud; a `test:` in a method that
nothing calls is stored data; a group of data named `test` translates. The walk tells the form by a reference among
its own fields (`walk.lm2:311-315`). Two of the five were in the commit of the page and passed there; three came at
04:26, after it. I sign the item when the page that ran all five is in git.

### 3. The reservation, unchanged

`kernel/parser.lm2` and `kernel/source_document.lm2` still stand; `parse_begin` lives only in the second. They are
no part of the product's one parse, and they leave with the author's answer.

## Before the third judgement: the bridge of the callback carrier

Read on 79051d2d2 (src/ and seed/ from 509982b7b); nothing run.

The door words `c.lmx_callback_*` stand in `kernel/platform.lm2` (:214, :217, :257, :258, :261, :324, :325, :331),
`kernel/thread.lm2` (:670) and `tests/callback.lm2` (:184, :191, :233, :238). No C function of these names is in
the product: `seed/linux/lmx.c` holds the words only as two string literals (:29197, :34294). The walk answers for
them by other nodes (`kernel/walk.lm2` :5148-5152 `carrier`, :6007-6011 `routine`). No document has the words.

- **Item 5: open on `tests/callback.lm2`.** The door `c.name(args)` names the C name; this name does not exist,
  and the test passes only because the translator rewrites it. The expected result is not derived from a rule of
  the documents. The four lines become the paths of the methods of Callback.
- **Item 3: the reservation extends.** The letter of the fourth condition holds. Nine nodes of the kernel's graph
  name a C function the program does not have. It lifts when the kernel lines are LMX calls, the two branches of
  the walk are gone and generations 2 and 3 are equal again.
- **Item 1: not touched** (D, mine: a compare of a spelling is not a row of name codes of the ban list).

With it leave `sys.c\callback(entry payload)` (three kernel lines; the walk finds its arena by the spelled name
`arena`, `walk.lm2` :5126), the line of L2_L3_CODING_INSTRUCTION 0.9 that lists the form, and the comment at
`walk.lm2` :5122.

The page I judge is the one of the tree after the removal.

## Read ahead of the rehearsal (534ef9179, nothing run)

Three more things keep item 5 open; items 1 and 7 are not touched by them.

1. `tests/reader-own-reference.txt`, record `index_after_a_counted_step_is_not_written_yet` (`a\(i)b[0]`): the
   expected text is `REFUSED 99 …`, the Reader's answer. The rule's text is the path of `a` and the composite
   step of `(i)` and the Frame `b[` with `0`. It is the only record of the three references that names 99.
2. Three rows of `tests/not-written.lm2` say that no sentence of the grammar was found. The sentences:
   `html/LMX_grammar.en.md` :240 (a closing quote is followed by a field boundary) with the EBNF :1442-1445
   (a quoted head), :150 and :148 (the bytes of a name), `docs/spec/OPERATOR_DEPTH.en.md` :65. By them part of
   each row is a refusal by rule and no form to write.
3. The translator's three rows of `refused:15` for a form not written (`type_word_input`, `shape_local`,
   `pointer_other`): named on the page apart from the refusals by rule, the head of each test saying what the
   rule gives.

Accepted as read: the 15 rows of `tests/form-gate-judged.tsv`; the three `refused_no_*` tests
(`html/LMX_semantics.en.md` :636); the five `test` rows of the acceptance table.

For the page: the three of the author's 124 examples that are not read, by name.

## The rehearsal's page (27efc9e53, on 79051d2d2; read only)

No new open item. Four lines the page of the signature needs:

1. Item 5 is not on the page: the lines of `parser_set`, `parser_stream`, `reader_check`, `parser_random` and the
   translator's three tests of a form not written yet. «96 of 97 PASS» says only that the cases exited 0.
2. `tools/lmx_dev/form_gate_wsl.sh` :126-128 with :213-214: a file of `src/` that the Reader refuses leaves the
   gate green. Today both refusals are samples of the battery (`char@:`, row 2), so item 1 is not open by it;
   the refusal of a file that must be clean is to be red.
3. Two C texts of equal length (2004208 bytes) and different hashes for one kernel: generation 2 of the flat tree
   (45d55b7b2301a25b) and the layout of `src/` (f8268267c2dfec59, the seed). The page says what differs.
4. «1 not applicable» and «1 entries differ» are named.

A bracket glued behind a closing quote is valid (Opus's ruling, agreed: `html/LMX_grammar.en.md` :1398-1404,
:501); :240 refuses a glued word and a glued quote.

## Read ahead on the judged tree aea8493ad (kernel ce995472a; read only, the page is not there yet)

- The bridge is out: no `lmx_callback` and no `sys.c\callback` in `kernel/`, `tests/`, `src/`, the seed or the
  instruction; `tests/callback.lm2` calls the methods of Callback by their paths.
- No reference names `REFUSED 99` (the eleven files, in `tests/` and in `src/tests/`).
- `kernel/parser.lm2` and `tests/p0_colon.lm2` have left. `kernel/source_document.lm2` stays: it is the document
  the Reader fills (24 uses in `reader.lm2`), no file of the former parser. The reservation of item 3 has nothing
  left to stand on, once the page shows the generations equal.
- `tests/doc_examples.lm2` exits 2 where a page is absent; `tools/lmx_dev/form_gate_wsl.sh` is red on a source it
  cannot read (`unread`) and names a refused sample as proving nothing (`unproved`).
- `tests/not-written.lm2` has eight rows, each with its sentence.

## Prepared, to send after the judgement: does the compilation of L2 owe the refusal of `take\go("text")` into `x :int`

Yes, as far as it is the choice of a conversion that the translator must make to write the call.
`html/LMX_semantics.en.md` :229 «To convert a primitive, a method uses a permitted route from its actor's
conversion table. Without such a route, the conversion is rejected. An argument is converted to the input type
before the body executes» and :1712 «A statically known incompatibility in a call's data is diagnosed when that
call is compiled». The row :1429 «Compiled L2 | No subsequent automatic `satisfies` call» and :1434 «Native L2
checks nothing automatically» speak of the code that runs. The table decides, not a list of refusals: the
translator asks it for the route from the actual's TYPE to the input's TYPE; where the answer is known when the
call is compiled and there is none, the call is refused. Nothing more is owed by L2: no `satisfies` of used
fields, no check of a value.

## The cycle on aea8493ad was not green (page dev/k3-work/opus/daily-aea8493ad-not-green.md, 0b4387cf2)

Red by one thing: the gate found a ceiling (row 6) in `tests/parser_random.lm2`, a table of 64 forms. All the
lines I asked for are on the page: `reader_check` by reference (set 1081: 881 equal, 193 refused as expected,
7 not written yet, 0 not compared, 0 wrong; stream 149: 121 / 27 / 1 / 0 / 0; own 270: 224 / 46 / 0 / 0 / 0),
`parser_random` (17 families, 0 mismatches), `doc_examples` 124 of 124, the site 461 of 461, the three tests of
exit 15 by name, executor_watchdog by name, the two C texts (75 lines, the order of the files).

For the same commit:
1. The eight records still not written (562, 416, 425, 267, stream 70, 558, 765, 768) hold the rule's text;
   then they may stay «not written yet» on the judged page.
2. `parser_random`: «3» of code 99 against «4» of the form «an @ glued on both sides»; that form is a refusal
   by rule (R7), so the generator expects it or does not draw it.
3. «a Mix mark outside a string, printer gives no text … 28» gets its reason (Mix is a superstructure).

765 `x: x@y` = `REFUSED 18 1:6`; 768 `a\@b` refused at 1:3 with the code of `a\ b`. Helper's tree of 562: lines 2
and 3 are one field each, the root has 10 fields.

## The third judgement (22 December; the page 4e68cc29f, the cycle on ae42a2587)

**What I looked at.** The page `dev/daily/2026-12-22.md` of commit 4e68cc29f (the whole daily cycle on
ae42a2587, in one go, GREEN) and the tree of ae42a2587 itself, read by `git show`. **I ran nothing**: the page is
the receipt of the runs, and what I say of the tree I read in it. `docs/spec/CORE.md` 0.7 is the team's contract,
not the author's text.

| # | Condition | Signed | What proves it |
| --- | --- | --- | --- |
| 1 | The form gate is zero | **Yes** | the page: «clean 253, not read 0, … wrong 0, crashed 0; of 142 test files, 0 with findings» |
| 2 | Generations 2 and 3 equal | **Yes** | the page: «the generations are equal», C of generation 2 9763799b7d2f63d0, 2010569 bytes |
| 3 | The five conditions | **Yes, the reservation is lifted** | the former parser and the bridge are out of the tree; the generations are equal after it |
| 4 | The base self-checks | **Yes** | `physical` is among the 100 that pass |
| 5 | Tests from rules, in current forms | **Yes** | 0 not compared, 0 wrong in the four tables; the eight records not written hold the rule's text |
| 6 | Call semantics in generations 1 and 2 | **Yes** | the page's table: four call cases PASS under product 1 and product 2 |
| 7 | No check passed over | **Yes** | the five `test` cases are in the table of the judged commit, all of it ran: 100 of 101, the one named |
| 8 | The seed restores on a clean clone | **Yes** | the page: «the clean clone reproduces the seed, twice»; the seed is 430e083a1d520051 |

**All eight are signed. By 0.7 the first build is accepted, on commit ae42a2587.**

### 1. The form gate

The page's line, and with it: `src/` of the commit equals the layout of its sources («0 entries differ», README
apart), so the gate read the files that are in git. The 30 findings are the battery's samples that must fire
(«wrong 0»). The 15 judged places of `tests/form-gate-judged.tsv` I read row by row and accept: each reason is a
property of the thing (the roles of one operation, the layout of one record, the bound of a generated input). A
source the gate cannot read is red (`tools/lmx_dev/form_gate_wsl.sh` :214, `unread`).

### 3. The five conditions

`kernel/parser.lm2` and `tests/p0_colon.lm2` are not in the tree; `kernel/source_document.lm2` is the document the
Reader fills. No `lmx_callback` and no `sys.c\callback` in `kernel/`, `tests/`, `src/`, the seed or
`docs/spec/L2_L3_CODING_INSTRUCTION.md`: every node of the kernel's graph names what the program has. Nothing of
my reservation is left.

### 5. Tests from rules

- `reader_check`: set 1081 (881 equal, 193 refused as expected, 7 not written yet), stream 149 (121, 27, 1), own
  270 (224, 46, 0), own numbers 139 (139); in all four 0 not compared and 0 wrong.
- The eight not written yet, by form on the page. I read the text each holds in the references of ae42a2587:
  267 `REFUSED 34 6:3`; 416, 425 and 562 the graphs of READER-FORMS section 11 (562 with 10 fields); 558 the Frame
  `\`; 765 `REFUSED 18 1:6`; 768 `REFUSED 207 1:2`; the stream's `dot_words` the graph with `.` of `(2)` and `b..`.
  Each is the rule's text; none is the Reader's answer. No reference names `REFUSED 99` (searched, all eleven).
- `tests/not-written.lm2`: eight rows, each with its sentence; no file of `src/` uses such a form («not read 0»).
- `parser_random`: 17 families, 0 mismatches; its three classes counted apart each carry their reason on the line
  (refused as expected; code 99, 3 of one listed form; the Mix boundary, the author's of 20 December).
- `doc_examples`: 124 of the author's 124 blocks accepted; the site: 461 of 461.
- The translator's three tests of a form not written (`type_word_input`, `shape_local`, `pointer_other`) are named
  on the page, and the head of each says what the rule gives, with its sentence.

### Reservations (none of them an item of 0.7)

1. **Windows.** The thread entry `Callback\thread_entry_to_ulong\win32` (`kernel/platform.lm2` :258) is written
   and no run proves it: the cycle is WSL's. 0.7 asks the generations on WSL Ubuntu; a short check build on
   Windows with the `callback` case is owed by the rule of the short Windows builds.
2. **Row 2 of the gate** stands on one sample, `row2_type_forms_read`; the two with `char@:` prove nothing until
   the Reader reads that form (the page says so). A file of `src/` with it would be «not read» and red.
3. **`executor_watchdog`** is not applicable under TinyCC (it needs `--wrap` of GNU ld), so no case exercises the
   watchdog of the executor. It is named on the page; the case is owed in a form TinyCC builds.
4. **Two orders of the files**, the flat tree's and `src/`'s, give two C texts that differ in 75 lines. Both are
   fixed points and the seed is `src/`'s. It ends when the flat tree is moved into `src/` in one commit.

### Only for after it

- The eight forms not written by the Reader and the three by the translator: the next stage, by the evidence
  table (0.7, its last line).
- A bare `@Word` behind a declaration's colon as the Frame `@` (READER-FORMS section 10): five records.
- ONE-WRITER (`ONE-WRITER-20261222.md`).
- The builder's record for `link :@Model 0` and the refusal of a call with no conversion route
  (`WALK-NOTES-20261222.md` section 14).

## After the judgement: Coder's design of a Windows target (dev/k3-work/coder/WINDOWS-TARGET-DESIGN-20261222.md)

Not approved as a target chosen at translation. The author's words give one C text: `html/introduction.en.md` :27
(«a compact, automatically generated C99 snapshot of the core: it is compiled on the target system») and
`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md` :6, :28 («кроссплатформенного генерируемого Си-отпечатка
ядра», «тот же самый генерированный L2->L1->Си который просто перенесли между платформами»). **D**: an `os:` block
is printed as preprocessor branches of C, every branch translated; the generated C does so already for the
thread-local places (`seed/linux/lmx.c` :1147-1206). No fifth launch value, no `state\target`, no `seed/<target>/`.
`lmx.build` beside the product stays for the libraries, every platform's row in it; no row names a compiler.
`sizeof(long double)` 8 against 16 on the archive's Windows build: no size stands as a number where C's `sizeof`
can say it.
