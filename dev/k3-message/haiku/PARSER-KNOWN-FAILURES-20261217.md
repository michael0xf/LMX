# Parser known failures: origins and classification (haiku, 17 Dec 2026)

Sources: `lmx-dev/kernel-3/tests/MIGRATION-STATE.json`, the test files, `docs/spec/LMX_grammar.en.md`, `docs/spec/LMX_semantics.en.md`, and the shared log `opus-share/parser_set.log` (opus, 17 Dec). The diffs were computed from the reference by a read-only script; no file was changed for them.

## 1. Origins of the expected texts

- `parser_set` (18 failed): the expected trees are in `lmx-dev/kernel-3/tests/parser-set-reference.txt`, which MIGRATION-STATE.json lists as `HISTORICAL_ORACLE_NOT_APPLICABLE` (source `lmx-dev/old/kernel-2/tests/parser-set-reference.txt`). 1082 of its 1100 cases pass, so the 18 are individual differences, not a failing reference.
- `parser_output`: the `samples` part compares the printed tree of each inline sample with the section of the same name in `parser-output-reference.txt` (`named_text` and `named_structure`, lines 745-773), and its `comment` check (line 204) reads the comment section. That file is `HISTORICAL_ORACLE_NOT_APPLICABLE` (MIGRATION-STATE.json), but in the probe run all samples pass against it (`parts samples 0`), so the historical sections agree with the current printer for them. The `literals`, `records`, `names`, `glued_names` and `declarations` parts carry inline expectations; the failures are there.
- `p0_square_terminal`: inline expectations; no oracle. Its `selectedSourceLiterals` entry lists the offsets of literals migrated from old sources, which is not an expected-text origin.

## 2. The 18 records of `parser_set`

Each record of the reference is `== N path-bytes expected-bytes mode split offset line phase entry`; the mode decides how the source is read (0 whole, 1 split, 2 waiting at offset, line and phase).

