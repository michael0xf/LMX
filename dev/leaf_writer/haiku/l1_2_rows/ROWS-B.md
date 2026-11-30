# ROWS-B: twelve rows of the L1.2 set, lw12g against pwc02

Request: OPUS-HAIKU-L1-2-ROWS-20261130-02. Read only: no build, no run.

Compared: `build2/opus-lw/lw12g/graph-partN/graph-rows/<row>.{verdict,log}` and `<row>/{interp.log, native/, forced/, record.txt}`
against `build2/opus-pw/pwc02/graph-partN/graph-rows/<row>...`; the programs `selfbuild/tests/graph/<row>.lm3` and `<row>.expected`;
the norm `dev/leaf_writer/opus/l1/OUTCOMES-L1-2.md`. Built sources: `build2/opus-lw/stage-lw12g/src/l2src/` (cited as "stage").

## Classes

- (A) the change is one the list predicts (canonical print, no suffix, `char` as a number, a value-less leaf).
- (B) the interpreter passes in lw12g and the native or forced emit fails.
- (C) the interpreter answer or state changed in a way the list does not predict.

Counts: **A 3, B 3, C 6** (12 rows).

| row | part | class |
| --- | --- | --- |
| bridge_explicit_wide | 3 | A (native compile defect also present) |
| construction_shape_presence | 3 | A (native emit refusal not predicted, flagged) |
| declared_model_interface | 3 | A (interp unchanged, native emit refusal not predicted, flagged) |
| c6_call_argument | 4 | B |
| c6_sub_argument | 4 | B |
| formal_quoted | 4 | B |
| select_operator_u8 | 2 | C |
| path_write_double_field | 3 | C |
| frame_place_double | 4 | C |
| sc_typed_place_unsigned | 3 | C |
| sc_typed_place_char | 4 | C |
| sc_typed_place_wide_copy | 4 | C |

## Facts shared by several rows

1. **Native compile error on a present leaf.** `p.c:NNN:28: error: invalid type argument of '->' (have 'LmxScalarLiteral')`.
   Seen in `sc_typed_place_unsigned` (p.c 168, 183), `sc_typed_place_char` (168, 183), `sc_typed_place_wide_copy` (168, 183),
   `bridge_explicit_wide` (378, 401), `path_write_double_field` (334), `frame_place_double` (363, 405).
   The emitted line is `free((((void *)l2_lit2 -> text)));` (`p.c` 168). The emitter line that writes it is stage
   `l2_graph_tool.lm2:160`: `c.free((cast: (@: void) l2_lit%zu\\text))`. The literal is declared by value on stage line 156
   (`LmxScalarLiteral: l2_lit%zu`; `p.lm1` line 149 `LmxScalarLiteral: l2_lit2`), so `\text` becomes `->` on a value.
   This is the present-leaf branch of the stage emitter (lines 143–163), not my R3/R10 code.
2. **Silent native emit refusal.** `native/emit.log` and `forced/emit.log` end with `graph: emit answered 5`
   (printed by `lm_graph_emit_file`, stage `l2_graph_tool.lm2:2983`). No line says what was refused. The emitted `p.lm1`
   stops after the reservation of one node (`@: void l2_gvN 0`), and no statement of that node is printed.
3. **Walker status codes** (`dev/leaf_writer/opus/l1/tree1c/tools/build.lm2`): `LMX_WALK_INVALID` 1,
   `LMX_WALK_NOMEM` 3, `LMX_WALK_NAME_CONVERT` 3, `LMX_WALK_NAME_INTERPRETER` 4, `LMX_WALK_UNSUPPORTED` 5,
   `LMX_WALK_THROWN` 8. So an answer of 11 is `THROWN + NAME_CONVERT`, and an answer of 1 is `INVALID`.

---

## 1. select_operator_u8 — (C)

- verdicts: lw12g `exit 1`, interp FAIL, native FAIL, forced FAIL, answer 4. pwc02 `exit 0`, all PASS, answer 4.
- program: `f(1 + tick())` with `fn f (u8: a)`; `tick` adds 1 to `Observed\seen`. The program comment pins today's admission:
  the pair is refused before the evaluation, so `tick` never runs.
