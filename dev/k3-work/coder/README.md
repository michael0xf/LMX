# coder: my folder of the new order (the author, 20 December 2026)

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders; the first
line is the full name of the commit). Every edit goes to `main` at once by `sh tools/k3_share.sh coder "<state>: …"`; the lead merges the
folder into `lmx-dev/kernel-3` by hand, three-way from `BASE`. A run never uses the shared checkout: `sh tools/k3_work.sh run coder
<folder> [--wsl]`; the folder of a run goes when its result is read.

`BASE` = 373c0153adde650bf9966eb3382fd452c52fb996. GENERATIONS EQUAL on the tree of main there (the C of generations 2 and 3 sha256
d186bf38a…, the binaries 36e9bb5b…). The tool of that kernel for the fast loop: `/tmp/k3-coder-tools/lmx-gen2-main373c` in the VM.

State: **WIP**. `sys.toLmx` writes the base grammar with the walk apart from the writer. The pair `fromLmx(toLmx(root)) = root` holds on
318 texts of six batches (275 alike, 42 refused by the Reader itself, 1 differs: the fold) and on 109 of the 113 files of the kernel, each a
case of its own; the one graph of 112 files (all but the three that hold a Mix mark inside a string) differs by one cell. Two kinds of cells
wait for the lead (below). The gates are not run. (The folder first went to main at b166ad77b, whose message is the one of my share of 14:30
by my mistake; 7f7489522 has the same files and the right message.)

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
| `kernel-3/tests/pair.lm2` | the proof: for every text `build/probe/cases/list.txt` names, the graph read by `sys.fromLmx`, the text `toLmx` writes, the graph read from it, and the two compared cell by cell (the TYPE of a cell, its name, a Structure under a Structure). For every text the graph read first is printed on one line (every cell `<kind>name`, a Structure `name{…}`, a group `(…)`, a square `name[…]`, a comment `#text`), then the text written; where the writer fails, the cell in `[[ ]]` (a comment with every byte of its text); where the graphs differ, the cells about the first difference in both graphs and the two cells themselves: the TYPE, its width, the value or the text. Exit 0 where every text that reads is written and read back into an equal graph; 1; 2 no list or no arena; 3 memory short. The second entry, `pair.lm2:Pair\pair`, compares two texts (the two lines of `build/probe/scratch/pair.txt`): the comparer is checked by pairs meant to differ. |
| `kernel-3/tests/text_probe.lm2` | the oracle of the study: the graph of every text on one line; not a gate |
| `drafts/stub.start-by-fromLmx.lm2` | the start by fromLmx, written 12:10 and now held |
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
| `probe/samples_n.lm2` (n: chains of one sign, a chain in an operand, a TYPE path, `#` alone, the fold) | 19 | 18 | 1 | 0 | 0 |
| the 113 files of the kernel of main, each a case of its own | 113 | 109 | 1 | 3 | 0 |
| the one graph: 112 files of the kernel as one text of 2.99 MB (the three with a string mark left out) | 1 | 0 | 1 | 0 | 0 |

The one graph: 7.6–8.9 s, 155–159 MiB at the peak (two runs), the text written 2.68 MB in 35040 lines; it differs by the one cell of the fold
(l1_headers.lm2). All 421 cases in one process: 8.8 s, 130 MiB.

**The two kinds of cells that wait for the lead (20 December, 16:50):**

1. **A Mix mark inside a string** (`Printer\field\string_mark`, kind 8): cells of three files, in text.lm2:36 (the literal of the signs that end a word,
   `structure :@char "…[]{}#…"`, holds `{}`, which is read as a mark), l1_emit_expr.lm2:1344 (`"){0}"`) and l1_receivers.lm2 (253–290, the C text
   of the receivers in strings). The Reader makes a Structure named `{` and the number of
   the characters of the token before the mark, with the tree of the mark (reader.lm2:1652–1699); html/LMX_grammar.en.md 2.8.3: «Mix marks
   inside a string belong to that string and remain in its text». The writer writes no Mix, so it refuses them (failure 28).
2. **A finished primitive against its literal**: l1_headers.lm2:871, `23U + 6U + 1U + named_a + …`. The fold of the Reader makes the left of the
   chain a record of TYPE `uint`, 4 bytes, the value 30, named `30U`. The writer writes the name, `30U`, and the Reader reads it back as a
   literal: TYPE `decimal` over `uint`, 4 bytes, the value 30. The same value, another TYPE; the writer has no spelling for a finished primitive
   inside an operation (html/LMX_semantics.en.md 177–188: a `{type value}` record comes from the fold or from a typed record).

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
- A chain of one sign is a tree on the left: `a | b | c` is `|{ |{a b} c }` (the Reader's `ascend`: as tightly, for a left-associative sign).
  Written plainly it reads back the same, in a group too: `x & (a | b | c)`. The writer puts a bracket of one element only where the table
  of the signs says the plain spelling would read back as another tree; a group, a call, a square or a line of its own keeps its own tree, and
  nothing in it climbs to the operation that waits for that form.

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

## The runs

- 20 December, 13:30–16:10: the pair test by the tool `lmx-gen2-main373c` on the first four batches, in `/tmp/k3-coder-text` (deleted when
  read). Each run: the tool silent, TinyCC 0, the native under 0.05 s, 2 MiB.
- 20 December, 16:10–16:55: the kernel's files as cases, by the same tool on the folder as it stands (115 files of the kernel in the small
  checkout): the tool silent, the C 20990 lines, TinyCC 0; the 18 files that failed at first, then all 421 cases in one process: 8.8 s,
  130 MiB; the one graph of 112 files: 7.6–8.9 s, 155–159 MiB. The tool on pair.lm2: 16.5 s, 92 MiB at the peak. The same run again before
  the share of 17:00, on the folder as it was shared: the same verdicts.
- Not run yet with this folder: the corpus of reader_check, the gates (printer, lower_draft, the generations from
  `/tmp/k3-coder-tools/lmx-gen1-main373c` by `LMX_GENERATIONS_FROM_BINARY`), and `Lower\arena_slot_to_lmx\item` byte-equal.
