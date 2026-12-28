# Programs of ranks 5 and 15 (NOT-WRITTEN-228), for opus

Source: finder run table `dev/k3-work/astra-web/books/CHECKS-225-all.tsv` (columns `interpreter_221/222`, `translator_221/222`) and `STATEMENTS.tsv` (book line). No program was re-run. Read only; the programs are in `dev/k3-work/astra-web/books/`.

Requested by: examples (cross-session message, 28 Dec).

## Rank 15 — DIRECT, "This kind of path step is not written yet" (translator road)

The rank-15 count in `dev/k3-work/finder/NOT-WRITTEN-228.tsv` is 3. The run table gives exactly 3 programs with this text.

| # | program | run column with the text | book line | book statement (STATEMENTS.tsv) | path-step line (verbatim, program line) |
|---|---|---|---|---|---|
| 1 | `s0405/01a.lm2` | translator_221, translator_222 | html/LMX_semantics.en.md:426 | A type group remains a dense `[2]int` under the name `int`: values are contiguous, and element names come from `address → name`. | line 8: `Object\int[1] := 7`; line 9: `return: Object\int\limit` |
| 2 | `s0405/01b.lm2` | translator_221, translator_222 | html/LMX_semantics.en.md:426 | (same as #1) | line 8: `Object\int[0] := 7`; line 9: `return: Object\int\limit` |
| 3 | `s3085/02a.lm2` | translator_222 (`read in Probe\run`) | html/LMX_semantics.en.md:3091 | Mutable callable occurrences and their contexts are copied normally; only the admitted reusable implementation … | line 12: `local\x := 9`; line 13: `return: local\read()` |

## Rank 5 — LETTER, "a path that names no one value is not interpreted yet" (interpreter road)

The text is in `interpreter_221` or `interpreter_222` of the run table. The table has **17** such programs. The finder count for rank 5 is **9**, and I could not reproduce that 9 from the run table: `NOT-WRITTEN-228.tsv` names no program list for rank 5 and says only "shortest example `s0405/01a.lm2`". Each row below shows which column carries the text, so opus can pick the 9 that 228 counted.

| # | program | run column with the text | book line | book statement (STATEMENTS.tsv) | path-step line (verbatim, program line) |
|---|---|---|---|---|---|
| 1 | `g0653/01b.lm2` | interpreter_221 and _222 | html/LMX_grammar.en.md:667 | This only happens when word characters touch the mark on both sides. At a word boundary, after a space, before … | line 6: `return: Doc\count` |
| 2 | `s0296/01b.lm2` | interpreter_221 (interpreter_222 = 10) | html/LMX_semantics.en.md:300 | The group `S: int: x := 10, y := 20` remains a named `int` field containing a dense `[2]int`. | line 5: `return: S\x` |
| 3 | `s0405/01a.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:426 | A type group remains a dense `[2]int` under the name `int` … | line 8: `Object\int[1] := 7`; line 9: `return: Object\int\limit` |
| 4 | `s0405/01b.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:426 | (same as #3) | line 8: `Object\int[0] := 7`; line 9: `return: Object\int\limit` |
| 5 | `s0476/02b.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:487 | An ordinary nested `Model:` remains a Structure; its head alone declares no variable of type Model. | line 9: `return: Holder\x` |
| 6 | `s0983/01b.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:985 | A modifier such as `const`, `context`, `required`, `immutable` or `independent` preserves the root declaration … | line 6: `return: n + D\n`; line 10: `return: D\read()` |
| 7 | `s1913/03a.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:1933 | A visible structure name on its own yields a **link**. | line 8: `Source\x := 17`; line 9: `return: Alias\link\x` |
| 8 | `s1913/03b.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:1933 | (same as #7) | line 8: `Source\x := 11`; line 9: `return: Alias\link\x` |
| 9 | `s2499/02a.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:2512 | The `copy` syntax stays in the source graph; the surrounding namespace consumes the operation's result … | line 10: `Original\x := 7`; line 11: `return: Copied\x` |
| 10 | `s2499/02b.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:2512 | (same as #9) | line 10: `Original\x := 7`; line 11: `return: Copied\y` |
| 11 | `s2542/01a.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:2555 | Existing destination fields are never an implicit source or model. | line 12: `return: Combined\y` |
| 12 | `s2542/01b.lm2` | interpreter_221 and _222 | html/LMX_semantics.en.md:2555 | (same as #11) | line 12: `return: Combined\x` |
| 13 | `s2986/01a.lm2` | interpreter_222 (interpreter_221 = "the address of what …", another text) | html/LMX_semantics.en.md:2992 | Blank lines appear only at intended complete document-root boundaries. | line 15: `return: length(restored\Row)` |
| 14 | `s2986/01b.lm2` | interpreter_222 (interpreter_221 = "the address of what …") | html/LMX_semantics.en.md:2992 | (same as #13) | line 15: `return: length(restored\Row)` |
| 15 | `s3320/02a.lm2` | interpreter_222 (interpreter_221 = "a place of this TY …") | html/LMX_semantics.en.md:3333 | EOF closes the final ordinary block; blank physical lines are used only where full block closure is intended. | line 6: `return: length(doc\Row)` |
| 16 | `s3320/02b.lm2` | interpreter_222 (interpreter_221 = "a place of this TY …") | html/LMX_semantics.en.md:3333 | (same as #15) | line 6: `return: length(doc\Row)` |
| 17 | `s3387/01a.lm2` | interpreter_222 (interpreter_221 = "a place of this TY …") | html/LMX_semantics.en.md:3395 | An explicitly chosen provider takes URI and bytes and returns transport failure or admission status. | line 9: `return: message\units > 0`; line 16: `return: Local\deliver("https://archive.example.org/inbox/save" payload)` |

## Notes

- Rank-5 path-step lines are the lines with a backslash path; the step through a group or element name is the `\name` part (e.g. `\x`, `\Row`, `\read()`, `\int`).
- Rank 15 #3 (`s3085/02a`) has `local\read()` and `local\x`. Its translator_222 text names `read` in `Probe\run`.
- `g1138/01b.lm2` has the text "every method is walked … the graph has no text to compare … This kind of path step is not written yet" in translator_221/_222 (rank 15 wording inside a longer refusal). It is NOT in the 3 of rank 15 in the 228 count, so it is left out of the table above; add it if opus counts it.
- The book-line numbers come from `STATEMENTS.tsv`. #1 cites `LMX_grammar.en.md` (not `LMX_semantics.en.md`), so its line is given in that file.
