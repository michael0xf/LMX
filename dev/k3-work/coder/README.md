# coder: my folder of the new order (the author, 20 December 2026)

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders; the first
line is the full name of the commit, as tools/k3_work.sh reads it). A run takes its small copy of it:
`sh tools/k3_work.sh run coder /tmp/k3-work-coder --wsl` — the commit of `BASE` (lmx-dev/kernel-3, lmx-dev/bootstrap, tools/lmx_dev) with
these files over it, about 10 MB, in the VM.

`BASE` = 05cb1180f (main of 13:25: the joined chain of 20 December — Sonnet's chain and my part one merged by the lead, d09860513). The
kernel's reader, builder, printer, stub and sys.lm2 are the same there as at my former BASE 23be43bbb. Main stood at f6afd3dc7 at 14:00
with the same kernel, bootstrap and tools.

The tool of the current kernel for the fast loop: `/tmp/k3-coder-tools/lmx-gen2-main05cb` (generation 2 of the generations of 13:48–14:02 on
this folder: GENERATIONS EQUAL, see the runs). The tool of part one alone (`lmx-gen2-part1`) knows no local Array of the language.

## THE ORDER (the lead, 12:45; standing by his word of 13:12)

1. **Part one is done and merged**: the one method that reads a text (`L1Graph\arena_bytes_count_refusal\read`: the Reader, then the
   Builder; a refusal is left open for the caller), the tool through it, U2 and U4, the generations tool, the natives driver. GENERATIONS
   EQUAL on part one alone (13:04: the C of generations 2 and 3 sha256 01849523…e8ddce3, 32,147 lines) and on the joined tree. The tool of
   generation 2 of that run is kept at /tmp/k3-coder-tools/lmx-gen2-part1 for the fast loop: with it
   `sh tools/lmx_dev/natives_by_tool_wsl.sh <the checkout> /tmp/k3-coder-tools/lmx-gen2-part1 /tmp/k3-coder-<name> <file.lm2>:<Entry\run>`
   translates a probe and runs its native (the probe reads its input from an environment variable; the driver hands the environment on).
2. **Now: `sys.toLmx` writes the base grammar** (the rules are below). The proof is a test in tests/, called by its own program.
3. **The Thread of the program is current while R0 runs** (the lead, 14:05: found by Sonnet's arrays and places_graph): shared apart
   below; the lead publishes it alone.
4. Then the start by fromLmx goes to main (written; kept as a draft in this folder); then the binding of compiled methods by module and
   entry name; then proof 5.

## The files

| the file | what it holds beyond `BASE` | state |
| --- | --- | --- |
| `kernel-3/kernel/stub.lm2` | main's stub and two pieces of work: `start` enters the Thread of the program (`Thread\item_to_int\enter`) after the launch record is written, so that the Thread is the current one while R0 runs; `finish` leaves it (`Thread\item_to_int\leave`) before the arena is released | verified 14:20 by `tests/enter_probe.lm2` and 14:25 by `tests/enter_array_probe.lm2` (below); shared apart for the lead |
| `kernel-3/tests/enter_probe.lm2` | the probe of that piece: R0 asks for the current Thread, its arena, and makes a Structure in it | PASS with my stub; «no Thread is current in R0» on main's stub |
| `kernel-3/tests/enter_array_probe.lm2` | the same with a local Array of the language: the address of its first element, a write, a read | PASS with my stub; the native dumps core on main's stub (by the tool of the current kernel) |
| `kernel-3/tests/text_probe.lm2` | the oracle of the Printer piece: for every text `build/probe/cases/list.txt` names, the graph the Builder makes of the tree of the Reader, on one line | works; not a gate |
| `drafts/stub.start-by-fromLmx.lm2` | the start by fromLmx (written 12:10; on main in 1f2ccd44b): `start` reads the text beside the program by the one method and the root it gives is the graph of the Thread | waits for the Printer; then it goes back into `kernel/stub.lm2` over the two pieces above |

Retired from this folder (they are main's now, or they wait in git at 98c2fb058): part1/ (merged), the copies of l1_graph.lm2, unit.lm2
and the tools; the tool of 12:10 with the check and the two helpers `alike` and `digest` (they go into the test); the two probes of 11:00.

## THE DESIGN OF THE START (the author, 20 December, by the lead — it replaces the one of an hour before)

«да, в introduction в html заявлено что граф сериализуется и восстанавливается, toLmx fromLmx описаны в документации подробно»;
«Не надо никакие настройки нигде хранить -- Live Graph сохраняется toLmx и из него же восстанавливается … мы его реализуем
_в точности как написано_». So (html/LMX_semantics.en.md, 15.3.3 and 15.3.4; docs/spec/LMX_semantics.en.md §39):

1. The text beside the C is what `sys.toLmx(@root)` writes of the graph that was translated, not the source bytes.
2. The start of every program, the tool too, is `sys.fromLmx(text)`: the Reader and the Builder. No length, no hash, no check
   in the start, no number to `main`: it gives the start argc and argv only. A text that cannot be read: the program does not
   start and says why.
3. What the test of the pair finds — `fromLmx(toLmx(root))` not equal to `root` — is a defect of toLmx: the first ones go
   to the lead (html 15.3.3: field order, shared references, names, typed values, comments, group boundaries).
4. No settings beside the graph: the seam of the operator's route reads no environment (U4; `LMX_FLAT_START` stays the
   shadow's test's, which is the one reader of it in kernel/unit.lm2).
5. The binding of compiled methods to their Structures (html 15.3.4) is the next piece, not this one.

THE PRINTER (the lead, 12:35): `sys.toLmx` writes the language, the base grammar only, in its simplest spelling, by one rule for each
kind of cell. An operation of two operands `(a sign b)`, always in brackets; no priorities; one operand with its sign adjoined (`@x`,
`-x`, `p@`); a path `a\b\c`, an index `a[i]`, a call `f(a, b)`, a conditional by its one structure; a TYPE where the Reader reads one;
a head with a body: `if:` with its condition on the line, any other Structure as `name:` and its fields below, one by a line; names by the
exact-name rule of html 15.3.3; comments as the Structures they are. No Mix. A kind of cell that has no spelling in the base grammar goes
to the lead. THE PROOF: `fromLmx(toLmx(root)) = root`, first on the corpus of reader_check, then on the kernel's graph. CARE: the texts of
single records that the walk and the old lowerer take from the Printer (`Lower\arena_slot_to_lmx\item`) stay byte-equal.

The norm it stands on (docs/spec/LMX_semantics.en.md#source-codec): `sys.toLmx(@S)` «preserves order, empty positions, shared references,
cycles, names, types and values»; «Reading it again preserves the meaning of literals, comments and marks; whitespace used only for
formatting may change»; a name is spelled so that `sys.fromLmx` recovers the same key bytes — «An ordinary identifier works when its token
already matches the key. The three-byte external name `a+b` requires explicit string naming; added backticks would become part of a
different key.»

ONE THING TO SAY: `sys.fromLmx` on main reads by the PARSER SERVICE (kernel/sys.lm2: `ParserService\arena_text_count\read`), which
no bare program has; the start and the tests call the one method under it (`L1Graph\arena_bytes_count_refusal\read`: Reader,
Builder, and the refusal to say why). To move the operator itself is the switch that waits for Haiku's two writer forms; the lead
decides whether it goes into this commit.

## THE PRINTER PIECE — the study (13:00–13:45)

- **The corpus of reader_check** (kernel-3/tests): `parser-set-reference.txt` — 1,100 cases, `== <index> <path bytes> <expected
  bytes> <mode …>`, then the path and the expected dump (the SOURCE is not in the file: it is `tests/parser/current/<path>.lmx`);
  `reader-own-reference.txt` — 120 cases with the source and the expected inline; `reader-numbers-reference.txt` — 139 cases;
  `parser-stream-reference.txt` — 172 cases, the head holds no byte counts. The dump: `structure fields=N`,
  `frame head="H" body=structure fields=N`, `atom "T"`, `comment "T"` (`tests/graph_dump.lm2`). `tests/reader_check.lm2` reads the
  references in LMX: the test of the pair can take its cases the same way.
- **What a slot of the graph is** (`Printer\arena_place\field`): an atom (a name), a literal, a skip (an empty position), a comment (a
  text of characters named `#`), a record (a typed value with a name), a group (a Structure without a name), a declaration (a Structure
  named by the declared name whose first cell is the head of its TYPE — `Builder\arena_place_declared_to_ref_lmx\head`), a frame (a named
  Structure; the name may be a Structure of parts, or empty), a square (a name that ends with `[`), a mark (`{`) and a string_mark, the
  disabled group, square and mark (`#`, `#[`, `#{`), a depth (`.`). A literal keeps its original spelling in its name, and is written by
  it while it still reads as its value and its TYPE (`Printer\arena_value_name\matches`).
- **What the old Printer writes** (kernel/printer.lm2, 1,300 lines; its text of the kernel's graph is kept in the VM at
  /tmp/k3-coder-tolmx/lmx.lmx): the tree as frames — `:::` + name + `@:` + `\: A b` for a typed block, `||:` / `=`: / `+:` for operations,
  `\: a b` for a path, `@:` for a prefix, `(return(0))` for a group. The kernel's Reader refuses it: `lmx.lmx:19:5`.
- **The plan:** a new writer (kernel/writer.lm2) with a stack of jobs of its own, and `sys.toLmx` goes to it; the old Printer is not
  changed (its primitives have 285 and 231 uses elsewhere) and `Lower\arena_slot_to_lmx\item` stays as it is. The new writer calls the
  old Printer's spellers of leaves: a name (`state_name_column\written`), a literal (`state_value\literal`), a record
  (`state_place_colon\record`: `name :TYPE value`), a declaration (`state_place_ending\declaration`), a comment
  (`state_place_column\comment`), a string, an array. What is new is the layout of Structures: a head with a body, an operation, a path,
  a call, an index, a group.
- **The test of the pair:** a program in tests/: read the source by the one method → R1; T1 = toLmx(R1); read T1 → R2; compare R1 and
  R2 cell for cell (`alike`, with the digest by the same walk — both out of the tool) and print the first difference with its place.
- **The grammar's structural result** (html/LMX_grammar.en.md#normal-form): `Frame(Head, BodyStructure)`; `UnaryOperation ::=
  Frame(OperatorName, Structure(Operand))`; `BinaryOperation ::= Frame(OperatorName, Structure(LeftOperand, RightOperand))`;
  `PathStructure ::= Frame("\\", Structure({ PointerStep | ComputationStructure }))`; `NamedPrimitiveRecord ::=
  NamedRecord(DeclaredType, ValueOrRetainedComputation)`; a bounded Structure (by `)` or `]`); an anonymous Structure (a deeper line).

## THE STUB PIECE (the lead, 14:05)

«for the start of a program (stub.lm2), found by Sonnet's arrays and places_graph: Stub\start creates the program's Thread and nothing
makes it the current one, so `Thread\ref_lmx\current()` answers 0 in R0, and the first local Array of the language fails. The start
enters it by the method that exists, Thread\item_to_int\enter (kernel/thread.lm2:443), after the graph stands; finish leaves it before
the arena is released, by its pair (:454). This piece needs neither toLmx nor fromLmx: share it first, apart, with main's stub as the
base». The file is main's stub with the header's last sentence changed, one block at the end of `start` (enter; where it is refused the
arenas are released and 0 is answered, as everywhere in `start`) and one line at the head of `finish` (leave). The comments of main's stub
are main's and are left as they are.

## THE READER AND THE BUILDER, BY EXPERIMENT (13:50–14:15; the oracle is `text_probe`, 250 samples)

- **A bracket makes a group that stays**: `(x + 1)` as a cell of a body is one cell, a group around the operation (`h: (x + y) z` →
  `[group, z]`); a binary operation written without brackets in a tail is one cell too (`x + y z` → `[+, z]`, `x y + z` → `[x, +]`).
- **The Builder folds what it can of literals**: `(0 - 1)` is the literal `-1`; `(0 - 1) + 2` is `1`.
- **One operand**: `-x`, `@x`, `!x`, `~x` are a frame of the sign and one operand; the postfix `x@` is the frame `var@`; they stand in a
  tail after another cell (`x -y`, `x @y`, `x !y`, `x y@`). `x +y` is the BINARY plus. Refused by the rules of the operations: `x *y`,
  `x <y`, `x =y`, `x - y` (a space on both sides of a minus with one operand), `@-y`, `p\(x + 1)`, a path broken by a line.
- **Records and declarations**: `x :int 5` is a record; `x :int (a + b)`, `x :int a b`, `x :@@ (cast: …)`, `x :int` are a declaration
  (a Structure named by the declared name: the head `:T`, then what stood after it). A record or a declaration takes the rest of its
  line unless a `;` stands there (`x :int 5 y` is one cell [`:int`, 5, y]). They stand in a call and in a group between commas
  (`f(x :int (a + b), y)`).
- **A tail of several cells**: `h: f(x) z` → `[f, z]`; `h: x (a :int 5)`; `h: a\b\c d`; `h: a[0] b`; `h: "s" x`.
- **A head with a body**: `name: a b` + deeper lines → `[a, b, group(deeper lines)]`; `name:` + deeper lines → the lines are its cells
  directly; a fence `---` inside a body adds no cell. A multi-line call is read (`g(`, lines, `)`) with records and comments inside;
  a group opened on a line (`y := (`) continues on deeper lines and closes on the line's column.
- **Comments**: a comment after a cell on its line is a cell (`x # c`); `#text` without a space and the `***` block are refused («form
  not written yet: a block text or a raw comment»; «unexpected character in field list»). So every comment the kernel-3 Reader makes
  has a text that starts with a space and holds no line break.
- **Refused forms the kernel-3 Reader does not write yet**: a name in backticks glued to what follows, `(x)(y)`, `p@(1)`, `a\b@c(1)`,
  `'c''d'`, a declaration whose TYPE is not a plain word (`a :int[3]`).
- **The square**: `a[i + 1, j]` → the cells `[+, j]`; `m[i][j]` and `x[0]@` are the frame `var@` over the index.

## THE TEXTS OF MY SOURCES (the lead, 13:12)

No history in the comments of the sources: a comment says what the code does now, in two or three lines. The history is in this README
and in git.

## The runs so far

- **13:48–14:02, the generations of this folder** (BASE 05cb1180f + the stub with enter and leave + the three probes; a small checkout by
  `sh tools/k3_work.sh run coder /tmp/k3-gen-coder --wsl`; `LMX_GENERATIONS_NO_AGAIN=1`): **GENERATIONS EQUAL** — the C of generations 2
  and 3 sha256 d7126c52…7c8fc0, 32,998 lines, 1,888,345 bytes; the binaries sha256 96e3cb5c…1efca; the steps 186.93 s (bootstrap, 609,888
  KiB) / 390.34 s / 31.64 s; `verdict_texts=NONE WRITTEN`. The verdict is kept at /tmp/k3-coder-generations-main-verdict.txt, the two
  tools at /tmp/k3-coder-tools/lmx-gen{1,2}-main05cb; the folder of the run is deleted.
- **14:20 and 14:25, the stub piece**: `enter_probe` — main's stub: «no Thread is current in R0», exit 1; my stub: «a Thread is current in
  R0 and answers its arena: PASS», exit 0. `enter_array_probe` by the tool of the current kernel — main's stub: the native dumps core;
  my stub: «a local Array of the language in R0: PASS».
- **13:25:** my folder stands on main 05cb1180f (the joined chain). Part one alone: GENERATIONS EQUAL (13:04); the step «again» was
  stopped at 13:10 by the lead's word. check-docs-edit on part1's USAGE.md (13:05): every check passed.
- **12:17, the start by toLmx and fromLmx (the old Printer; /tmp/k3-work-coder-3): THE PAIR DOES NOT HOLD.** The tool wrote `lmx.c` and
  `lmx.lmx` (4,031,760 bytes, 90,743 lines); the Reader refused the file: `lmx.lmx:19:5` — a TYPE alias written as a block; then
  `34:17` — a condition of `if:` written as frames. In the whole text: `:::` 11, `||:` 2,072, `&&:` 1,341, `=`: 2,199, `\:` 4,528,
  `@:` 380, `import:` 100. The first differences went to the lead at 12:31.
