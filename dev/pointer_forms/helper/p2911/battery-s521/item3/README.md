# battery-s521 item 3 — the ten package-changed graph tests on the s5-21 stage

helper, 5 Dec 2026. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Route: the wide rows' own runner, `steps/handoff/coder-20261129/
coder-tools-20261129/rows_set.py`, over a ten-row list (`required-rows.tsv`
here; names, sources and pins taken from the a4-wide lists
`dev/acceptance/a4-wide/graph-full-1..4.tsv` — identical in the WSL clone
that built the stage), all three modes, on the stage's own binaries (tool
`b2edc47c…`, frontend `a1cd2bad…`, graph `01cf066a…`) and fixtures
(`stage-linux-s5-21/tests/graph/`). The graph-check route itself compares
the AFTER dump of each mode with the row's `.expected` and the answer with
the pin; `PASS`/`FAIL` per mode in `graph-check-lines.txt`, the verdict line
per row in `verdicts/`.

**Result: 2 AGREE, 8 DIVERGE.** `rows 10, failed (tool exit not 0) 8`
(`item3-runs.log`).

## Per test — expectation / observed / verdict

| test | pin | expectation (the `.expected` file) | observed (s5-21 run) | verdict |
| --- | --- | --- | --- | --- |
| bind_place_required_absent | 1 1 3 | the reached `required: value` with no place for the name anywhere refuses 3; dump: `seen 0` | interp answers **5**, dump `seen 0` (dump matches; the refusal answer moved 3→5); native/forced PASS | **DIVERGES** |
| bind_place_required_autofilled | 0 1 0 | `required: a` checks the place after autofill — the caller's `int: a 7` passes; dump: `seen 7` | interp answers **5** (the call `g()` omits the actual), dump `seen 0`; all modes FAIL | **DIVERGES** |
| bind_place_required_computed | 0 1 0 | a place with its own initializer is initialized by its declaration; `required: x` passes without computing it; dump: `ticks 0`, `seen 1` | interp answers **5** (the call `callee()` omits the actual), dump `ticks 0`, `seen 0`; all modes FAIL | **DIVERGES** |
| bind_place_required_connected | 0 1 0 | connected `required: value` uses and checks the caller's place, writes through it; dump: `seen 808` | interp answers **5** (the call `connected()` omits the actual), dump `seen 0`; all modes FAIL | **DIVERGES** |
| bind_place_required_inline | 1 1 5 | the inner x has no source; the reached `required: x` refuses 5; dump: `seen 0` | answers 5, dump `seen 0`; **PASS in all three modes** | **AGREES** |
| bind_place_required_uninit | 1 1 5 | the connected caller's place has no value; `required: value` refuses 5; dump: `seen 0` | answers 5, dump `seen 0`; **PASS in all three modes** | **AGREES** |
| marks_required_code | 0 1 0 | the `required:`-marked declarations in CODE are root variables (short, compact, block forms); dump: `seen 12345678` | interp answers **5**, dump `seen 0`; native/forced emit answers 5; all modes FAIL | **DIVERGES** |
| marks_required_data | 0 1 0 | the same in DATA; dump: `seen 12345678` | interp answers **5**, dump `seen 0`; the native/forced `emit-check` itself answers **5** (`graph: emit answered 5`, driver exit 5) — no program is emitted; all modes FAIL | **DIVERGES** |
| marks_required_supplied | 0 1 0 | the structural launch `Data\Code()` over required-marked data runs the code; dump: `seen 12345678` | interp answers **3**, dump `seen 0`; native/forced same; all modes FAIL | **DIVERGES** |
| select_required_default | 0 1 0 | `f(required int b = 9)`: `f()` is admitted by the own default; dump: `seen 9` | interp answers **5** (the call `f()` omits the actual), dump `seen 0`; all modes FAIL | **DIVERGES** |

## The divergences as rule / expectation / observation triples

1. **bind_place_required_absent**
   - Rule: the package — a `required` receiver asks an explicit actual of
     the current call; a launch that omits one is refused (5).
   - Expectation (the stage's `.expected` + the a4-wide pin `1 1 3`): the
     reached `required: value` with no place for the name anywhere refuses
     **3**, `Observed\seen` stays 0.
   - Observation: the launch refuses **5** (`graph: run answered 5`); the
     dump still matches (`seen 0`); interp FAIL on the answer only.
2. **bind_place_required_autofilled**
   - Rule: the same package rule (no actual, no run — autofill of the
     caller's place is not a submission).
   - Expectation: `g()` runs with the caller's `int: a 7` (autofill), the
     check passes, `seen 7`.
   - Observation: refusal 5 at the call; `seen 0`; FAIL in interp, native,
     forced.
3. **bind_place_required_computed**
   - Rule: the same package rule.
   - Expectation: `caller (int: x tick())` initializes x by its declaration,
     `required: x` passes and does not compute it — `ticks 0`, `seen 1`.
   - Observation: refusal 5 at `callee()`; `ticks 0`, `seen 0`; FAIL in all
     modes.
4. **bind_place_required_connected**
   - Rule: the same package rule.
   - Expectation: `connected()` uses the caller's place (5), `change()`
     writes it to 8 through the connection, `seen 808`.
   - Observation: refusal 5 at the call; `seen 0`; FAIL in all modes.
5. **marks_required_code**
   - Rule: the same package rule (the call `main()` of a structure whose
     DATA/required declarations ask actuals).
   - Expectation: the marked declarations execute as root variables —
     `seen 12345678`.
   - Observation: refusal 5; `seen 0`; FAIL in all modes.
6. **marks_required_data**
   - Rule: the same package rule.
   - Expectation: the DATA-form marks — `seen 12345678`.
   - Observation: interp refusal 5 (`seen 0`); the native/forced
     `emit-check` refuses with 5 BEFORE emitting (`graph: emit answered 5`);
     FAIL in all modes.
7. **marks_required_supplied**
   - Rule: the same package rule.
   - Expectation: the structural launch `Data\Code()` runs —
     `seen 12345678`.
   - Observation: refusal **3**; `seen 0`; FAIL in all modes.
8. **select_required_default**
   - Rule: the same package rule — a written default does not replace the
     current submission.
   - Expectation: `f()` admitted by its own default 9 — `seen 9`.
   - Observation: refusal 5 at `f()`; `seen 0`; FAIL in all modes.

The two agreeing rows are the two whose expectations were already refusals
with answer 5 (`bind_place_required_inline`, `bind_place_required_uninit`):
the new rule refuses the same answer the old rule refused for those
shapes. All eight divergences are the stage's `.expected` texts (and pins)
still describing the pre-package reading; the behavior moved exactly as the
package's rule says. Per the task: each divergence = NOT fixed, recorded
above.

Receipts here: `required-rows.tsv`, `summary.tsv` (per-row verdict + the
Observed block observed vs expected), `verdicts/` (the ten verdict lines),
`graph-check-lines.txt`, `binaries.sha256`, `item3-runs.log`. The row dirs
(interp.log with the full dumps, native/, forced/, record.txt) stay in WSL
`/home/mtk/bats521/item3/rows/`.
