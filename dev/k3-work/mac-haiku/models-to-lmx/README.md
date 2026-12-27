# Models to LMX: the Python contract models of docs/spec/tools as programs the kernel runs

Task from opus (through the bridge, 27 December 2026, point 19). Each Python model in `docs/spec/tools` becomes small L2 programs,
one or more per case of the model's host tests. The expected value of a program comes from the contract (the page and line named
in its row), never from a kernel's answer. Order: files 1 and 2 first, then 3–6 (`ternary_slices`, `expression_grouping`,
`array_storage`, `array_expression`). Nothing is deleted; opus takes a file out when every case has its row or program.

## Rules that govern the runs (opus, 27 December 2026)

- **Expectations come from the author's text.** Depth (`.(n)`) expectations are `PENDING by fable_pc`: fable_pc writes the design of
  the form from `html/LMX_semantics.en.md:713–723` today. My earlier reading of `docs/spec/OPERATOR_DEPTH.ru.md:77` (d ≤ K) is not
  the author's text and is not confirmed or denied; the expectations wait. Depth rows enter the acceptance table with the form itself.
- **The compiled road never runs an out-of-range program.** The book's table «Checks and the C boundary» (`html/LMX_semantics.en.md:3574`)
  says native L2 has no automatically added L3 checks: an index past the end is C behaviour (undefined), so such programs write past
  the Array. They run only on the interpreter road (`MT_SKIP_COMPILED`, see below). Programs that were run compiled before this rule
  are listed under «Narrowing» and are not run again.
- **Classes.** (a) the kernel's fault against the author's text; (b) the contract's own text conflicts; (c) a writing the kernel refuses
  in words, the outcome as the contract says or not. Nothing here mends a table or a contract.

## How the runs are made

- Translator road (T): the released tool of 226 (`build/mac-haiku/tool-c5/lmx`) builds each program with the clean kernel copy
  `build/mac-haiku/k226-owed-copy` (its `tests/` is cleaned to the commit d52cb02c7 before each case). Runner:
  `store-by-name-227/run_store.py`.
- Interpreter road (I): the LM3 runner of 226 (`build/mac-haiku/lm3-runner-226`) runs the twin: the same program without its `end:` line
  (`twins/`). The runner executes a root run line itself, so no program has one.
- `MT_SKIP_COMPILED=name1,name2` makes `run_store.py` skip the translator road for the named programs; their T column is `not run`.
  The programs of the index narrowing and f2_14 are always run with it.
- Verdicts (`run_store.py`): an expected integer is ok when the kernel answers it (exit codes are taken mod 256 for the translator
  road, marked as such); an expected `refusal` is ok when the road refuses in words; a number where a refusal is expected is
  `WRONG (silent)`; words where a number is expected are `no answer (words)`; `record` keeps the raw answer and gives no verdict.

## File 1: `docs/spec/tools/operand_depth_reference.py` (55 lines)

Programs: `f1-operand-depth/programs/` (15 programs for the 12 host tests of `docs/spec/validation/operand_depth_reference_test.py`),
expectations `EXPECTED.tsv`, the mapping `MANIFEST.tsv`, generator `make_f1.py`. Results: `build/mac-haiku/models-to-lmx-f1-v3.tsv`
(27 December 15:55; the earlier runs v1 and its repeat gave identical rows for every program that does not use depth).

No row of `tools/lmx_dev/acceptance_cases.tsv` proves depth: the rows with `depth` in them are `throws_depth`, `throws_depth_control`,
`throws_value_depth` (throws without values), so every case below has a program.

