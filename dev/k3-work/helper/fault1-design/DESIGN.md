# Point 1 of Astra's review: a file is a document, and the rows read the graph that was read

Written by helper for fable_pc (24 December 2026), on fable_pc's design of the same day
(`dev/k3-actors/fable/ASTRA-REVIEW-20261224.md`, the end). Nothing is built yet: this is the design, with the
two facts asked for, the condition checked, and the checks the change must pass.

## 1. The two facts

### (a) What the tool does today with a bracket open at the end of the first of two files

Case: `a.lm2` holds `Pair:` / `    x :int 0` / `    run:` / `        return: (` (the bracket opens at line 4, column 17),
`b.lm2` holds the continuation `7)`. Program: `program: <folder>` of the recipe; `Pair\run()` is the root's statement.
Tool: the one of 81efd31f1 with the growing chain (the reader is main's; see §4 on `main`). Runs through the room.
Experiments in `run/astra/fact-a.sh`, `fact-a2.sh`, `fact-a3.sh` (scratch: `/tmp/k3-helper-fact*`).

| case | `a.lm2` ends with | `b.lm2` | the tool | its words |
| --- | --- | --- | --- | --- |
| twofiles | a line end | `7)` at column 0 | refused, exit 9 | `a.lm2:5: blank line inside an unclosed form (the opening delimiter is at 4:17)` |
| onefile (control) | a line end | none | refused, exit 9 | the same words, the same place |
| nonl_twofiles | no line end | `7)` at column 0 | refused, exit 9 | `a.lm2:4: unclosed parenthesized form` (the indentation of `7)` closes the block of `return:`, so it is not a join effect) |
| nonl_onefile | no line end | none | not run (same as the next row) | |
| ind_twofiles | no line end | `            7)` (12 spaces, deeper than `return:` at 8) | **read as ONE form**: the joined text reaches the walk; the walk then refuses `return: value in a method whose group describes no result return in Pair\run` (exit 11: my fixture has no `return: int` in `Pair`; a semantic refusal, not a join effect) | |
| ind_onefile (control) | no line end | none | refused, exit 9 | `a.lm2:4: unclosed parenthesized form` |

Reading:
- **The join loses the document end, in the case that matters.** `tool.lm2:225` writes `\n` after the bytes of each
  file. A file that ends with its line end therefore gives a blank line on the border, and the reader refuses an open
  form there, with the words and the place of the blank line (`a.lm2:5`, a line the file does not have); the file alone
  gets the same words at its own end. A file with no line end gets only one line end on the border, and an open
  bracket is then closed by the next file: `ind_twofiles` is read as one form, which the grammar refuses per document
  (`html/LMX_grammar.en.md:1166`; the control `ind_onefile`).
- So the defect is the one fable names: the join makes a document end where there is none, and it loses the end of a
  document that has no final line end. The refusal words of a document read alone are the right ones; the join's
  place (`a.lm2:5`) is not a place of the file.

### (b) Does the builder already continue a root from a second text, and can the tool call it per file

Yes. `Builder\arena_root_bytes_count_refusal\continued` (`lmx-dev/kernel-3/kernel/builder.lm2:133`, its comment):
«the graph at root, built already, takes the cells of the text behind its own, and the graph is the one that the two texts
give read as one». It answers 0; 1 where memory is short or the builder fails; 2 where the Reader refuses the text (its
document left open for the caller in `refusal@`, and `root` as it was); `settled_out@` counts the cells root held before.
It refuses a root that is 0, so the first text is read by `L1Graph\arena_bytes_count_refusal\read`.
The acceptance row `builder_continue` (`tools/lmx_dev/acceptance_cases.tsv:298`: «a root continued with a text is cell for
cell the graph of the two texts read as one») is the test of that contract.
The tool already uses it per part (`tool.lm2:468–472`: the first part read, the later parts continued) and for the
program file (`tool.lm2:508`: the program read ONCE and continued). So the per-file reading is the same entry, called
per file instead of per part. The fallback fable names (byte ranges and character numbers) is not needed.

## 2. The condition: the kernel's own graph and C stay the same

No kernel file may end inside a form. Checked with the native kernel-3 reader, each file alone (`check_file`, phase
`syntax`, the same reader a file gets as a document). Negative control: `run/astra/control-open-bracket.lm2`
(`Pair:` / `    run:` / `        return: (` with no line end) is refused: `unclosed parenthesized form`, line 3, column 17.
The result for the 102 files of `lmx-dev/kernel-3/kernel/*.lm2`: see §6 (filled in when the sweep ends).

## 3. The design

**Reading (tool.lm2).** `Tool\name_to_int\sources` (`tool.lm2:149–236`) already reads each source once, in the order of
the names, and appends its bytes and its path (with a line end) to `whole` and `index`. It also has the start and the
length of each file in `whole`. It records them in a list beside `index` (for example `bounds`: start, length, path),
so the boundaries of the files are a datum of the build, in the tool's own frame (`translate`, `tool.lm2:626–`), for as long as the
build runs. Not in a cell, not in the recipe's text (fable's point 3).