- quoted differing line (interp, AFTER state): lw12g `        int: seen 1`, pwc02 `        int: seen 0` (line 26 of `interp.log`).
- observed: `seen 1` (tick ran), `r 0`, answer 4. The body of `f` did not run (`r` is still 0).
- expected (`.expected`): `int: seen 0`, `int: r 0`.
- where the interp log refuses: the log has no refusal line. The refusal is at the call's admission of the value-less `u8`
  formal, after the argument `1 + tick()` was evaluated and before the body of `f`.
- predicted? No. The list predicts a value-less `u8` leaf and a refusal only where the program reads a number; this program
  never reads `a`, and the change of evaluation order is not in the list.
- native and forced: no compiler log; the emit refuses, `p.lm1` stops at `@: void l2_gv43 0` in both (first error line: `graph: emit answered 5`).

## 2. bridge_explicit_wide — (A), with the native compile defect

- verdicts: both builds `exit 1`, interp FAIL, native FAIL, forced FAIL, answer 3 (the baseline already fails; the answer is the same).
- quoted differing lines (interp, BEFORE and AFTER):
  `-size_t: r 0U` / `+size_t: r 0`; `-    size_t: n 3000000000U` / `+    size_t: n 3000000000`.
- predicted: the canonical print of an integer row has no suffix (OUTCOMES: "целые строки — десятичное число без суффикса").
- native: `CC.log` first error `p.c:378:28: error: invalid type argument of '->' (have 'LmxScalarLiteral')` (fact 1).
- the reason of the baseline FAIL is not analysed here; the verdict is the same before the change.

## 3. construction_shape_presence — (A), native emit refusal flagged

- verdicts: lw12g `exit 1`, interp FAIL (answer `ok`), native FAIL, forced FAIL. pwc02 `exit 0`, all PASS.
- quoted differing lines (both printed states):
  `-if: 0 ((deferred) (qualified) (null_ref) (chars ((char x 'a') (char y 'b'))))`
  `+if: 0 ((deferred) (qualified) (null_ref) (chars ((char: x 97) (char: y 98))))`.
- predicted: `char` printed as a number (OUTCOMES: "печать `char: c 97`"). The `.expected` pins the spelling `'a'`, so the interp FAIL comes from that.
- not predicted: native and forced emit refuse (`exit 5`). `native/p.lm1` stops at `@: void l2_gv56 0`; pwc02 emits the same
  node as `l2_gv56: (cast: (@: void) lmx_graph_lmx(l2_g, 0, 1U))`.

## 4. declared_model_interface — (A), native emit refusal flagged

- verdicts: lw12g and pwc02 both `exit 1`, interp FAIL (answer `ok`), native FAIL, forced FAIL. The interp logs are identical.
- program: `FactModel(char: y; int: x; fn: test () int (return: touch()))` — a value-less `char` in a model. This is the
  predicted case (a leaf without a value; `required` does not skip it). The interp output shows no change.
- not predicted: pwc02 native emit ok (`42 checks, 0 roots`); lw12g native and forced emit refuse (`exit 5`), `p.lm1` stops at `@: void l2_gv29 0`.

## 5. path_write_double_field — (C)

- verdicts: lw12g `exit 1`, interp FAIL, answer 11. pwc02 `exit 1`, interp FAIL, answer 4.
- quoted differing lines (interp): `-    Values: (double d 0.5)` / `+    Values:` `+        double: d 0.5` `+    end: Values` (predicted print);
  `-graph: run answered 4` / `+graph: run answered 11`; `-l2_eternal_driver: exit 4` / `+l2_eternal_driver: exit 11`.
- program: `shared\Values\d := 2.5` (a literal right-hand side). expected: `Values: (double d 2.5)`.
- observed: `d` keeps 0.5 (the write did not happen); answer 11.
- where the interp log refuses: at the store of the literal into the leaf place. A literal has no SOURCE
  (`lmx_walk_value_lit` clears the value and sets no `source_type`; stage `lmx_walk_values.lm2` lines 925–947).
  `lmx_walk_leaf_store` (stage `lmx_walk_values.lm2:528`) returns `THROWN + NAME_CONVERT` when the source is 0.
