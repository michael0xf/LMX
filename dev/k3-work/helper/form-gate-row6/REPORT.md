# Form gate, row 6: judgement of the flagged files

helper, 24 December 2026. Base: join203 `e5183b3b1`. The ten flagged files are byte-identical to the daily's `src/` layout and to `main` (`81c5af320`), at the same lines. Every number below was read or measured by helper; the attack pass (workflow `wf_7f2ae8c9-474`, nine agents) is the source of the per-line verdicts and was checked line by line by its own attack step.

## 1. What row 6 forbids

- `docs/spec/L2_L3_CODING_INSTRUCTION.md:259`: row 6, "A fixed limit of a table, a depth or a rank | Storage sized from the count"; line 252: "Refused in src/". Introduced by `5f6702df3` (6 Dec).
- `CORE.md:64`, rule 7: "Sizes come from counts. Fields, formals, methods, paths and depths have no fixed limit. The number of axes of an Array is bounded by size_t." (the same on join203 and on main).
- `html/LMX_semantics.en.md:3262`: "Neither branch depth nor index size has a language-defined finite maximum; an implementation checks real resource limits instead of overflowing its representation."
- `dev/k3-actors/fable/FIRST-BUILD-20261222.md:32,43`: "A fixed limit stands in src/…", "Missing: the room sized from the count".

The gate's own rule (`lmx-dev/kernel-3/tests/form_gate.lm2`, join203) has three kinds:

- (a) an array extent in a TYPE word, `name :[N]T` (lines 739–740, return 6, "extent_in_word");
- (b) `table = allocate(count, sizeof)` with a count of two or more, not reassigned, indexed by an index the gate cannot prove below the count (245–260): "a table for a number of places that an index may pass" (to be judged);
- (c) a comparison of a name that holds a depth, level, rank or nesting with a number of two or more (261–270): "a depth, a level, a rank or a nesting bounded by a number".

What the book says is that depths and sizes have no language-defined finite maximum. So "a fixed limit" in row 6 is a question of whether a program can reach a ceiling at a place, not whether a number appears in the text.

## 2. Verdicts

Classes used:

- **R**: the gate's rule is too narrow for this place. The place is bounded by a mask, a guard, a literal list or a literal count of places; no program reaches a ceiling. The fix is a judged-list line, not a source change.
- **S1**: a source fault that a text-only mend fixes with the same C. Proved in section 3.
- **S2**: a source fault whose fix changes the C (a count-sized form or a cycle check).
- **M**: a real ceiling that the gate does not flag as row 6 (a gap in the gate).

Totals of the attack pass: 44 items, R 21, S1 2, S2 12, M 9.

### 2.1 The ten flagged files

Kernel (five files, 17 gate rows at `e5183b3b1`):

| file:line | place | verdict | reason |
| --- | --- | --- | --- |
| `kernel/printer.lm2:917` | `reader memo` (1024 lines) | R | direct-mapped cache; the index is `& 1023U` (935), always below 1024; a miss computes the answer again (939–950). Judged reason should cite the mask. |
| `kernel/catalogue.lm2:409` | `table` (CRC-32, 256 values) | R | index `& 255U` (427); the fill runs `k < 256U` (413). |
| `kernel/interpreter.lm2:1553` | `depth` (alias expansions, 16) | S2 | a chain of 17 aliases is refused silently (`return 0`), so a legal word reads as naming no TYPE. The cure is a cycle check instead of the count; the C changes. Medium confidence. |
| `kernel/numbers.lm2:156` | `source` (4 ints = one 16-byte record) | R | literal offsets (159–161); the read is the TYPE's 16 bytes. |
| `kernel/numbers.lm2:178` | `scratch` (96 ints) | R | the largest int written is 83 (digits 0–33, coefficient 40–73, record 80–83). The reader's "width of the decimal TYPE" reason is wrong; the judged reason should give 83. |
| `kernel/numbers.lm2:343` | `scratch` (48 ints) | R | the largest int written is 41 (record 0–3, digits 8–41). |
| `kernel/interpreter_numbers.lm2` | eleven rows (see below) | S1 ×2, R ×9 | see below |