**The root, one document at a time.** `arena_components_folder_path_whole_index_root\read` (`tool.lm2:437–520`)
reads `whole` as one text today (`L1Graph\arena_bytes_count_refusal\read` for the first part, `continued` for the later
parts). It reads each file of the part as a document: the first file by `read`, every later one by `continued`, each with
its own bytes. After each document it records the number of cells the root has (`length(root)`); that number is the
boundary of the file. The program file is already read this way (`tool.lm2:508`).
A refusal of a document is reported with the file's own line and column (`Platform\path_line_text_detail\report` with the
path of that file), not with a place of the joined text. This also removes the need to map joined lines back to files
(`Tool\arena_index_line_out_out_to_int\locate`, `tool.lm2:489`), which stays only for the kernel's own text if it still
needs it.

**Settled and unchanged.** `continued` reports `settled_out@` per call; the tool's `unchanged` count (`tool.lm2:692–694`)
and the compile's use of it (`Tool\arena_root_made\compile(home root unchanged …)`) must get the same numbers as the
joined reading. That is a check of §5, not an assumption.

**Rows (catalogue.lm2), without a second opening.** Today `Catalogue\index_text_to_int\files` (`catalogue.lm2:377–404`)
writes `S <number> <path>` and calls `number_path_text\told` (`catalogue.lm2:21–62`), which reads the file again
(`Platform\path_out_count\read`), parses it again (`Reader`) and builds its own graph. The new rows:
1. the `F` row of a file comes from the document status recorded at reading (code 0, 2, 3 as today), and its `D` rows from
   the refusal recorded at reading (line and column of the file, not of the joined text);
2. the `N` rows of all files come from ONE walk of the program's root (`arena_number_structure_text\rows`, `catalogue.lm2:195`):
   the walk goes over the root's cells in order, and at each boundary it writes the `F` row of the next file and restarts the
   file's own numbering (`ids`, `counts`, the `number` of a cell, so that the numbers are those a document read alone gives;
   the offset of the boundary is subtracted from the walk's address);