- predicted? No. The norm says a contextual literal takes the place's type, and the base store admission does this for other
  places (`lmx_walk_value_store_place` comment: "a contextual literal takes the place's type"). This refusal comes from my walker
  code (open item U5 in NOTES.md). The core's `lmx_graph_leaf_store` gives the same code for the same case.
- native: `CC.log` `p.c:334:28` (fact 1).

## 6. frame_place_double — (C)

- verdicts: lw12g `exit 1`, interp FAIL, answer 1. pwc02 `exit 1`, interp FAIL, answer 4.
- quoted differing lines (interp):
  `-    Values: (double r 0.0)` / `+    Values:` `+        double: r 0.0` `+    end: Values` (predicted print);
  `-sub: set (double: d)` / `+sub: set (double: d 0.5)` (the formal's default printed as a leaf value);
  `-l2_eternal_driver: exit 4` / `+l2_eternal_driver: exit 1`.
- program: `d := 2.5` on the formal place `d`, then `shared\Values\r := d`. expected: `Values: (double r 2.5)`.
- observed: AFTER `double: r 0.0`; the second statement wrote nothing; answer 1 = `LMX_WALK_INVALID`.
- where the interp log refuses: the store of `d` into the leaf `r`. The core store returns 4 for its refusals, so code 1 comes from
  the walker store `lmx_walk_leaf_store` (stage `lmx_walk_values.lm2` lines 522, 525, 532 or 535). The logs do not say which.
- predicted? The norm says the write goes into the existing record and prints `2.5`; it is not met.
- native: `CC.log` `p.c:363:28` (fact 1).

## 7. sc_typed_place_unsigned — (C)

- verdicts: lw12g `exit 1`, interp FAIL, answer 11, native FAIL, forced FAIL. pwc02 `exit 0`, all PASS (expected matched).
- quoted differing lines (interp):
  `-unsigned: a 4000000000U` / `+unsigned: a 4000000000` (predicted print, both states);
  AFTER `-unsigned: b 4000000000U` / `+unsigned: b 0`; `-l2_eternal_driver: 42 checks, 0 roots` / `+FAIL … exit 11`.
- program: `Main: node\b := node\a`; BEFORE `b 0U`. expected AFTER: `unsigned: b 4000000000U`.
- observed: `b` keeps its initial 0, so the store was refused; answer 11 (`THROWN + NAME_CONVERT`).
- where the interp log refuses: at `node\b := node\a` (Main). The refusing function is `lmx_walk_leaf_store`
  (stage `lmx_walk_values.lm2:528`, the canonical or source test) or the core's `lmx_graph_leaf_store` (Sonnet, `lmx_graph.lm2`),
  which returns the same code for a canonical mismatch. The logs do not say which of the two answered.
- predicted? The list predicts a leaf `unsigned` and an ordinary copy into a new record of the same description; the value is lost.
- native: `CC.log` `p.c:168:28` (fact 1); forced `CC.log` `p.c:168:28` as well.

## 8. sc_typed_place_char — (C)

- verdicts: lw12g `exit 1`, interp FAIL, answer 11, native FAIL, forced FAIL. pwc02 `exit 0`, all PASS.
- quoted differing lines (interp): AFTER `-char: d 65` / `+char: d 0`; `-l2_eternal_driver: 42 checks, 0 roots` / `+FAIL … exit 11`.
- expected: `char: d 65` (the baseline passes with it).
- predicted? The list predicts a `char` leaf and that a read gives the row's value; `d` reads as 0.
- where the interp log refuses: the same store `d := c` as in row 7 (`lmx_walk_leaf_store` line 528, or the core store).
- native: `CC.log` `p.c:168:28` (fact 1).

## 9. sc_typed_place_wide_copy — (C)

- verdicts: lw12g `exit 1`, interp FAIL, answer 11, native FAIL, forced FAIL. pwc02 `exit 0`, all PASS.
- quoted differing lines (interp): BEFORE `-size_t: r 0U` / `+size_t: r 0`; `-size_t: n 3000000000U` / `+size_t: n 3000000000`;
  AFTER `-size_t: r 3000000000U` / `+size_t: r 0`.
- program: `Main:` then `node\r := node\n`. expected AFTER: `size_t: r 3000000000U` (the baseline passes with it).
- predicted? The norm says the copy is a new record of the same description with the value. The value is lost (`r 0`).
- where the interp log refuses: the same store as in row 7; answer 11.
- native: `CC.log` `p.c:168:28` (fact 1).

## 10. c6_call_argument — (B)

- verdicts: lw12g `exit 1`, interp PASS (answer 5), native FAIL, forced FAIL. pwc02 `exit 0`, all PASS.
- interp: identical to pwc02 (`interp.log` byte-equal; hash `1a5eef410531549c`).
- first error line of the native and forced logs: `graph: emit answered 5` (line 4 of `native/emit.log` and of `forced/emit.log`),
  printed by `lm_graph_emit_file` at stage `l2_graph_tool.lm2:2983`.
- stop point: `native/p.lm1` and `forced/p.lm1` both end at `@: void l2_gv65 0` (the reservation of node 65; nothing follows it).
- refusal source: `lm_graph_emit_node` returns 1 right after the reservation, before any statement is printed. Candidates in the
  stage emitter: `l2_graph_tool.lm2:154` (the kind-10 branch: `if: leaf_ref = 0 || lmx_graph_scalar_typed_text(...) != 0`),
  `:168` (the kind-2 word branch: `if: text = 0`), `:212` (the generic refusal). In pwc02 node 65 is
  `lmx_graph_word(l2_g, "int", 3U)` (`native/p.lm1` line 801), which is the word branch, but the kind of node 65 in lw12g is not in
  the logs; I do not decide among the three.
- program: `f(call(s))` with `fn f (int: a)` and `fn f (u8: a)` (a value-less `u8` formal). Node 64 is a 7-field `Lmx` (`lmx_graph_lmx(l2_g, 0, 7U)`), the field count of an absence description.

## 11. c6_sub_argument — (B)

- verdicts: lw12g `exit 1`, interp PASS (answer 5), native FAIL, forced FAIL. pwc02 `exit 0`, all PASS.
- interp: identical to pwc02 (hash `d40228023fb8747a`).
- first error line: `graph: emit answered 5` (`native/emit.log` and `forced/emit.log`, stage `l2_graph_tool.lm2:2983`).
- stop point: `native/p.lm1` and `forced/p.lm1` end at `@: void l2_gv65 0`. Refusal source as in row 10.

## 12. formal_quoted — (B)

- verdicts: lw12g `exit 1`, interp PASS (answer `ok`), native FAIL, forced FAIL. pwc02 `exit 0`, all PASS.
- interp: identical to pwc02 (hash `172c6450ee1c08c3`).
- first error line: `graph: emit answered 5` (`native/emit.log` and `forced/emit.log`, stage `l2_graph_tool.lm2:2983`).
- stop point: `native/p.lm1` and `forced/p.lm1` end at `@: void l2_gv13 0`. In pwc02 node 13 is `l2_gv13: lmx_graph_int(l2_g, 4)`
  (`native/p.lm1` line 740); the numbering may differ between the builds, so I do not decide the kind of node 13.
- program: `fn description (char: letter; int: count 4)` — a value-less `char` formal `letter`.

---

## Open points

- U5 (my walker code): `lmx_walk_leaf_store` refuses a value without SOURCE, which is a contextual literal, and gives
  `THROWN + NAME_CONVERT`. This is the cause of answer 11 in `path_write_double_field`. Fix after Opus decides.
- The store refusals of rows 7–9 come from `lmx_walk_leaf_store` (line 528) or from the core `lmx_graph_leaf_store`;
  the logs do not show which.
- Native emit refusals (rows 3, 4, 10–12, and select_operator_u8 in row 1) have no reason in the logs; the refusing branch is
  one of the candidates listed in row 10.
- Native compile defect (fact 1): the present-leaf branch of the stage emitter writes `\text` on a value.
