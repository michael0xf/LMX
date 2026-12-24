# atoms in graph: the check, its rule, its runs

Helper folder for the coordinator's check (24 December 2026; point 6 of `dev/k3-actors/fable/WALK-NOTES-20261222.md`, section 23): every atom and literal of the Reader's material of a source is found in the graph that the Builder makes of the same source, counted by field and by spelled text. Nothing here is committed or pushed. The archived main used is `dc29fac816175f00ca031c12dc2e91a237c1efc8` (`dev/k3-work/helper/run/astra/COMMIT.txt`).

The check has two stages. The first stage (below, under "First stage") compared unnamed literals by field only. The second stage (24 December 2026, the coordinator's request) closes that blind spot: an unnamed literal is now compared by its canonical spelling, the bytes that the printer writes for it.

## Result (second stage)

Official run (run1): `atoms_in_graph | PASS`, `=== 1 of 1 PASS; 0 ran with another exit; ...`, expected exit 0. Tool `7d0c98520cc84b69` (the first 16 hex digits of its sha256); check `atoms_in_graph.lm2` sha256 `4c16c75f194164c4e02d83679eab539952a4672f46ed437d5b8efeb8f8cd41c4`.

- 1047 sources read and built: 161 of the 171 pair sources and 886 of the 1083 parser-set cases. 207 sources refused by the Reader and passed over: 10 pair, 197 parser.
- Reader material: 2070 atoms and 1030 literals. Graph: 2070 atoms and 1030 literals. Matched: 3100 (the same as the first stage). Missing: 0.
- Unnamed literals compared by canonical spelling: reader 200, graph 200, matched 200, missing 0, refused by the printer 0. The first stage had the same 200 cells per side, matched by field with the empty text.
- No mismatch on the 1047 sources. No red source. No Builder refusal. Counts by field equal in every source.
- The 200 unnamed literals per side are all quoted strings or characters (`"..."`, `'...'`, `L"..."`, `L'...'`): none is a numeral, none has an empty spelling, and the reader's 200 spell 135 distinct texts (scratch probe, run5). The numerals of these sources all have names, so the numeral question does not arise for unnamed cells here.
- Exit codes (as the header states): 0 every source green or passed over; 1 a source with a missing atom or literal, unequal counts by field, a Builder refusal of a source the Reader read, or a printer refusal to spell an unnamed literal; 2 no root or no file of the two sets; 3 memory short, an arena among it (an arena is made per source).

## Files

- `atoms_in_graph.lm2`: the check (776 lines). Module `Atoms`, entry `Atoms\run`, case `atoms_in_graph`.
- `rows.tsv`: the row for `tools/lmx_dev/acceptance_cases.tsv` (case, file, entry, exit, note; TAB separated). Not added to the shared table: the coordinator adds it.
- `negative/atoms_negative.lm2`, `negative/rows_negative.tsv`: negative control A, the first-stage variant, unchanged (a variant, not in the table; its row expects exit 1).
- `negative/atoms_negative_unnamed.lm2`, `negative/rows_negative_unnamed.tsv`: negative control B, new. It is the deliverable with the module renamed to `AtomsNegativeUnnamed` and one change after the Builder ran (see "Negative control B"). It is built by `run/atoms-in-graph2/make_negative_unnamed.sh` from the deliverable, with `run/atoms-in-graph2/snippet_respell.txt` and `snippet_inject.txt`.
- `probe/crosscheck_refusals.sh`: the refusal cross-check (the parser set's refusals and the pair list's refusals against the run's).

Scratch, git-excluded, under `run/atoms-in-graph2/` (the helper's scratch, not shared): the tree preparation and run scripts (`prepare_tree.sh`, `run_a.sh`, `run_b.sh`, `run_c.sh`, `run_c2.sh`, `run_probe.sh`, `collect.sh`), the evidence of each run (`run1/` official, `run2/` negative A, `run3/` negative B first attempt, `run4/` negative B, `run5/` the scratch probe of spellings, with the driver logs `run*.driver.log`), and the probe copy `probe/atoms_probe.lm2` (the deliverable with a print of every unnamed literal spelling, module `AtomsProbe`; not part of the deliverable).

The first-stage outputs stay in `run/atoms-in-graph/run/` (`run.out`, `run2.out`, `results.tsv`, `results2.tsv`), as before.

## What the check proves

For each source, each atom and literal of the Reader's document is found in the graph the Builder makes of the same source: a graph cell of the same field (atom or literal) with the same spelled text, one cell per reader item, the reader's items taken in their order. The spelled text is the name bound to a named cell; for an unnamed literal it is the canonical spelling (below). The counts by field are compared as well. A source is red when an item is missing, when the counts by field differ, when the Builder refuses a source the Reader read, or when the printer refuses to spell an unnamed literal of the source.

## What it does not prove

1. It checks the Reader's document, not the source text. A declaration whose value is a literal is already one record after the Reader: `x :int 5` (pair source 7) is one cell, a record named `x` (field 4), before the Builder runs (probe). Its TYPE word `int` and its value `5` are not atoms or literals of the document, so no check of this kind can see them. A declaration with an expression keeps its atoms: `y :int (x + 1)` gives atoms `:`, `int`, `x` and literal `1` (probe, source 9).
2. Unnamed literals: closed in the second stage (see "The matching rule"). Still not seen:
   - a literal that the Reader folds into a declaration, as in point 1: its value is no literal cell of the document, so there is nothing to compare;
   - a change that the printer writes identically: the check compares the spellings the printer writes, not TYPEs or values as such;
   - an unnamed atom (none in these sources): it is matched by field with the empty text, as in the first stage.
3. The Reader's own losses: the Reader's document is the baseline. A drop by the Reader itself is not seen.
4. The walk does not descend into the parts of a composite name (field `composite`), on either side.
5. A Structure reached twice is walked twice, as `GraphWalk` does, on both sides; occurrences are counted.

## The walks, exactly

- Reader material: `Reader\arena_source_count\read(arena, source, size)` returns the `P0Document` (`kernel/layout.lm2`, group `P0Document`). Its `root` is a `KernelLmx` Structure. It is walked with `GraphWalk\arena_structure\open(arena, root)` and `GraphWalk\walk_to_int\step(walk)` (`kernel/graph_walk.lm2`): a `begin` step and a `leaf` step are each one cell, an `end` step is none, `over` ends the walk. This walk runs before `Builder\arena_root\graph`, which changes the document in place (`kernel/builder.lm2`, group `arena_root`), so the reader's items are copied out first (field, unnamed flag, length and bytes of the text).
- Graph: the same walk over the same root after `Builder\arena_root\graph(arena, root)` returns 0.
- The cell's value: `walk\value := (cast: (@byte) cell)` (`kernel/graph_walk.lm2`, line 165). The TYPE is `walk\type`, the name `walk\name`.
- Field of a cell: `walk\kind`, given by `Graph\cell_asked\fill` (`kernel/graph.lm2`, `cell_asked`, method `kind`). The check counts field atom (`Printer\field\atom`, value 0) and literal (value 1) and reads field comment (value 3); the other fields are not counted.
- Spelled text of a cell: the bytes of `walk\name` for a named cell (`Names\arena_slot\lookup`). An unnamed atom has the empty text. An unnamed literal (`walk\name = 0`, field literal) has its canonical spelling, below.

## The matching rule and its choices

- Class: atom is class 1, literal is class 2. Comments (field 3) are no atom and no literal; they are counted by name only.
- A reader item of class 1 or 2 with no exception is found where an unused graph cell of the same class has the same spelled text (same length, same bytes). A match consumes one cell. A named cell can thus be matched by an unnamed one with the same text, and the other way round; the counts by field still have to agree.
- Unnamed literals, closed in the second stage (the blind spot of the first stage). Their spelling is the bytes that the printer's field literal writer writes for the value: `Printer\state_value\literal` (`lmx-dev/kernel-3/kernel/printer.lm2`, group `state_value`, method `literal`, line 351; its comment on line 350 is «a literal of an expression, as its family and TYPE write it; a spelling as it is»). It is the same call that `catalogue.lm2` (line 267) makes for every cell of field literal when it writes the N rows of a graph. The check reaches it through `Atoms\unnamed_literal\spell` (group `unnamed_literal`, method `spell`, line 702), which makes the page as `printer.lm2` makes one (`arena_record_part_to_ref_lmx`, lines 58 to 62); the page's bytes are `page\out` with `page\used`, and `Atoms\literal_page\close` (line 717) gives the page back. Both sides are spelled the same way: the Reader's document before the Builder runs, the graph after it.
- Refusal: a literal whose spelling the printer refuses (`page\failed`, which is also set when memory fails while it writes) or which has no bytes at all is exception 4. It is not compared, it is counted in the census (`unnamed literals the printer refuses to spell`), and its source is red. An unspellable literal is never a silent pass.
- Numerals: no canonicalising beyond the printer's own spelling. A named numeral's text is its name, as in the first stage; in these sources no named numeral is missing (census `missing atoms that spell a numeral 0`).
- Diagnostic only, not a match: a missing reader item whose text the graph holds as the other class is counted apart (`10`); in the run it is 0.
- Order: the reader's items are matched in their order, so the first missing item is the first in reader order. The source line also gives the first missing unnamed literal, with its field and its canonical spelling (`first missing unnamed literal, field literal "..."`).

## Exceptions: the words that are not data

Each is named in the program's header and counted by name. The sentences are from `html/LMX_grammar.en.md`; the lines were checked with `grep -n`.

- comment: line 623, «Comments remain in the retained graph for source printing.» Comments are no atom and no literal by field, so they are never in the matching. Counted: reader 53, graph 53. Line 1187 («The tree keeps field order, nesting, heads, comments and Mix marks») is the other sentence on comments; line 623 is the one that says what they are kept for.
- fence (3 to 80 dashes): line 518, the row «A level marker or `---` fence | The open tail down to the marker's level»; and line 1652, «How the body was completed — ... a marker ... — is a spelling and is not retained.» Counted: 0. The fence of pair source 12 (`--- # a`) is an unnamed group (field 5), and its comment is a comment cell (probe).
- closing mark (`)`, `]`, `}`): line 516, the row «A matching `)` or `]`»; and line 1652, «a matching bracket ... is a spelling and is not retained». Counted: 0.
- exception 4 (second stage): an unnamed literal the printer refuses to spell. Counted: 0 on both sides in the run.
- `end` is NOT an exception. Line 510: «The parser retains written `end` and `return` forms as fields». Line 1730: «Written end/return/until remain ordinary fields at their source levels.» Lines 1378 and 1380 keep the form and leave its role to the semantics. Line 657: `{end: blue}` retains a Frame. A bare `end` is an atom: counted and matched like any atom. The parser reference has `atom "end"` in records 128 and 129 (`tests/parser/imported/01-old-worked/tests/t0.lmx` and `test4.lmx`); the run counts both as green, with 32 atoms each side and no missing.

## The runs

### Setup (both stages)

The archived tree holds no root `tests/` (the tar of `main-src.tar` has `docs`, `lmx-dev`, `seed`, `third_party`, `tools`). In the VM, `run/atoms-in-graph2/prepare_tree.sh` extracts it to `/tmp/k3-helper-atoms2/tree`, adds the root `tests/` of commit `dc29fac` (`git -c safe.directory=* archive dc29fac816175f00ca031c12dc2e91a237c1efc8 tests`), writes `.k3-work` with `base=dc29fac816175f00ca031c12dc2e91a237c1efc8`, and copies the check into `lmx-dev/kernel-3/tests/`. The tool is `/tmp/k3-helper-astra/gen/b/3/lmx` (sha256 `7d0c98520cc84b69…`, with `lmx.build` beside it). The first stage used `/tmp/k3-helper-atoms/tree`.

Every program run goes through the room queue: `MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu --exec sh -c 'export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash …/run_a.sh'`, each `run_*.sh` script running the acceptance driver once for one case, for example:

```
bash /tmp/k3-helper-atoms2/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh /tmp/k3-helper-atoms2/tree /tmp/k3-helper-astra/gen/b/3/lmx /tmp/k3-coder-helper-atoms2/run1 --table /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/atoms-in-graph/rows.tsv atoms_in_graph
```

The driver does not print the program's exit code. A `PASS` against the table's expected exit means the exit was that value (0 or 1).

### Second stage: observed

- run1, official row (`rows.tsv`): driver `atoms_in_graph | PASS`, `=== 1 of 1 PASS; 0 ran with another exit; 0 not built by TinyCC; 0 refused by the tool; 0 known red; ...`. Program: first lines `census of both sets ...`, `sources checked 1047`, `refused by the Reader 207`; last lines `green sources 1047`, `red sources, with the first missing atom of each:`, `atoms in graph: PASS`. Census: matched 3100, missing 0, unnamed reader atoms and literals 200, unnamed graph 200, unnamed literals compared by canonical spelling reader 200, graph 200, matched by canonical spelling 200, missing by canonical spelling 0, refused 0, red sources 0. Full census: `run/atoms-in-graph2/run1/atoms_in_graph/run.out`.
- run2, negative control A (unchanged `negative/atoms_negative.lm2`, row expects 1): driver `atoms_negative | PASS` against the expected exit 1. Program: `pair source 1 | ... | matched 5 missing 1 | RED, first missing atom "~" (absent from the graph)`; census matched 3099, missing 1, `missing, absent from the graph 1`, red sources 1, green 1046; last line `atoms in graph: RED, see the red sources above`.
- run3, negative control B, first attempt (kept as a finding; see below): driver `atoms_negative_unnamed | PASS` against 1. Program: `pair source 2 | ... | RED, first missing literal "'\x100'" (absent from the graph), counts differ: atoms 0/0 literals 4/3, first missing unnamed literal, field literal "'\x100'" (absent from the graph), the printer refuses to spell unnamed literals: reader 0, graph 1`.
- run4, negative control B, final (the one that is the negative control): driver `atoms_negative_unnamed | PASS` against 1. Program's respell lines: `negative control B: canonical spelling of the first unnamed literal of the graph, before the change:` then `'\x100'`; `negative control B: and after the change:` then `'yx100'`. Red line: `pair source 2 | reader atoms 0 literals 4 | graph atoms 0 literals 4 | ... | matched 3 missing 1 | RED, first missing literal "'\x100'" (absent from the graph), first missing unnamed literal, field literal "'\x100'" (absent from the graph)`. Census: matched 3099, missing 1, graph literals 1030, unnamed reader 200, graph 200, unnamed literals compared by canonical spelling reader 200, graph 200, matched by canonical spelling 199, missing by canonical spelling 1, refused 0; red sources 1; red with a missing atom 1; red with unequal counts 0; missing literals 1; green sources 1046; last line `atoms in graph: RED, see the red sources above`.
- run5, scratch probe (`probe/atoms_probe.lm2`, not the deliverable; row expects 0): driver `atoms_probe | PASS`; the program prints 200 reader and 200 graph spellings (`probe reader spelling …`, `probe graph spelling …`) with their sources, and the census is that of the check (green 1047).

### First stage (kept)

Official run, first stage (`atoms_in_graph | PASS`, tool `7d0c98520cc84b69`, the first check without the spelling rule): 1047 sources, 207 refused, reader atoms 2070, literals 1030, graph the same, matched 3100, missing 0, unnamed reader atoms and literals 200, unnamed graph 200 (matched by field with the empty text; their spelling was not compared). The first run's output is `run/atoms-in-graph/run/run.out`; its second run on the same file (sha256 `1c8cb634b168f46c5ff7cb4617a17f64c60b793a201dcc2b867fefef68d22329`) printed byte-identical output.

## Negative controls

### Negative control A (unchanged)

`negative/atoms_negative.lm2` is the first-stage variant: after the reader's counts, the first atom or literal of pair source 1 (`A`) takes the text `~`, which no graph cell holds. The check must print it as missing and exit 1. Run2: `RED, first missing atom "~" (absent from the graph)`, census `missing 1`, exit 1 (driver PASS against the expected 1). The file is unchanged, so its census has no unnamed-literal lines.

### Negative control B (new)

`negative/atoms_negative_unnamed.lm2` is the deliverable with the module renamed `AtomsNegativeUnnamed` and one injected change. After the Builder ran, for the first source that has an unnamed literal (pair source 2), its first unnamed literal in the graph is respelled: the literal is `'\x100'` in the source line `== 99999999999999999999 1e999 '\x100' '\u0436'` (TYPE `literal_spelling`: its value holds the characters of its spelling). One character of that spelling is changed, the one at place 1 (the backslash), to `y`, so the spelling the printer writes is `'yx100'` and the Reader's copy stays `'\x100'`. (The function `AtomsNegativeUnnamed\respell\first` in the file does this and prints the before and after spellings.)

The first attempt (run3) raised the first stored byte of that value by one instead. For a literal spelled as written the value is a pointer to its characters, so the change corrupted the pointer; the printer then wrote nothing (the printed after-text was empty) and the graph literal was refused. The check reported red by refusal and by unequal literal counts (4 and 3) and exited 1, so exception 4 works; but the negative control had tested refusal, not respelling, so it was replaced by the second attempt (run4). For a number, the same negative control changes the number's first stored byte by one instead (that branch is not used on these sources).

## Refusal cross-check

`probe/crosscheck_refusals.sh` (output in `probe/crosscheck_output.txt`):

- Parser set: 197 records whose expected text in the reference is `REFUSED <code>`; 197 refusals in the run; the same record numbers and the same codes; the difference is empty.
- Pair sources: the 10 rows of `tests/pair-refused.lm2` (numbers 41, 42, 51, 53, 61, 62, 63, 71, 73, 104 with their codes) against the 10 refusals in the run; the difference is empty.

## Findings for the coordinator

1. The blind spot for unnamed literals is closed: 200 per side are compared by canonical spelling, all 200 are matched on the 1047 sources, and no mismatch is printed. The totals of the run are unchanged (matched 3100, missing 0, the same counts by field).
2. The unnamed literals of these sources are character and string literals kept as written (their spelling is their text as the printer writes it: for example `"alpha \173m: 1} beta\n\173) \173z}"`, from `tests/parser/current/string_mark_block.lmx`, whose source reads `alpha {m: 1} beta` and `{) {z}`). The printer writes a brace in a string as `\173` and a line break as `\n`. The check compares what the printer writes on both sides, so it does not see a difference of the source text that the printer writes identically.
3. Negative control B (run4) shows the check reports a respelled unnamed literal of the graph: `'\x100'` missing, exit 1, the source red, with the Reader's canonical text printed as missing. The first attempt (run3) shows that a spelling the printer cannot write is a red source by refusal, not a silent pass.
4. The check's exit codes are unchanged. The row in `rows.tsv` expects exit 0 and passes as it stands; the coordinator adds the row to the shared table.
5. Still not seen (second stage): a literal the Reader folds into a declaration (as in "What it does not prove", point 1); the Reader's own losses; a change the printer writes identically; an unnamed atom (none in these sources), which stays matched by field with the empty text.
