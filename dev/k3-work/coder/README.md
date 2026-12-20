# coder: my folder of the new order (the author, 20 December 2026)

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders; the first
line is the full name of the commit). Every edit goes to `main` at once by `sh tools/k3_share.sh coder "<state>: …"`; the lead merges the
folder into `lmx-dev/kernel-3` by hand, three-way from `BASE`. A run never uses the shared checkout: `sh tools/k3_work.sh run coder
<folder> [--wsl]`; the folder of a run goes when its result is read.

`BASE` = 6f1dd2e2da56663856400a43795ba828a6934fa8 (the lead's word of 17:00: `Lower`'s methods for the walk live in main's
`kernel/walk_text.lm2`, `WalkText`; the byte-equal check of the texts of single records is for `WalkText\arena_slot_to_lmx\item` and Lower's
together). GENERATIONS EQUAL on the tree of main there with the folder as it stood at b97fc1e1f (the C of generations 2 and 3 sha256
d9a31dcb…, the binaries 50515abb…). The tool of that kernel for the fast loop: `/tmp/k3-coder-tools/lmx-gen2-main6f1dd2e2d` in the VM.

State: **WIP**, the share after 7c896d5ce (20 December, the evening). `sys.toLmx` writes the base grammar with the walk apart from the
writer; GENERATIONS EQUAL on 7c896d5ce (the C of generations 2 and 3 sha256 d9a31dcb…, the binaries 50515abb…, the kernel's C byte-equal to
main's); the lead's two words of 17:05 are done (below). The pair, with the Reader's own refusals and the two known refusals of the writer
counted by name and passed over (the lead's Q1): the corpus of reader_check (1508 texts) 951 alike, 0 that differ, 38 known (37 a mark of Mix
outside a string, 1 a name in quotes: case 124), 519 refused by the Reader; 425 cases 383 / 0 / 0 / 42; the one graph of the 117 files of the
kernel alike. **The printer gate reads by the Reader** (`tests/printer.lm2` of this folder) and is green through the Python bootstrap on BASE
+ the folder: the set 654 alike, the stream 73, the squares 55; 37 Mix, 1 name in quotes, 524 refused by the Reader (484 of the set and the
stream, 40 squares; by code at the end of the output), 1 written text that the Reader refuses (`A [+: 1:0; reduce := min] B`, code 99; the
Reader's), 1 source marked refused by the former parser and read. `lower_draft`: exit 0 on BASE alone and with the folder. `tests/pair.lm2`
reads `tests/pair-sources.txt` (113 sources: g01–g17 of the printer test and its 96 squares); its entry `Pair\run` on that file is the next
share, then the full tables here. (The folder first went to main at b166ad77b, whose message is the one of my share of 14:30 by my mistake;
7f7489522 has the same files and the right message.)

## THE ORDER AND THE DECISIONS OF THE AUTHOR (20 December, by the lead)

- «Не надо никакие настройки нигде хранить -- Live Graph сохраняется toLmx и из него же восстанавливается … мы его реализуем
  _в точности как написано_». So: (1) the text beside the C is what `sys.toLmx(@root)` writes; (2) the start of every program is
  `sys.fromLmx(text)`, the Reader and the Builder; no length, no hash, no check in the start; (3) `fromLmx(toLmx(root)) = root` is the
  proof, and what differs is a defect of toLmx: the first ones go to the lead; (4) no settings beside the graph; (5) the binding of
  compiled methods is the next piece.
- «при создании кроссплатформенного генерируемого Си-отпечатка ядра вы имеете полное право написать методы которые печатают Си команды
  для создавния такого графа в памяти без парсинга LMX. … Главное чтобы такой граф был единственным в соответствующем L3 Thread _и потом
  печатался toLmx для полной самосборки из fromLmx_». Then: «ЗАЧЕМ ЭТОМУ ИНСТРУМЕНТУ ПЕЧАТАТЬ СИ ЕСЛИ LMX->L1->СИ ПЕЧАТАЕТ ТРАНСЛЯТОР».
  Nobody prints C or L1 but the translator. So: **the start by fromLmx is held** (its draft is kept in `drafts/`, nothing more is written
  for it); **toLmx with the proof of the pair is my present piece**; the tool that builds a graph in memory without parsing is mine right
  after it, and its shape waits for the page of fable_pc: «надо написать тулзу которая _принимает готовый LMX граф_ … и создает LMX код
  который уже строит точную копию исходного графа -- всё». Its test: the sources read by `sys.fromLmx`, the graph given to the tool, the
  code it made translated and run, the copy compared with the first graph by `alike`.
- «cut toLmx in two from the start: the walk (which cell comes next, its kind, its name, a value met before) and the writer of a form. No
  general framework for it, only that the walk does not print.»
- **The brackets (the lead, 14:35).** «The parser retains every group» (html/LMX_grammar.en.md:1244): a bracket is a node, so toLmx writes
  one exactly where the graph holds a group and nowhere else. Everything else is written plainly, `a * b + c`, and the Reader's own
  priorities give the same Frames back. One case stays, a graph made by a program and not from a text: an operand whose plain spelling
  would be read back as another tree (`+` under `*` with no group). There the cell gets a bracket of one element, which evaluation takes
  off (:723). The question is asked of the one table of the signs (Operations), not of a second list.

## THE PRINTER'S RULE (the lead, 12:35)

`sys.toLmx` writes the base grammar only, in its simplest spelling, by one rule for each kind of cell: an operation of two operands; no
priorities; one operand with its sign adjoined (`@x`, `-x`, `p@`); a path `a\b\c`, an index `a[i]`, a call `f(a, b)`, a conditional by its
one structure; a TYPE where the Reader reads one; a head with a body: `if:` with its condition on the line, any other Structure as `name:`
and its fields below, one by a line; names by the exact-name rule of html «Exact names» (html/LMX_grammar.en.md:164–188); comments as the
Structures they are; literals as spelled; no Mix. A kind of cell without a spelling in the base grammar goes to the lead. THE PROOF is a
TEST in tests/, called by its own program. CARE: the texts of single records that the walk and the old lowerer take from the Printer
(`Lower\arena_slot_to_lmx\item`) stay byte-equal; gates: printer, lower_draft, the generations. No history in the comments of the sources
(the lead, 13:12): a comment says what the code does now.

## The files

| the file | what it holds |
| --- | --- |
| `kernel-3/kernel/graph_walk.lm2` | `GraphWalk`: the walk of a graph on a stack of its own. `GraphWalk\arena_structure\open(arena structure)`; `GraphWalk\walk_to_int\step(walk)` gives the next step: `over`, `begin` (a Structure at `walk\slot`), `leaf` (a cell that is no Structure), `end` (the Structure that closed is `walk\place`), `short` (memory). For a cell: its place, kind (`Printer\arena_place\field`), name, TYPE, value, the number of its address and whether it was met before (`again`). It writes nothing. |
| `kernel-3/kernel/writer.lm2` | `Writer`: the writer of a form on a stack of 16-or-more forms (`WriterForm`). `Writer\arena_structure\text(arena structure)` is what `sys.toLmx` calls; `Writer\arena_structure_to_int\refusal(arena structure @text @place)` gives 0 and the text, or the number of the failure (`Writer\failure`) with the cell it failed on. A composite name and the head of a TYPE are written by the jobs of the old Printer on the page of the writer. |
| `kernel-3/kernel/layout.lm2` | main's file and three records after `PrinterJob`: `GraphWalkState`, `WriterForm`, `WriterState` |
| `kernel-3/kernel/sys.lm2` | `toLmx:` calls the writer |
| `kernel-3/tests/pair.lm2` | the proof: for every text `build/probe/cases/list.txt` names, the graph read by `sys.fromLmx`, the text `toLmx` writes, the graph read from it, and the two compared cell by cell (the TYPE of a cell, its name, a Structure under a Structure). For every text the graph read first is printed on one line (every cell `<kind>name`, a Structure `name{…}`, a group `(…)`, a square `name[…]`, a comment `#text`), then the text written; where the writer fails, the cell in `[[ ]]` (a comment with every byte of its text); where the graphs differ, the cells about the first difference in both graphs and the two cells themselves: the TYPE, its width, the value or the text. Exit 0 where every text that reads is written and read back into an equal graph; 1; 2 no list or no arena; 3 memory short. The second entry, `pair.lm2:Pair\pair`, compares two texts (the two lines of `build/probe/scratch/pair.txt`, or two texts of any number of lines with a line `===` between them): the comparer is checked by pairs meant to differ. One rule of the comparer makes two cells one where their TYPEs differ (the lead, 17:05): a finished primitive and a numeral that still waits, of one name, one value and one TYPE of the numeral's target; the census counts them (`numerals_counted`) and the number is printed after the verdict. |
| `kernel-3/tests/text_probe.lm2` | the oracle of the study: the graph of every text on one line; not a gate |
| `drafts/stub.start-by-fromLmx.lm2` | the start by fromLmx, written 12:10 and held; Sonnet takes the draft over (the lead, 17:20) |
| `notes/graph-program-counts.md` | the count of the cells of the kernel's graph by kind and of the calls a graph built by commands needs (sent to fable_pc) |

Not in this folder any more: `stub.lm2` with the pieces of the Thread (main's now), the probes of the stub, the scratch tests `zc*.lm2`.

## THE PROOF AS IT STANDS

| the batch | texts | alike | differ | refused by the writer | refused by the Reader (passed over) |
| --- | --- | --- | --- | --- | --- |
| `probe/samples.lm2` (i) | 73 | 73 | 0 | 0 | 0 |
| `probe/samples_h.lm2` (h) | 48 | 30 | 0 | 0 | 18 |
| `probe/samples_t.lm2` (t: typed forms, dot paths, composites, squares, returns, methods) | 90 | 79 | 0 | 0 | 11 |
| `probe/samples_k.lm2` (k: the forms of a call and of a head, skips, names with dots and in backticks, TYPE heads with squares, an index glued to an item) | 82 | 72 | 0 | 0 | 10 |
| `probe/samples_m.lm2` (m: a TYPE written as a path) | 6 | 3 | 0 | 0 | 3 |
| `probe/samples_n.lm2` (n: chains of one sign, a chain in an operand, a TYPE path, `#` alone, the fold) | 19 | 19 | 0 | 0 | 0 |
| the 117 files of the kernel of the checkout, each a case of its own | 117 | 117 | 0 | 0 | 0 |
| the one graph: the 117 files of the kernel as one text of 3.13 MB | 1 | 1 | 0 | 0 | 0 |
| the corpus of reader_check (the texts of its four reference files) | 1508 | 932 | 19 cells | 38 | 519 |

The one graph: 8.25 s, 153.7 MiB at the peak, the text written 2816774 bytes in 37066 lines; its census: 5 marks of a string passed over, 1
cell counted by the rule of the comparer. Before the two words: 7.6–8.9 s, 155–159 MiB (two runs), and it differed by the one cell of the
fold. With the writer before the corpus work (a54b6cd7c): 7.44 s, 153.6 MiB, 36577 lines.
The corpus under the same writer: 869 alike, 93 refused by the writer, 54 cells of difference, 519 refused by the Reader.

**The lead's two words (20 December, 17:05) and what was done:**

1. **A Mix mark inside a string** (`Printer\field\string_mark`, kind 8). The Reader makes a Structure named `{` and the number of the
   characters of the token before the mark, after the cell of the literal (reader.lm2:1652–1699). The cells of three files: text.lm2:36 (the
   literal of the signs that end a word, `structure :@char "…[]{}#…"`, holds `{}`), l1_emit_expr.lm2:1344 (`"){0}"`) and l1_receivers.lm2
   (253–290). The lead: «Mix marks inside a string belong to that string and remain in its text» (html/LMX_grammar.en.md 2.8.3): «toLmx writes
   the literal and passes over the marks that follow a string; reading the text makes them again, and the pair holds cell by cell. No literal
   of the kernel changes. Only a mark OUTSIDE a string stays a refusal until the port of Mix.» Done: where a mark begins after a literal,
   the literal is written by `Writer\page_units_count_element\string` (a copy of the printer's writer of a string without its fence
   `"""…"""`, which the Reader refuses with code 99, and without the octal brace: a brace stands as it is), the mark is passed over by
   `GraphWalk\walk\skip` and counted into the `written` of its form; `Writer\state_form_at\pause` passes over the marks at the end of a node;
   `Writer\arena_list_to_int\quiet` passes over the tree of a mark, which is no comment of the form.
2. **A finished primitive and a numeral that still waits.** l1_headers.lm2:871, `23U + 6U + 1U + named_a + …`: the fold of the Reader makes
   the left of the chain a record of TYPE `uint`, 4 bytes, the value 30, named `30U`; written as `30U` it reads back as a literal: TYPE
   `decimal` over `uint`, 4 bytes, the value 30. The lead: «a numeral that still waits as a spelling and a finished primitive count as one
   where the name is one, the value is one and the TYPE of the numeral's target is the TYPE of the primitive; anything else differs. … Count
   such cells and let the test print the number, so that the rule cannot grow unseen. By :179 the Builder could settle such an operand itself
   (your c); that is a later question, put it into your README. For the tool it makes no difference: it copies a cell with its TYPE by a
   constructor, and there `alike` compares without this rule: an exact copy.» Done in the comparer of the test only
   (`Pair\arena_type_value_name_type_value_name_to_int\settled`): the census counts the cells that held by it (`numerals_counted`; the line
   after the verdict, `--- alike; N cell(s) counted by the rule of the numeral that waits`). On the kernel's graph it holds for 1 cell. The
   rule is checked both ways: six pairs meant to differ (the value; the name `30`, `0x1EU`; the TYPE `30L`) are seen, `23U + 6U + 1U + x`
   against `30U + x` is alike by the rule, 1 cell counted. **A later question:** whether the Builder settles such an operand itself
   (html/LMX_semantics.en.md:179).

The samples are in the VM's reach at `C:\Users\mtkra\AppData\Local\Temp\lmx_coder_assemble\probe\` (scratch, not of the repository) until they
go into the corpus of the test. The texts the Reader refuses are its own, and they go to Haiku by the lead's word: batch h holds eighteen
meant negatives (a sign glued on the left only: `x *y`), the rest are «form not written yet»: a TYPE that is not a plain word (`f :int(a int)
1`, `x :int[3] 0`, `x :@[2]int 0`, `y :type(sample) 0`), a TYPE that goes on after its squares in another form (`q :[](3)int 0`, `m :[2 3]int
0`), a TYPE that does not begin with a word (`s :"text" 0`), a quoted text glued to what follows (`` `a b`\c ``, `` `a``b` ``), a bracket
glued to what is no word (`a[1](2)`, `(a + b)(1)`), a dot that no word holds (`a(1).b`), a word glued after a closing bracket
(`Point :: [2]int`).

**What the Reader does, by the pair test (the writer follows it):**

- A call `f(a)` and a head `f: a` are one graph, a frame named `f`; `h: f(a), z` and `h(f(a), z)` too. `f()` is a frame with no cell;
  `f(,)` one skip; `f(,,)` two; `f(,a)` a skip and `a`; `f(a,,b)` `a`, a skip, `b`; a comma at the end adds nothing. The writer writes a
  skip that is the last cell of a call, a group or a square with the comma that makes it: `f(,)`, `f(, ,)`, `a[,]`.
- `h: f:` and a line below is the frame `f` with no cell and a group of the lines.
- A name with dots inside is one atom (`a.b`, `a..b`, `a.5`, `a.` at the end of a word), by the scanner's `inner_dot`; `$sum`, `цена`,
  `file.txt` and a name in backticks are atoms too. The writer refuses a name that is no word and no exact name (`failure 3`), and a word
  that ends with a dot where a sign or `(` is glued after it.
- `x :int 5` is a record; `x :int (a + b)`, `x :@Point 0`, `t :T 0` are declarations (one Structure named by the declared name whose first
  cell is the head of its TYPE with the colon); `p :[2]Point`, `z :[]@int` are declarations whose head of the TYPE is an atom named by a
  Structure of parts (`:`, then squares whose closer holds the word).
- `x[0]@` and `a[1]@` are the frame `var@` over the square; `x++` the frame `var++`.
- An index glued to an item that is no word, `a(1)[2]`, `(m)[i]`, `m[i][j]`, `f(a)[i]`, `(cast: (@char) x\storage)[0]`, is the frame
  `var[]`: its first cell the item, the rest the contents of the bracket (reader.lm2:225–249). The lead (16:05): «`var[]` is no strange
  spelling … a suffix operation as `var@` is. Write it, no refusal. … the Reader makes it outside of the table, and the writer may know
  this one head by name». So the writer knows the head by name: the use is the suffix one, `[` opens before the second cell, the cells of
  the index wait in the bracket, and no row of the table is asked of it.
- A TYPE written as a path, `entry :@Calls\Host`, is a declaration of three atoms: `:@Calls` (the first word of the head), `\` (the mark of
  the path), `Host` (a step; a `\` and a word for every step more). The writer writes the head, then the mark and each step glued to what
  stands before it (reader.lm2:1328–1339; html/LMX_grammar.en.md:867–871: «the path `Lib\T` leads to type `T` … the final step of its type path
  creates no extra field head»). The mark is an atom: a path of names (`a\b`) is a Structure headed by the same sign, and is not one.
- `#` alone is a comment whose text is empty (html/LMX_grammar.en.md 2.7: «`#` followed by a space, a tab or the line end starts a comment»).
  The writer writes it as it is.
- A Mix mark inside a string (`"a{# c}b"`) is a Structure after the cell of the literal: named `{` and the number of the characters of the
  token before the mark, with the tree of the mark. `Printer\arena_value_name\matches` is for numbers only: every string goes through the
  value of the cell.
- A chain of one sign is a tree on the left: `a | b | c` is `|{ |{a b} c }` (the Reader's `ascend`: as tightly, for a left-associative sign).
  Written plainly it reads back the same, in a group too: `x & (a | b | c)`. The writer puts a bracket of one element only where the table
  of the signs says the plain spelling would read back as another tree; a group, a call, a square or a line of its own keeps its own tree, and
  nothing in it climbs to the operation that waits for that form.
- A group under a head comes from brackets and from nothing else (`D: (a, b)`); a head with cells on its line and lines below makes no
  group (`D: a\n    b` ≡ `D{a (b)}`), and a line below a head with no cell on its line joins the head. So the writer keeps the brackets of a
  group under a head, on the line or one by a line inside them.
- Repeated separators keep a skipped position in every written form; a leading separator skips the first (html/LMX_grammar.en.md:410):
  `f(a, ,c)`, `f(, a)`, `x: a, ,b`, a line that holds only `,`, `x := a + ,`. So the writer writes a skip between two separators by nothing
  but the separators, and where no separator follows it (the last cell of a call, a group or a square; a form whose cells stand one by a
  line) by the comma that makes it. An empty head in the lines form gets its comma (`Point: ,`).
- A space after `#` makes a comment; otherwise it is a disabled Structure that keeps the `#` in its name (`#Draft: a b`; grammar 630–634).
  The Reader refuses `#` glued to a bracket (`#(a, b)`, `#block(a, b)`), so the writer puts a disabled Structure on a line of its own, as a
  head, and never as an operand of an operation.
- `:` and `::` are atoms in a square (grammar 1006–1022: `values[1, :, 2]`); the scope `\` of a path is an atom too (grammar 1085).
- A numeral is written by its name: its full text, the radix and the suffix included (`.5`, `12.50`, `2147483648`, `-2147483648`), or the
  canonical spelling of a number obtained by computation (html/LMX_semantics.en.md:195–201: «For a standalone number obtained by computation
  the canonical spelling of the result supplies the name»). The scanner of the Reader decides whether a name is one number
  (`Scan\text_end_index_start_out_end\scan_number_token`), a minus before it included.

**The corpus of reader_check: the 93 and the 54 explained (20 December, 17:45–18:50).** The corpus is the 1508 texts of the four reference
files of reader_check. 519 are refused by the Reader itself, as its reference says (the refusals are Haiku's, not mine; nothing to write).
Of the 93 the writer refused, 55 are written now and read back alike: 36 skips between separators, 8 disabled Structures, 5 colons of a
square, 5 marks of the scope, 1 open literal written by its name. Of the 54 cells of difference, 35 are gone by the same changes (the
brackets of a group under a head, the comma after an empty head, the three numerals above). What remains:

| what remains | cells | where | why |
| --- | --- | --- | --- |
| a Mix mark outside a string | 37 | the writer's failure 27; the cell is the mark `{` (kind 7) after a name or a word | waits for the port of Mix (the lead, 17:05) |
| an atom whose name is no word | 1 | failure 3: `x: "a\{b}c"`; an atom named `"a\{b}c"` and a mark of a string (kind 8) | the base grammar has no spelling for an atom whose name is not a word: to the lead |
| R: a real computed | 15 | corpus 1431, 1432, 1465–1470, 1472, 1474–1479 (`1.5 + 2.5`, `0.1 + 0.2`, `125.0`, `1e21`, `1.25e-7` …) | by the fold of the Reader the cell is `decimal → open16` (16 bytes, exact); its canonical name (`4.0`, `0.3`) read from a text is `decimal → real` (8 bytes) |
| I: an open integer computed | 2 | corpus 1447, 1450 (`1 << 63`, `18446744073709551615 - 1`) | the cell is a record `decimal → open8` with the value; the bare text of its name is a `literal` with no record of the value |
| S: the least long long | 2 | corpus 1444, 1456 (`-9223372036854775807LL - 1`, `9223372036854775807LL + 1LL`) | TYPE `open8`, name `-9223372036854775808LL`; the text of that name reads as a negation, which stays a Structure |

Facts on the 19, by `Pair\pair`: `1 << 63` ≡ `9223372036854775808 + 0` ≡ `9223372036854775807 + 1`; `1.5 + 2.5` ≡ `4.0 + 0.0` ≡ `4.0 * 1.0`;
`0.1 + 0.2` ≡ `0.3 + 0.0`; `4.0L` has the TYPE and the value of the fold's result and another name; `9223372036854775808ULL` has the TYPE and
the value of `1 << 63` and another name. The sentences: html/LMX_semantics.en.md:179 («the graph builder stores all fully determined
primitives in `{type value}` records … When their operands are known and the result is defined, it computes that result during
construction») and :181 («Its result is the one that the same expression gives after translation, compiled as C99 … The TYPE of a result is
therefore the TYPE the expression gives»). So the Reader does not read the canonical name of a computed number back into the cell that
carries it. The writer could write a computation (`4.0 + 0.0`, `9223372036854775808 + 0`), but that is no one rule: it depends on the cell.
Nothing of the kind is in the graph of the kernel. To the lead.

**The gates with this folder.** GENERATIONS EQUAL on a54b6cd7c (below, the runs). The gate of the printer («every source of the parser set
and of printer-sources.txt that reads gives a graph whose printed text reads back into an equal graph») demands Mix too: 37 sources of
the corpus of the parser set hold a mark outside a string, so with this folder the gate is red until the port of Mix. The tool of generation 2
does not translate `printer.lm2` (`name GraphDump`, `name TestFile`, casts); the gates of the printer and of lower_draft go through the
acceptance driver and the Python bootstrap, which translates the kernel and the tests together (`lmx-dev/kernel-3/bootstrap-check.json`:
`inputs: kernel, tests`).

## LESSONS ON THE WALK OF THE TOOL (by experiment; the tool of generation 2 walks only the methods reachable from the entry)

1. A group must not share its name with a record of `layout` (`import: @layout` exposes every root record into each importing group).
2. A result TYPE is read from the DATA of the method (`return:` at its level); an action-level `return:` is no result description: the
   action is emitted as a `void` C function while the callers use its value, and the tool says nothing (TinyCC: «cannot convert 'void'»).
   Every action whose value is used lives in its own method.
3. The formals of an action are not the inputs of a call («actual_extra form»); a name used in an action and declared nowhere is «name
   <name>»; a formal that is not a formal of the method gives «path_level <name>».
4. Two methods of one group must not share a name («a form is not written yet: call_method <action>»).
5. An out parameter is a pointer formal (`place :@@KernelLmx`); the caller passes `@place`. A formal that is an address already is passed as
   it is. A block of pointers is `@@`, never `@Record`.
6. `(cast: (@@T) …)` is refused; `(cast: (@@) …)` and `(cast: (@Record) …)` pass. A stale `sizeof(Record)` passes the tool and L1Unit and
   fails only in C.
7. A list that holds a table (`Operations\…\open`) must be released before the table is freed: otherwise a use after free.
8. A loop over the walk continues on `end` too: `while: step != GraphWalk\step\over && step != GraphWalk\step\short`.
9. An `if:` whose body is only another `if:` is refused by the emitter of statements («a block needs its condition cells and a vertical
   body / at the name if»), and the message names no method.
10. A head that stands outside the table of the signs (`var[]`) has no row: every use of a row asks first whether there is one. A suffix
    sign reads `row\priority` before it looks at anything else, and a null row took the native down with a segmentation fault.
11. A list of the tool is silent when it is empty: a run over no case says PASS. Count the cases (`=== case`) before the verdict is read.
12. A sample file is cut by lines that hold only `===`: a block appended to it begins and ends with that line, or two samples melt into one.
13. **The comparer of the proof skipped the cell after every atom and literal** (its counter grew twice in one turn), and said «alike» on
    `x & (a | b | c)` against `x & ((a | b) | c)`. It is found only by texts meant to differ: `Pair\pair` on pairs (`probe/scratch/p*.txt`,
    `q*.txt`): 17 pairs that differ are seen, 2 that are the same text are alike. A comparer is checked by what it must refuse.
14. A method that has no formals of its own and reads the locals of the method before it is made a closure of it in the C, and the tool says
    nothing: TinyCC's «assignment from incompatible pointer type» is the only witness, and the driver does not run a C that warned. One
    signature by Structure: a helper with other formals is its own Structure (`Pair\line_type`, `Pair\line_type_word`,
    `Pair\line_type_held`).
15. The dereference of a field of a path is bracketed: `(fields\target)@`; `fields\target@` is «a form is not written yet: path_other var@».
16. Env vars do not pass from Windows into WSL: a variable of a script of the VM is an argument of it (`probe_run.sh` takes the list and the
    pattern as its third and fourth arguments). An awk with quotes inside `wsl … sh -c '…'` breaks: the script goes into a file.
17. The path for WSL is `/mnt/c/…` and Git Bash rewrites it unless `MSYS_NO_PATHCONV=1` stands before the call or `sh -c "…"` carries it.
18. The tool checks no TYPE of an actual: a `PrinterState` passed to a formal declared `@WriterState` compiled and took the native down
    with a segmentation fault. Found by the trace of a copy of the C (`trace_c.py`, `trace_run.sh` of the scratch): a print at a statement.
19. The fence of the old printer for a marked string with escapes is not read by the Reader («form not written yet: a quoted text over several
    lines», code 99): the writer of the base grammar writes an ordinary string.
20. A second group of one name hides the methods of the first (`call_method`): a method goes into the group that exists.
21. An `else:` whose body is only a chain of `if/else` nested twice is refused («a block needs its condition cells and a vertical body»): the
    branch that is done leaves by `continue`.
22. `pair_verdicts.sh` counts four verdicts; a fifth («the written text is refused by the Reader») is listed and not counted. The sum must
    equal the number of cases before the counts are read.
23. `cd` inside a command leaves the shell in that folder: every command that follows begins in `C:\Nyasha_Planet\LMX` or uses full paths.
24. `wsl.exe -- sh script.sh` adds a shell layer of its own: a loop or a variable written on the command line (`sh -c "…$n…"`, `\$n`, awk
    text between quotes) is expanded by the first layer and arrives changed. Every loop and every variable lives in a script file; the paths
    of the Git Bash side and of the VM are two variables.
25. `Scan\text_end_index_start_to_int\number_at(text end start)` answers 0 or 1 (whether a number starts there); it is no end index. The end
    of a number token is the `out_end` of `Scan\text_end_index_start_out_end\scan_number_token`.
26. A mark that must outlive a call (`form\comma`, which stays until the next cell begins) is not reset by the method that reads it: the
    method resets only the value it has consumed.
27. A pair file of two lines cannot hold a text of several lines: the form with a line `===` between the two texts.
28. The test of one case can name a group of another test file: the bootstrap must be given the tests together, as the manifest of the tree
    says, or the name is unknown.

## The runs

- 20 December, 13:30–16:10: the pair test by the tool `lmx-gen2-main373c` on the first four batches, in `/tmp/k3-coder-text` (deleted when
  read). Each run: the tool silent, TinyCC 0, the native under 0.05 s, 2 MiB.
- 20 December, 16:10–16:55: the kernel's files as cases, by the same tool on the folder as it stands: the tool silent, TinyCC 0; all 421
  cases in one process: 8.8 s, 130 MiB; the one graph of 112 files: 7.6–8.9 s, 155–159 MiB. The tool on pair.lm2: 16.5 s, 92 MiB at the peak.
- 20 December, 17:10–17:45: GENERATIONS EQUAL on BASE 6f1dd2e2d with the folder as at b97fc1e1f, in `/tmp/k3-work-coder-gen` (deleted
  when read): the C of generations 2 and 3 sha256 d9a31dcb… (30290 lines, 1769648 bytes), the binaries 50515abb…; generation 1 by the
  bootstrap 125.86 s / 603 MiB; generation 1 to the C of generation 2: 429.84 s / 199 MiB; generation 2 to generation 3: 35.89 s / 124 MiB;
  TinyCC 0 warnings three times.
- 20 December, 17:05–17:25: the two words, by `lmx-gen2-main6f1dd2e2d` on the folder as it stands: the tool silent, TinyCC 0; all 425 cases:
  383 alike, 42 refused by the Reader; the one graph of 117 files: 7.44 s, 153.6 MiB, alike; the corpus of reader_check (1508 texts): 869
  alike, 93 refused by the writer, 54 cells of difference, 519 refused by the Reader.
- 20 December, 17:28–17:40: GENERATIONS EQUAL on a54b6cd7c in `/tmp/k3-work-coder-gen` (deleted when read; the verdict is kept in the
  scratch): the C of generations 2 and 3 sha256 d9a31dcb… (30290 lines, 1769648 bytes), the binaries 50515abb…; generation 1 by the
  bootstrap 132.32 s / 617960 KiB; generation 1 to the C of generation 2: 365.28 s / 203436 KiB; generation 2 to generation 3: 36.19 s /
  126696 KiB; TinyCC 0 warnings three times. The same two hashes as on b97fc1e1f: the writer is not in the closure of the tool.
- 20 December, 17:45–18:50: the corpus of reader_check, by `lmx-gen2-main6f1dd2e2d` on the folder as it stands: all 425 cases in one process
  (383 alike, 42 refused by the Reader), the one graph of 117 files (alike, 8.25 s, 153.7 MiB), the corpus: 932 alike (13 of them by the rule
  of the numeral that waits), 19 cells of difference, 38 refused by the writer, 519 refused by the Reader. The tool silent, TinyCC 0.
- Not run yet with this folder: the gates through the bootstrap (printer, lower_draft), the generations on the folder as it stands now, and
  `WalkText\arena_slot_to_lmx\item` and Lower's texts byte-equal.