| record | file | mode | reference (old form) | printed now | rule | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| 243 | t233_g02_address_group | 0 | `atom "@D"` glued, then `\`, `field` | prefix `@` frame over `D \ field` | 1120, 201 | reference old |
| 244 | t233_g03_address_path | 0 | the same, under `x` | the same | 1120, 201 | reference old |
| 283 | prefix_type_grouped_heads | 0 | head `@(Model)` holding `ptr`; head `[](Model)` holding `items` | head `ptr` with body `:`, `@`, `Model`; head `items` with `:` | 98 | reference old: the source is the kernel-3 form `ptr :@Model` (Astra §3), the reference holds the old head form |
| 288 | prefix_type_literal_count_named | 0 | head `[][]int` | head `[](2)int` | 1122 | reference old |
| 293 | prefix_type_reference_arrays | 0 | head `[][]@@@` for `arr` | head `[](2)@(3)` for `arr` | 1122 | reference old |
| 300 | semicolon_vertical_tail | 0 | a `\` atom between `q w e` and `D E f` | no atom | 1036, 685, 484 | reference old |
| 429 | parts_tokens | 0 | head `long` | head `longText`, the name of the source | source `longText:` | reference stale |
| 430 | parts_tokens | 0 | head `long` | head `longText` | the same | reference stale |
| 481 | resume_chunk_cr | 2 | two fields `x`, `y` | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 495 | resume_chunk_crlf | 2 | the same | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 506 | resume_fence_crlf | 2 | `z`, `q` | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 507 | resume_fence_crlf | 2 | the same | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 508 | resume_fence_crlf | 2 | the same | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 512 | resume_empty_line_crlf | 2 | `z`, `x` with `f(a b)` | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 513 | resume_empty_line_crlf | 2 | the same | the same | 1224 | historical place expectation (measured: the resumed tree equals the full reading) |
| 774 | spacing5_sq_6 (NS 48) | 0 | `Square structure` holding `i` and `]b` | a group `(i)` then the atom `b` | 1110 | reference old |
| 1017 | levels_colon_compact_then_sign | 1 | atoms `\` and `p` for `p@` | atom `p@` | 1120 | reference old |
| 1093 | levels_mix_word_mark_before_step | 1 | a MIX structure `m`, then `\`, `b` | atom `ab@` | 975 | reference old |

Quotations, from the grammar and the semantics document:

- 1036: "A unary operation always touches its operand: `-x`, `++counter`, `counter++`, `@x`, `x@`; neither a space nor a line break may stand between them. A binary operation is separated from both operands by a separator that lets the expression continue: a space, or a line break ... `x := 5`, `a - b`, `a ** b`. `x:=5` and `a-b` are invalid. ... `1 +2` contains the value `1` and a separate unary `+2` form, not addition."
- 1120: "Prefix `@` takes the address of a variable or Structure. Postfix `@` dereferences a pointer. Postfix `@` adjoins its operand like every unary operation: a word (`p@`), a group or a call ..."
- 201: "Attached `@x` and `x@` are prefix and postfix operations; `@ x` does not spell address-of."
- 98: "A **Frame** has a head and a body of fields. ... A colon writes the same form as `f: 1 2`. It separates the head from its body."
- 1122: "A computed TYPE retains its complete source head: `[n]@(m)T` retains written `n` and `m` without numbered template names."
- 1110: "A leading `\` starts from lexical scope: `\field`, `\(2)int\phase`."
- 975: "**A mark inside a word** disappears and the two parts join. For example, `fo{# c}r` gives just the word `for`."
- 484: "A semicolon closes an open short Frame at its current depth."
- 685: "... semicolon completes the current short form at its scan depth."
- 1224: "Resumed reading follows the same rules as reading a full input."
- LMX_semantics 440: "Identical spellings use one shared string with a stable address."

Verdicts in short: nine records follow the rules, and the reference is the old representation (243, 244, 283, 288, 293, 300, 774, 1017, 1093). Two records (429, 430) disagree with the source name, so the reference is stale. Record 283 joins the old-form group: the source is now the kernel-3 form `ptr :@Model` (Astra §3: «явное `:T` обозначает объявление», «двоеточие примыкает к типу»), and the reference holds the old head form. How the builder reads `:T` is the walk's and the builder's concern, not the P0 tree's (opus, 17 Dec). Seven records (481, 495, 506, 507, 508, 512, 513) fail only in mode 2: the unsplit tree equals the reference, and the waiting check compares the stream's internal offset, line and phase with the historical values. Rule 1224 requires the resumed reading to equal the full reading. Measured by the resumed-tree probe (`acb00400a`, window of opus at 23:27, `parser_set-3.log`): the resumed tree equals the full reading in 17 of 17 waiting reads (`tree result 1`); the place expectations (offset, line, phase) differ in 7 reads, and they are historical (the old oracle counted the places differently; CRLF records differ by one offset). Classification: historical place expectation, not a parser defect; the failure count falls from 18 to 11, the list of non-resume records above (opus, 17 Dec).

## 3. `parser_output` (the parts after the input fix)

- `records` (31): fixed by the input `int{ n -5 }` (commit `c5d83d88d`). The spaced form `int{ n - 5 }` is a binary operation (1036), and the old reference prints it as three atoms; the expectation of a record `n` with -5 is kept.
- `names` (41): slot 0 and slot 1 are compared with a description of the name TYPE, not with their TYPE. Identical spellings share one canonical string (LMX_semantics 440), and a value is not its TYPE; the structure check at line 267 compares `Records\value\type_of` with a TYPE. Fixed in commit `8c1fa2cd4`, to be validated in a window.
- `declarations` (50): the samples `int{ n ( - 5 ) }`, `int{ n - ( 5 ) }` and `short{ s - 32768 }` spell the minus with a space, so they are binary (1036), not -5 (503 gives the adjoined form). Written `( -5 )`, `-( 5 )` and `-32768` in `8c1fa2cd4`; the expected values are unchanged. The first failing sample is not yet confirmed: the probe prints it before the code line.
- Parts after `declarations` run only with the probe `0c839b9d9`.

## 4. `p0_square_terminal` (7)

The root has two fields for every label (probe `ec7cc9393`: structure, parent zero, length 2, storage non-zero). A single declaration `v :[3]int` should give one field, and in `resume_chunk_cr` the trailing newline adds no field. The second field is not yet known: the dump that the test prints after `P0/Builder TYPE-head mismatch 7` shows it.