Within `interpreter_numbers.lm2` (11 gate rows; the reader's twelfth item duplicated `applied\made` and was dropped): `pairs :[26]@char` (336) and `wholes :[28]@char` (340) are S1, because the count is the length of a literal list and `:[]T [list]` is the committed form (`docs/spec/ARRAY_STORAGE.en.md:72`). The other nine are R: `made :[64]` and `actuals :[3]`/`[2]`/`[1]` at 267, 268, 131, 132, 110, 112 (the methods reached take two formals or fewer, and only the used indices are written); `numeral :[64]char` (139: the longest numeral is 34 bytes with the NUL); `path :[128]char` (65: at most 42 characters); `failed :[64]byte` (77).

Tests (four single-row files, plus `sljit_emit`):

| file:line | place | verdict | reason |
| --- | --- | --- | --- |
| `tests/interpreter_parent.lm2:55` | `three` | R | an address only: passed to the interpreter as a pointer, no index. |
| `tests/interpreter_steps.lm2:58` | `names` | R | the one index is 1, inside a program text (line 84), below the two places. |
| `tests/native_row.lm2:66` | `rows` (five) | R | steps 0–4 are below the count; `find` refuses 5 and beyond (`calls.lm2:42–43`). |
| `tests/service_text.lm2:47` | `tally` | R | literal indexes 4–6 and named tallies 0–3; the zeroing loop stops below 8. |
| `tests/sljit_emit.lm2` | 13 gate rows | see 2.2 | — |

### 2.2 `tests/sljit_emit.lm2`

The gate flags 13 rows in this file: nine depth comparisons (320, 464, 867, 1907, 2145, 2221, 2320, 2342, 2873), two rank (2789, 2851), one level (3035) and one table (`s`, 1735). The reader's list has 23 items. Of the flagged rows, eleven are S2 (the nine depths, 2851 and 3035) and two are R (2789, 1735). The reader's other items are nine M (1212, 1348, 1459, 1754, 1852, 2073, 2451, 2478, 2883), which the gate does not flag, and one R not flagged (2845). The M items are real ceilings: a method with more than 64 locals in scope is refused with 15 (1212–1213); a method with a fifth formal is not compiled (1754–1755); a path of more than 33 cells is refused with 15 (2073–2074). Whether row 6 covers them is the lead's call; their cures are count-sized (S2 class).

### 2.3 The other S2 items

`kernel/interpreter.lm2:1553` is the only S2 in the kernel. The other eleven S2 items are all in `tests/sljit_emit.lm2` (listed in 2.2).

### 2.4 Corrections the attack pass made

- Citation slips, none of which changes a verdict: `numbers.lm2:515` is the room line (the allocate is at 516); `interpreter.lm2` runs 1542–1583 (not 1579); `sljit_emit.lm2` 'up := up + 1U' is at 1885 and 'return: 0' at 1886; the 2845 write is `indices[rank - 1U]` at 2853.
- Fable's note rows that no longer hold at `e5183b3b1`:
  - `interpreter.lm2:2855` (`state\frame\depth`, limit 250): in join203, 2855 is `if: what = Builder\cells\call`; no finding.
  - `catalogue.lm2:361` (chain of parents, limit 64): from commit `0437c5044`. Since `1df1a8fcc` the chain is a stack that doubles (capacity 64U at 369, growth 376–385). No M item at BASE.
- A latent gap that is not in any current text: a copy of the old chain text with the counter renamed from `depth` to `n` passes the gate with exit 0. The gate matches only the words depth, level, rank and nest (`form_gate.lm2` 466–478), and the table rule accepts a `while` bound as proof without asking whether the loop exits early.

## 3. Proof of the S1 mend

The mend (`interpreter_numbers.lm2`, lines 336 and 340): `pairs :[26]@char [` becomes `pairs :[]@char [`, and `wholes :[28]@char [` becomes `wholes :[]@char [`. The sources of the case differ in those two lines only, and `ai_message` passes on the mended tree.

Comparison, and why not the obvious one. The tool writes a changed kernel by walking every method; its output then says "every method is walked, for: … the kernel of the graph is not the program's own". The unmended tree's product (the acceptance run of `ai_message`) does not take that path: its tool output shows no walk line, so it is not a like-for-like comparison. The like-for-like control is a copy with the same code and a text of the same length, taken through the same walk:

- Control 2 = the unmended code with four bytes removed from a comment (the text is then 4379816 bytes, the same as the mend's).
- Result: control 2's `lmx.c` and the mended `lmx.c` (2,515,532 bytes each) are identical on every line except line 2, the text stamp, whose hash differs (`b090be…` against `49b4ff…`).
- A control of a different length (a comment appended, 4379959 bytes) differs from the mend in the two arena-end constants (`system_end` 714U/713U and `kernel_end` 710U/709U), which follow the text's size. So the lengths must match, and they do in control 2.

Conclusion: the mend keeps the generated C. The reader's claim (byte-equal except line 2) holds, with the length caveat above.

Scripts: `proof/mend_proof.sh`, `proof/mend_control.sh`, `proof/mend_control2.sh`.

## 4. Since when

- Row 6 of the spec: `5f6702df3`, 6 Dec. It predates every flagged text.
- The gate's wording and program: `7599a7c53` (21 Dec, `form_gate.lm2` first appears); `3d6429270` (22 Dec, "to be judged"); `57f6ca691` (22 Dec 03:09, the earliest row-6 wording anywhere); `6e4f8a227` (22 Dec 03:38, the lmx-dev wording "a depth, a level, a rank"); `5f237196f` (22 Dec, the judged list first appears).
- The flagged texts, earliest occurrence: `numbers.lm2:156` (`4U`, 20 Dec, in `dev/k3-work/helper`, `7238fa41e`); `tally` (23 Dec, `54c1f8648`); the scratch sizes `96U`/`48U` (24 Dec, `8e823bacf`, `dev/k3-work/mac-numbers`); the table `256U` (24 Dec, `e11a2f87f`, `dev/k3-work/helper`); the `wholes`/`pairs` texts (`c3282ae20`; the flagged lines moved within the file by `72a6c2f31`).

So every flagged text postdates the spec row. The gate's wording (22 Dec) is newer than `numbers.lm2:156` (earliest occurrence 20 Dec) and older than the `tally` (23 Dec) and the scratch and table sizes (24 Dec) that the gate flags now.

## 5. Cost, and what batching would need

Measured by helper today, with the daily gate product, one start per file: a start with no file takes 5.39 s and 134,852 KiB; a file takes 4.8–7.0 s and about 135 MB. The start dominates: the product reads its 4.4 MB `lmx.lmx` and builds the graph at every start. The daily's 2616 s for 795 pieces is about 3.3 s a piece.

What a batched gate would need (design only; the change itself is for later):

1. The gate program takes its files as launch values, as `lmx-dev/kernel-3/tests/syntax_check.lm2` does ("the launch values after the name of the program are the files, one or many"), or reads a list named by an environment variable. One start then reads every file.
2. A loop in the gate's run over the files, each in an arena of its own, released after the file, so memory does not grow with the count.
3. One answer block per file, with the same lines as today's output (`### <n> <file>`, then its findings), so the wrapper's parsing and the judged list stay as they are.
4. The test flag (`LMX_GATE_TEST`) is per file: either two lists (src and tests) or a prefix per entry. The BANNED list is read once.
5. A refusal of one file is that file's own answer and does not stop the others: the block carries its code; the program exits 0 when every file is clean and 1 when any finding was made.
6. The wrapper calls the product once for the src list and once for the tests; the judged-list logic is unchanged.

Expected: one start (about 5.4 s) plus the gate's own work for each file. That work was not measured separately (the per-file runs are within the start's time), so it is small. The estimate of "a minute" in the request is consistent with this.

## 6. Open items

- M (9 items): the lead decides whether row 6 covers counts of locals (64), formals (4), path cells (33) and similar. Each has a count-sized cure (S2 class).
- S2 (12 items): these change the C. They are not mended here. The depth at `interpreter.lm2:1553` needs a cycle check, not only a larger number.
- R (21 items): judged-list lines are drafted in the result of workflow `wf_7f2ae8c9-474` (its result file holds the `mend` field of every item). They are not written into `tests/form-gate-judged.tsv`, which is the lead's file.
- Not verified by helper line by line: the S2 analysis (medium confidence), and the nine M items individually.
- The reader that should have measured the batching cost returned no items; the measurements in section 5 are helper's own.

## Update, 24 Dec (Opus: the S2 and the exit 24)

- S2 at interpreter.lm2:1553 (alias limit 16): replaced by a cycle check with no number; patch and cases in alias-cycle/ (see its README). Lines of the sljit S2 items still wait for sonnet.
- M sites (nine): all silent, lawful per the book in most cases: M-SITES.md.
- Exit 24: a return of the TYPE int in CODE, translated as the TYPE record address; the translator should refuse it by name, exit 11: return-line/ANSWER.md.
- Judged lines (not written into tests/form-gate-judged.tsv): judged-lines.tsv. interpreter_numbers.lm2 (extent_in_word) cannot be excused by the list.