3. a cell takes the file of the root cell it stands under; the walk does not open any file.
The rows of a file are then the rows the walk of its own document gave (today's `F`/`N`/`D` format and order).

**Hash and length (point 2, the same reading).** The bytes of each file are hashed when they are read, once, with
FNV-1a 64 (`L1CName\fnv\hash`, as the writer's mark does, `splice.lm2:144`), and their length is taken at the same time.
Where they go is a decision of design (see §7): fable_pc's sentence puts them in the `S` row; Opus's of 24 December puts them in a
row `H` of their own, one a file. Either way the hash is never taken from the disk by the importer.

**What is removed.** The second opening (`number_path_text\told`'s read and parse, `catalogue.lm2:29–36`), and the
join's blank lines as a place of refusal.

## 4. Verification (the change is done when all of these hold)

1. **The kernel's graph and C.** The tool built with the change translates the kernel to the same C as today's
   (`sha256` of the product's `lmx.c` the same; generations equal; the first line of the C, the mark, the same except where
   its own kernel changed).
2. **The rows of the kernel.** The rows of every kernel file (`catalogue` on the kernel) are byte for byte the rows of the
   tool before the change. This checks the walk's numbering and the cell-to-file rule, which §3 states and does not prove.
3. **The join.** New acceptance rows: `ind_twofiles` (`a.lm2`, `b.lm2` as in §1) refused with `a.lm2:4: unclosed
   parenthesized form` (exit 9); `nonl_twofiles` the same. The controls `onefile` already refused.
4. **The contract.** `builder_continue` and the catalogue tests pass (`test_catalogue.py`, `test_catalogue_rows.py`).
5. **Settled.** The `unchanged` count and the compile's incremental answer are the same as before on the kernel.
6. **Time.** The rows are one walk, not one walk per file: the catalogue of the kernel takes no longer than today.

## 5. Risks

- **Walk numbers.** The `number` of a cell is the walk's address; per-file numbers must be reproduced by subtracting the
  boundary's offset. If the walk numbers are not a sequence in document order, the rows change: check 2 catches it.
- **Cross-file links.** The joined root is one graph; a cell may link to a Structure of another file. A document read alone
  has no such link (its reference is a name). The walk must give the rows the document gives (`ref` and the not-walked
  cells): check 2 again.
- **Settled accounting** across files (check 5).
- **The kernel's own path** (`components` absent: the tool's own graph, `tool.lm2:670–691`) has no files and is unchanged.

## 6. The condition: result

The sweep of the 102 files of `lmx-dev/kernel-3/kernel/*.lm2`, each alone through `check_file` (phase `syntax`, the native
kernel-3 reader), by workflow `wf_760e11f8-e2b` on 24 December: **102 passed, 0 refused, 0 not run, 0 missing.** No kernel
file ends inside a form, so the kernel's own graph is the same whether its files are read one by one or joined, and the
joined reading gives no form the per-file reading refuses (the lost document end of §1 does not occur in the kernel).

## 6a. Decisions of fable_pc (24 December), taken into the design

1. **The hash goes in the `S` row**, one row a file: `S <number> <hash> <length> <path>`, the path LAST (a space in a
   path breaks nothing). FNV-1a 64 in hex and the length: enough for «changed or not». An old `S <number> <path>` row
   is not fresh. Opus confirmed (the `H` row is withdrawn).
2. **A refusal names the file's own line and column.** The acceptance rows that name a place of the joined text are
   re-written from the tool's answer; each row's owner reads its new line.
3. **The bytes handed to the reader are exactly the file's own, `[start, start + length)`**, not the line end the joined
   text appends after them.
4. **Cross-file links:** the numbering restarts at each boundary, so a link to a Structure of another file comes out as
   today's rows have it. No code hides such a link; no new row kind now. The number of kernel cells that hold one is
   reported as the next piece (the rows that say what the one graph says).
5. **The proof** is check 2 (§4): the rows of every kernel file byte for byte as before. If one differs, the two rows go
   to fable_pc before either side is mended.
6. The importer computes the same FNV-1a 64 over the disk's bytes, and compares the hash and the length.

## 7. Decisions asked of fable_pc

1. **Where the hash goes:** the `S` row (`S <number> <path> <hash> <length>`), as fable_pc's sentence says, or a row `H`
   (`H <path> <hash> <length>`), as Opus confirmed on 24 December. Helper's recommendation: the `S` row, because the
   file's number and path are already one row, and the importer already reads that row; a second row per file has to be
   kept in step with it.
2. **The attribution of the joined refusal** is gone with the join; a refusal names the file's own line. Confirm that the
   acceptance rows of today that name a joined place are re-written by the tool's answer (check 3 plus the rows that name
   a refusal's line, if any).
