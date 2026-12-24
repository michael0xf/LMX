# atoms in graph: the check, its rule, its run

Helper folder for the coordinator's check (24 December 2026; point 6 of `dev/k3-actors/fable/WALK-NOTES-20261222.md`, section 23): every atom and literal of the Reader's material of a source is found in the graph that the Builder makes of the same source, counted by field. Nothing here is committed or pushed. The archived main used is `dc29fac816175f00ca031c12dc2e91a237c1efc8` (`dev/k3-work/helper/run/astra/COMMIT.txt`).

## Result

Exit 0, `atoms_in_graph | PASS` (the table's expected exit is 0).

- 1047 sources read and built: 161 of the 171 pair sources and 886 of the 1083 parser-set cases.
- 207 sources refused by the Reader and passed over: 10 pair, 197 parser. Their codes agree with the author's list and with the reference (see the refusal cross-check).
- Reader material: 2070 atoms and 1030 literals. Graph: 2070 atoms and 1030 literals. Matched: 3100. Missing: 0.
- Counts by field equal in every source. No Builder refusal. No red source.
- Named numerals: none missing, so none is spelled differently by the Reader and the graph in these sources. Unnamed literals are a blind spot (below).
- Exit codes (as the header states): 0 every source green or passed over; 1 a source with a missing atom, unequal counts by field, or a Builder refusal of a source the Reader read; 2 no root or no file of the two sets; 3 memory short, an arena among it (an arena is made per source).

## Files

- `atoms_in_graph.lm2`: the check. Module `Atoms`, entry `Atoms\run`, case `atoms_in_graph`.
- `rows.tsv`: the row for `tools/lmx_dev/acceptance_cases.tsv` (case, file, entry, exit, note; TAB separated). Not added to the shared table: the coordinator adds it.
- `negative/atoms_negative.lm2`, `negative/rows_negative.tsv`: the negative control (a variant, not in the table; its row expects exit 1).
- `probe/crosscheck_refusals.sh`: the refusal cross-check (the parser set's refusals and the pair list's refusals against the run's).

Not shared, kept in the helper's scratch (`run/atoms-in-graph/`, git-excluded): the run outputs of the official run (`run.out`, `results.tsv`), of its second run on the final file (sha256 `1c8cb634b168f46c5ff7cb4617a17f64c60b793a201dcc2b867fefef68d22329`; byte-identical output), of the negative control, the cell dump of the probe (pair sources 1, 3, 7, 9 and 12, and two parser cases) and the diagnostic copy that prints the first unnamed cell of each source. The census and the per-source lines of the official run are quoted below.

## What the check proves

For each source, each atom and literal of the Reader's document is found in the graph the Builder makes of the same source: a graph cell of the same field (atom or literal) with the same spelled text, one cell per reader item, the reader's items taken in their order. The counts by field are compared as well. A source is red when an item is missing, when the counts by field differ, or when the Builder refuses a source the Reader read.

## What it does not prove

1. It checks the Reader's document, not the source text. A declaration whose value is a literal is already one record after the Reader: `x :int 5` (pair source 7) is one cell, a record named `x` (field 4), before the Builder runs (probe). Its TYPE word `int` and its value `5` are not atoms or literals of the document, so no check of this kind can see them. A declaration with an expression keeps its atoms: `y :int (x + 1)` gives atoms `:`, `int`, `x` and literal `1` (probe, source 9).
2. Unnamed literals: 200 reader cells and 200 graph cells have no name bound (all are literals; 116 sources have at least one). They are matched by field with the empty text, so their spelling is not compared. A dropped or an added unnamed cell changes the counts by field, which are compared, but a changed spelling of an unnamed numeral is not seen. This is the main blind spot; the next step would print the canonical spelling of those cells.
3. The walk does not descend into the parts of a composite name (field `composite`), on either side.
4. A Structure reached twice is walked twice, as `GraphWalk` does, on both sides; occurrences are counted.
5. The Reader's document is the baseline. A drop by the Reader itself is not seen.

## The walks, exactly

- Reader material: `Reader\arena_source_count\read(arena, source, size)` returns the `P0Document` (`kernel/layout.lm2`, group `P0Document`). Its `root` is a `KernelLmx` Structure. It is walked with `GraphWalk\arena_structure\open(arena, root)` and `GraphWalk\walk_to_int\step(walk)` (`kernel/graph_walk.lm2`): a `begin` step and a `leaf` step are each one cell, an `end` step is none, `over` ends the walk. This walk runs before `Builder\arena_root\graph`, which changes the document in place (`kernel/builder.lm2`, group `arena_root`), so the reader's items are copied out first (field, length and bytes of the name).
- Graph: the same walk over the same root after `Builder\arena_root\graph(arena, root)` returns 0.
- Field of a cell: `walk\kind`, given by `Graph\cell_asked\fill` (`kernel/graph.lm2`, `cell_asked`, method `kind`). The check counts field atom (`Printer\field\atom`, value 0) and literal (value 1) and reads field comment (value 3); the other fields are not counted.
- Spelled text of a cell: the bytes of `walk\name`, the name bound to the cell (`Names\arena_slot\lookup`). A cell with no name bound is unnamed and has the empty text.

## The matching rule and its choices

- Class: atom is class 1, literal is class 2. Comments (field 3) are no atom and no literal; they are counted by name only.
- A reader item of class 1 or 2 with no exception is found where an unused graph cell of the same class has the same spelled text (same length, same bytes). A match consumes one cell.
- Numerals: no canonicalising. Each side's spelling is the name that side holds. In the run no named numeral is missing: census `missing literals 0` and `missing atoms that spell a numeral 0`.
- Diagnostic only, not a match: a missing reader item whose text the graph holds as the other class is counted apart (`10`); in the run it is 0.

## Exceptions: the words that are not data

Each is named in the program's header and counted by name. The sentences are from `html/LMX_grammar.en.md`; the lines were checked with `grep -n`.

- comment: line 623, «Comments remain in the retained graph for source printing.» Comments are no atom and no literal by field, so they are never in the matching. Counted: reader 53, graph 53. Line 1187 («The tree keeps field order, nesting, heads, comments and Mix marks») is the other sentence on comments; line 623 is the one that says what they are kept for.
- fence (3 to 80 dashes): line 518, the row «A level marker or `---` fence | The open tail down to the marker's level»; and line 1652, «How the body was completed — ... a marker ... — is a spelling and is not retained.» Counted: 0. The fence of pair source 12 (`--- # a`) is an unnamed group (field 5), and its comment is a comment cell (probe).
- closing mark (`)`, `]`, `}`): line 516, the row «A matching `)` or `]`»; and line 1652, «a matching bracket ... is a spelling and is not retained». Counted: 0.
- `end` is NOT an exception. Line 510: «The parser retains written `end` and `return` forms as fields». Line 1730: «Written end/return/until remain ordinary fields at their source levels.» Lines 1378 and 1380 keep the form and leave its role to the semantics. Line 657: `{end: blue}` retains a Frame. A bare `end` is an atom: counted and matched like any atom. The parser reference has `atom "end"` in records 128 and 129 (`tests/parser/imported/01-old-worked/tests/t0.lmx` and `test4.lmx`); the run counts both as green, with 32 atoms each side and no missing.

## The run

Setup. The archived tree holds no root `tests/` (the tar of `main-src.tar` has `docs`, `lmx-dev`, `seed`, `third_party`, `tools`). It was extracted to `/tmp/k3-helper-atoms/tree` through the room, and the root `tests/` of the same commit was added with `git -c safe.directory=* archive dc29fac816175f00ca031c12dc2e91a237c1efc8 tests | tar -x -C /tmp/k3-helper-atoms/tree`. Blob hashes checked against the commit: `tests/parser/current/empty_vertical_body.lmx`, `pair-sources.txt`, `parser-set-reference.txt`.

Commands (each through `room_wsl.sh`):

```
cp atoms_in_graph.lm2 /tmp/k3-helper-atoms/tree/lmx-dev/kernel-3/tests/
bash /tmp/k3-helper-atoms/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh /tmp/k3-helper-atoms/tree /tmp/k3-helper-astra/gen/b/3/lmx /tmp/k3-coder-helper-atoms/run1 --table rows.tsv atoms_in_graph
```

Driver output: `atoms_in_graph             | PASS`, `=== 1 of 1 PASS; 0 ran with another exit; ...`, tool `7d0c98520cc84b69` (the first 16 hex digits of its sha256). The program's exit is 0.

Census, verbatim from `run/run.out`:

```
census of both sets (the refused cases are passed over and counted):
sources checked 1047
refused by the Reader 207
  of them not written yet, code 99 0
refused by the Builder (red) 0
reader atoms counted 2070
reader literals counted 1030
graph atoms counted 2070
graph literals counted 1030
matched 3100
missing 0
  missing, the graph holds the text as the other field 0
  missing, absent from the graph 0
exceptions of the reader: comment 53
exceptions of the reader: fence 0
exceptions of the reader: closing mark 0
exceptions of the graph: comment 53
exceptions of the graph: fence 0
exceptions of the graph: closing mark 0
unnamed reader atoms and literals 200
unnamed graph atoms and literals 200
red sources 0
  red with a missing atom 0
  red with unequal counts by field 0
missing literals 0
missing atoms that spell a numeral 0
green sources 1047
red sources, with the first missing atom of each:
atoms in graph: PASS
```

Per-source lines (one per source of both sets, 1254 in all): the source, the reader's atoms and literals, the graph's, the exceptions by name, matched and missing, and the verdict. Examples from `run/run.out`:

```
pair source 1 | reader atoms 5 literals 1 | graph atoms 5 literals 1 | comment fence closing reader 0/0/0 graph 0/0/0 | matched 6 missing 0 | green
pair source 12 | reader atoms 1 literals 0 | graph atoms 1 literals 0 | comment fence closing reader 3/0/0 graph 3/0/0 | matched 1 missing 0 | green
parser case 1102 tests/parser/current/package_star_spaced.lmx refused by the Reader, code 207: passed over
```

Per set: pair 171 lines (161 green, 10 refused); parser 1083 lines (886 green, 197 refused). Reader totals per set: pair 262 atoms and 228 literals; parser 1808 and 802.

## Negative control

Variant `negative/atoms_negative.lm2` (module `AtomsNegative`, entry `AtomsNegative\run`, expected exit 1 in `negative/rows_negative.tsv`). After the reader's counts, the first atom or literal of pair source 1 (`A`) takes the text `~`, which no graph cell holds. The check must print it as missing and exit 1.

```
pair source 1 | reader atoms 5 literals 1 | graph atoms 5 literals 1 | comment fence closing reader 0/0/0 graph 0/0/0 | matched 5 missing 1 | RED, first missing atom "~" (absent from the graph)
```

Census of that run: `missing 1`, `missing, absent from the graph 1`, `red sources 1`, `red with a missing atom 1`, `green sources 1046`, and the last line `atoms in graph: RED, see the red sources above`. Exit 1. The driver reports `atoms_negative | PASS` against the expected exit 1 (`negative/results.tsv`).

## Refusal cross-check

`probe/crosscheck_refusals.sh` (output in `probe/crosscheck_output.txt`):

- Parser set: 197 records whose expected text in the reference is `REFUSED <code>`; 197 refusals in the run; the same record numbers and the same codes; the difference is empty.
- Pair sources: the 10 rows of `tests/pair-refused.lm2` (numbers 41, 42, 51, 53, 61, 62, 63, 71, 73, 104 with their codes) against the 10 refusals in the run; the difference is empty.

## Findings for the coordinator

1. No missing atom or literal in the 1047 sources, and equal counts by field in each. The Builder keeps every named atom and literal of the Reader's document in these sources.
2. Blind spots, to decide before this counts as the second criterion: 200 unnamed literal cells per side matched by field only (their spelling is not compared); and literal-valued declarations, which the Reader folds into one record before the document is walked.
3. The list named `end` as a possible exception. The grammar keeps it as a field (lines 510, 1730), so it is counted, and no sentence makes it data-less.
4. The fence and the closing mark are grammar exceptions, but neither occurs as an atom or literal here (count 0 on both sides).
5. Comments: 53 cells per side, outside the matching by field.
6. The row in `rows.tsv` expects exit 0. The run passes as it stands.