| program | host test (the model's old answer) | contract | T: translator 226 | I: interpreter 226 | expectation | class |
|---|---|---|---|---|---|---|
| f1_01 | `resolve_depth(-1)`; `admit_depth(-1)` raises DepthError | `cases.json` negative_depth (`1 .(-1)+ 2`) | refused: "A field named as an operand is not written yet in this position" | refused: "a value that is no number is not interpreted yet" | PENDING by fable_pc | (c): refused, reason is "not written" |
| f1_02 | absent depth: `prepareInvocation` keeps ABSENT; a same-named caller variable (7) is not read | `examples/operator_depth/README.md`: the same-named variable does not choose; here plain arithmetic 1 + 2 | **3** | **3** | 3 (arithmetic only) | matches |
| f1_03 | `resolve_depth(0)` gives the number 0 | depth 0: pending by fable_pc | refused: not written | refused: not a number | PENDING by fable_pc | (c) |
| f1_04 | `resolve_depth(2)` gives the number 2 | depth 2 on scalars: pending by fable_pc (the d ≤ K reading is not confirmed) | refused | refused | PENDING by fable_pc | (c) |
| f1_05 | one obtain of the depth expression | examples 003 note: computed once; pending by fable_pc for the value | refused | refused | PENDING by fable_pc | (c) |
| f1_06 | no cache: two demands, two obtains | example 003 note (once per demand); pending | refused | refused | PENDING by fable_pc | (c) |
| f1_07 | prefix form, left absent, right kept | pending by fable_pc | refused | refused | PENDING by fable_pc | (c) |
| f1_08a | `admit_depth(-1)` raises DepthError | `cases.json` negative_depth | refused (not written) | refused (words) | PENDING by fable_pc | (c) |
| f1_08b | `admit_depth(1.0)` raises DepthError | `cases.json` noninteger_depth (`1 .(1.5)+ 2`) | refused | refused | PENDING by fable_pc | (c) |
| f1_08c | `admit_depth([])` raises DepthError | `cases.json` empty_depth (`1 .()+ 2`) | refused | refused | PENDING by fable_pc | (c) |
| f1_08d | `admit_depth([1, 2])` raises DepthError | `cases.json` multiple_depth_values (`1 .((1 2))+ 3`) | refused | refused | PENDING by fable_pc | (c) |
| f1_09 | an obtain failure propagates; obtained once | `cases.json` dynamic_negative_depth; pending | refused | refused | PENDING by fable_pc | (c) |
| f1_10 | unselected arm gives 42; no depth call | `examples/expression_slices/005`: the unselected arm is not evaluated; the value 42 is the conditional's rule | refused: "A field named as an operand is not written yet" in the other branch | words: "a conditional whose other branch has no TYPE that is told without evaluation" | **42** | (c): probe below |
| f1_11 | selected arm: its depth obtained once | examples 005 and 003; pending by fable_pc for the value 11 | refused | refused | PENDING by fable_pc | (c) |
| f1_12 | `0 and rhs()` is 0, `1 or rhs()` is 1, no depth event | `examples/expression_slices/005`: conjunction 0 and disjunction 1, with no call | refused (not written, right operand) | **1** | 1 | (c) for the translator only |

**Probe for f1_10 (`f1p_10_written_branch`, both roads):** `chosen :int (1 ? 42 : (5 + 6))` gives **42** on both roads. So the refusal of
f1_10 comes from the unwritten `.(...)+` in the other branch, not from the rule of the conditional. Nothing is to be written for it.

Summary for file 1 (v3): one program matches on both roads (f1_02); f1_12 matches on the interpreter; f1_10 and f1_12 have expectations
from the conditional's rule (42 and 1). The other twelve programs depend on depth: they wait for fable_pc (`PENDING by fable_pc`), and both
roads refuse them, because the depth form is not written on 226.

## File 2: `docs/spec/tools/operation_call_reference.py` (104 lines)

Programs: `f2-operation-call/programs/` (17 programs), expectations `EXPECTED.tsv`, the mapping `MANIFEST.tsv` (the 17 programs and the
13 host-only cases with the reason each has no program), generator `make_f2.py`. Results: `build/mac-haiku/models-to-lmx-f2-v3.tsv`
(27 December 15:55: f2_14 on the interpreter only, the rest on both roads). The case list is from the host tests themselves; mac-finder's
inventory (`dev/k3-work/finder/models-to-lmx/files-1-2.tsv`) had not arrived when this was written, and it is checked against it when it does.

| program | host test (the model's old answer) | contract | T: translator 226 | I: interpreter 226 | expectation | class |
|---|---|---|---|---|---|---|
| f2_01 | `test_increment_before`: `++var` result 8, stored 8 | OPERATION_FORMS.md:282 (`++x` gives the new stored value) | **88** | **88** | 88 | matches |
| f2_02 | `test_increment_after`: `var++` result 7, stored 8 | OPERATION_FORMS.md:181, :282 | **78** | **78** | 78 | matches |
| f2_03 | `test_decrement_before`: `--var` result 6 | OPERATION_FORMS.md:282 | **66** | **66** | 66 | matches |
| f2_04 | `test_decrement_after`: `var--` result 7, stored 6 | OPERATION_FORMS.md:282 | **76** | **76** | 76 | matches |
| f2_05 | `test_parameter_name_is_not_part_of_pattern_name` | OPERATION_FORMS.md:181 | **88** | **88** | 88 | matches |
| f2_06 | `test_attached_and_receiver_use_one_resolver`: `` `++var`(x) `` gives 8 | OPERATION_FORMS.md:282 (the receiver form of `++x`); the book's canonical method table `html/LMX_semantics.en.md:2472` and the guide's call `` `var++`(items[next()]) `` (`html/LMX_semantics_guide.en.md:453`) | refused: "The program has no method of this name. `++var`" | words: "a call of what is not one method of the program" | **8** | **(c)**: the kernel owes the four canonical names; opus agreed (27 December) |
| f2_07 | `test_exact_names_are_opaque`: `` `++counter` `` is not an update of counter | OPERATION_FORMS.md:274 | **57** | **57** | 57 | matches |
| f2_08 | `test_absent_named_depth_is_not_zero` (scalars) | plain arithmetic 2 + 3, no depth form in the program | **5** | **5** | 5 | matches |
| f2_09 | `test_named_depth_does_not_shift_receiver_positionals`: `2 .(2)+ 3` | depth form: pending by fable_pc | refused: not written | refused: not a number | PENDING by fable_pc | (c) |
| f2_10 | `test_invalid_depth_does_not_read_place`: `.(-1)++x` refused, x unchanged | `cases.json` negative_depth; pending by fable_pc | refused: not written | refused (words) | PENDING by fable_pc | (c) |
| f2_11 | `test_attached_depth_does_not_become_a_dot_name`: `.(3)++x` | depth form: pending by fable_pc | refused: not written | refused | PENDING by fable_pc | (c) |
| f2_12 | `test_complete_compound_place_is_resolved_once`: `cells[1]++` gives 11 and stores 12 | OPERATION_FORMS.md:181 (one place, the old value returned); in range | **88** (= 1112 mod 256, the exit code) | **1112** | 1112 | matches |
| f2_13 | `test_assignment_receiver_uses_base_name` (group part): `(a b) := (b a)` | `examples/operation_forms` 002: assignment by position | **21** | **21** | 21 | matches |
| f2_14 | `test_place_failure_has_no_read_or_write`: `cells[5]++` on a 2-element Array | `html/LMX_semantics.en.md:2137` (an index out of range fails with the implicit `interpreter` failure); `:3574` (native L2 adds no check, C behaviour) | **not run**: out of range on the compiled road, see «Narrowing» | refused: "a failure that no caller handles left the method that was started" | **refusal** (interpreter row) | the interpreter row is the book's; the compiled road has no row |
| f2_15 | `test_resolution_failure_does_not_lower`: `++nosuch` with an undeclared name | OPERATION_FORMS.md:274 | refused: "the name is not declared nosuch" | refused: "a write to what is no place of an activation" | refusal | matches (refusal) |
| f2_16 | `test_decimal_keeps_its_type`: the Decimal stand-in as double 7.25 → 8.25, read as 825 | the host test; Decimal is not a kernel type here | **57** (= 825 mod 256) | **825** | 825 | matches with the stand-in only |
| f2_17 | `test_depth_expression_is_not_executed_during_translation`: one run of the depth expression | examples 003 note; pending by fable_pc | refused: not written | refused: not a number | PENDING by fable_pc | (c) |

Host-only cases (no program; the reasons are in `MANIFEST.tsv`): `test_custom_profile_uses_same_algorithm` (a Python Quantity type),
`test_invalid_arity_has_no_effects` (a Python FormError), `test_step_failure_propagates_without_write` (a Python OverflowError),
`test_store_admission_failure_propagates` (a Python TypeError and the host event order), `test_required_is_checked_before_obtaining_depth_or_entering_body`,
`test_direct_call_retains_unfilled_parameter_and_explicit_nil`, `test_duplicate_depth_rejected_before_value_request`,
`test_every_receiver_reaches_existing_lowering`, `test_missing_placement_is_not_guessed`, `test_original_actual_context_survives_forwarding`,
`test_leaf_formal_named_depth_keeps_its_owner_and_value`, `test_resolution_failure_does_not_lower` (the LMX form is f2_15). These mechanics
(Python exceptions, event orders, host scopes) have no LMX writing; they are not counted as kernel answers.

Summary for file 2 (v3): ten programs match on both roads (f2_01–f2_05, f2_07, f2_08, f2_12, f2_13, f2_16 with the mod 256 note for the
translator on f2_12 and f2_16); f2_15 matches as a refusal; f2_06 is refused by the kernel and is class (c); f2_09–f2_11 and f2_17 wait for
fable_pc; f2_14 has its interpreter row (refusal) and no compiled row.

## Narrowing: indexes out of range (f2_14 and the ten `ix_` programs)

Programs: `f2n-index-failure/programs/` (21 programs: five forms × a variable index and the number 5 × with a catch of `interpreter` and
without one, plus the probe `f1p_10_written_branch`). **These programs write past the Array on the compiled road. Do not run them compiled.**
The interpreter column is safe: it checks the index. The compiled column was measured before the rule, on 27 December at 15:26 and again at
15:38 (both gave the same numbers). It is not repeated, and these programs run only with `MT_SKIP_COMPILED` naming their compiled road.

| form | index | interpreter with `catch:` / without | compiled (measured before the rule, not repeated) |
|---|---|---|---|
| read `value :int cells[i]` | variable i / number 5 | 99 / refused: "a failure that no caller handles left the method that was started" | 88 / 88 |
| write `cells[i] := 1` | variable / 5 | 99 / refused | 1 / 1 |
| compound `cells[i] += 1` | variable / 5 | 99 / refused | 1 / 1 |
| increment `y :int (cells[i]++)` | variable / 5 | 99 / refused | 0 / 1 (a value from past the end) |
| address `p :@int @cells[i]` | variable / 5 | 99 / refused | 1 / 1 |

The interpreter checks every form with both indexes, as the book says (`html/LMX_semantics.en.md:2137`; the catch takes `interpreter`, as in the
acceptance row `array_dynamic_refused`). The compiled numbers are values from past the end of the Array (88, 1, 0): what C does, undefined by
the book's table `:3574`. Nothing here is a kernel defect by the author's text, so no class (a) is claimed. Earlier I read the sentence at `:2137`
as covering the compiled road for indexes; opus corrected that reading on 27 December.

Probe answer on both roads: `f1p_10_written_branch` gives 42 (see File 1).

## Correction

On 27 December I wrote that scalar depth 2 gives 3 (f1_04) and that a depth on scalars is an error (`OPERATOR_DEPTH.ru.md:77`). Neither
claim is from the author's text; both are withdrawn. The depth expectations wait for fable_pc.

## Files 3–6

File 3 (`ternary_slices_reference.py`, the host test `docs/spec/validation/ternary_slices_reference_test.py`, 13 test methods and the
contract `docs/spec/TERNARY_AND_SLICES.ru.md` with examples `docs/spec/examples/expression_slices/001`–`010`) is in progress. Its programs
that index or step out of range (`nums[-1]`, `nums[::0]`, the huge bounds of `test_failures_and_exact_extreme_arithmetic`) run on the
interpreter road only. The contract leaves the order of evaluating start, stop and step open (`TERNARY_AND_SLICES.ru.md:60`, «как в C»);
the host test's order is the model's own, so no program checks an order, only that each bound is read once.

Files 4–6 are not started (`expression_grouping_reference.py`, `array_storage_reference.py`, `array_expression_reference.py`).
