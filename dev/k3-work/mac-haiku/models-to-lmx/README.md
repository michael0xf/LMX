# Models to LMX: the Python contract models of docs/spec/tools as programs the kernel runs

Task from opus (through the bridge, 27 December 2026, point 19). Each Python model in `docs/spec/tools` becomes small L2 programs,
one or more per case of the model's host tests. The expected value of a program comes from the contract (the page and line
named in its row), never from a kernel's answer. Order: file 1 and file 2 first, then 3–6 (`ternary_slices`, `expression_grouping`,
`array_storage`, `array_expression`). Nothing is deleted; opus takes a file out when every case has its row or program.

## How the runs are made

- Translator road (T): the released tool of 226 (`build/mac-haiku/tool-c5/lmx`) builds each program with the clean kernel copy
  `build/mac-haiku/k226-owed-copy` (its `tests/` is cleaned to the commit d52cb02c7 before each case). Runner: `store-by-name-227/run_store.py`.
- Interpreter road (I): the LM3 runner of 226 (`build/mac-haiku/lm3-runner-226`) runs the twin: the same program without its `end:` line
  (`twins/`). The runner executes a root run line itself, so no program has one.
- The verdict column follows `run_store.py`: an expected integer is ok when the kernel answers it; an expected `refusal` is ok when the
  road refuses in words; a number where a refusal is expected is `WRONG (silent)`; words where a number is expected are `no answer (words)`.
- Difference classes (opus): (a) the kernel's fault; (b) the contract's old text; (c) a writing that the kernel refuses in words.
  Nothing here mends the table or the contract.

## File 1: `docs/spec/tools/operand_depth_reference.py` (55 lines)

Programs: `f1-operand-depth/programs/` (15 programs for the 12 host tests of `docs/spec/validation/operand_depth_reference_test.py`),
expectations `f1-operand-depth/EXPECTED.tsv`, the mapping `f1-operand-depth/MANIFEST.tsv`, generator `f1-operand-depth/make_f1.py`.
Results: `build/mac-haiku/models-to-lmx-f1.tsv` (first run, 27 December 14:50–14:56) and `build/mac-haiku/models-to-lmx-f1-repeat.tsv`
(repeat, 15:10–15:15): the two are identical row by row, so the differences below are stable.

No row of `tools/lmx_dev/acceptance_cases.tsv` proves depth: the rows with `depth` in them are `throws_depth`, `throws_depth_control`,
`throws_value_depth` (throws without values), so every case below has a program.

| program | host test (the model's old answer) | contract (page and line, or cases.json id) | T: translator 226 | I: interpreter 226 | verdict T / I | class |
|---|---|---|---|---|---|---|
| f1_01 | `resolve_depth(-1, None) == -1`; `admit_depth(-1)` raises DepthError | `cases.json` negative_depth: `1 .(-1)+ 2` is a translator diagnostic | refused: depth form not written in this position | refused: a value that is no number is not interpreted yet | refusal ok / refusal ok | (c): outcome as expected, reason is "not written" |
| f1_02 | absent depth: `prepareInvocation` keeps ABSENT, caller's `depth` variable (7) is not read | `examples/operator_depth/README.md`: "Одноимённая переменная вызывающего на выбор не влияет." | **3** | **3** | ok / ok | none (matches) |
| f1_03 | `resolve_depth(0) == 0` (a number) | `README.md`: depth 0 gives the same result as 2 (scalar 1 .(0)+ 2 is 3) | refused: depth form not written | refused: no number | no answer (words) ×2 | (c) |
| f1_04 | `resolve_depth(2) == 2` | `README.md`: depth 2 (scalar 1 .(2)+ 2 is 3) | refused | refused | no answer (words) ×2 | (c) |
| f1_05 | one obtain of the depth expression: result 10, one call | example 003 note: the depth expression is computed once; `cases.json` dynamic_negative_depth "Obtain once" | refused | refused | no answer (words) ×2 | (c) |
| f1_06 | no cache: two demands give 1 then 2 (the same source) | example 003 note (once per demand) | refused | refused | no answer (words) ×2 | (c) |
| f1_07 | left absent, right kept, depth 2 (prepared actuals) | `README.md`: a prefix operation has only its right operand; the program is 10 + (.(0)-3) = 7 | refused | refused | no answer (words) ×2 | (c); the model's numbers and the program's are different things |
| f1_08a | `admit_depth(-1)` raises DepthError | `cases.json` negative_depth | refused (not written) | refused (words) | refusal ok / refusal ok | (c) reason |
| f1_08b | `admit_depth(1.0)` raises DepthError | `cases.json` noninteger_depth: `1 .(1.5)+ 2` | refused | refused | refusal ok / refusal ok | (c) reason |
| f1_08c | `admit_depth([])` raises DepthError | `cases.json` empty_depth: `1 .()+ 2` | refused | refused | refusal ok / refusal ok | (c) reason |
| f1_08d | `admit_depth([1, 2])` raises DepthError | `cases.json` multiple_depth_values: `1 .((1 2))+ 3` | refused | refused | refusal ok / refusal ok | (c) reason |
| f1_09 | obtain failure propagates unchanged, obtain called once | `cases.json` dynamic_negative_depth (obtain once; interpreter diagnostic); the program's failure is a -1 value, not an exception: mapping is approximate | refused | refused | refusal ok / refusal ok | (c) reason |
| f1_10 | unselected arm: result 42, no depth call | example 005: `chosen := 1 ? 42 : (5 .(get())+ 6)` is 42 with no call; the program declares `chosen :int` | refused: depth form not written | refused: a conditional whose other branch has no TYPE that is told without evaluation | no answer (words) ×2 | (c); **open question for opus**: 005 writes `:=` with no declared TYPE, the kernel asks for a TYPE here; kernel rule or contract text? |
| f1_11 | selected arm: result 2 with one depth event (the model's numbers) | examples 005 and 003: the selected arm obtains its depth once; the program's value is 5 .(1)+ 6 = 11 with one call | refused | refused | no answer (words) ×2 | (c) |
| f1_12 | `0 and rhs()` is 0, `1 or rhs()` is 1, no depth event | example 005 conjunction 0 and disjunction 1, calls 0 | refused: depth form not written in the right operand | **1** (matches) | no answer (words) / ok | (c) for the translator only |

Summary for file 1 (first run): one program matches on both roads (f1_02); one matches on the interpreter only (f1_12); the rest are
refusals in words. Six refusals match the expectation in outcome, but the words are "not written yet", not the contract's diagnostic
(class c). Nine programs expect a value and are refused on both roads (class c). The depth forms are not written on 226 in this
position: the translator says so; the interpreter says a depth value is not a number.

## File 2: `docs/spec/tools/operation_call_reference.py` (104 lines)

Programs: `f2-operation-call/programs/` (17 programs), expectations `EXPECTED.tsv`, the mapping `MANIFEST.tsv` (the 17 programs
and 13 host-only cases with the reason each has no program), generator `make_f2.py`. Results: `build/mac-haiku/models-to-lmx-f2.tsv`
(first run, 15:16–15:20) and `build/mac-haiku/models-to-lmx-f2-repeat.tsv` (repeat, 15:21–15:24: identical row by row). The case list was also asked of
`mac-finder` on the same day (routing rule); its inventory `dev/k3-work/finder/models-to-lmx/files-1-2.tsv` had not arrived when this was written.
The list here is from the tests themselves; it is checked against the inventory when that comes.

| program | host test (the model's old answer) | contract | T: translator 226 | I: interpreter 226 | verdict T / I | class |
|---|---|---|---|---|---|---|
| f2_01 | `test_increment_before`: `++var` result 8, stored 8 | OPERATION_FORMS.md:282 (++x gives the new stored value) | **88** | **88** | ok / ok | matches |
| f2_02 | `test_increment_after`: `var++` result 7, stored 8 | OPERATION_FORMS.md:181, :282 | **78** | **78** | ok / ok | matches |
| f2_03 | `test_decrement_before`: `--var` result 6 | OPERATION_FORMS.md:282 | **66** | **66** | ok / ok | matches |
| f2_04 | `test_decrement_after`: `var--` result 7, stored 6 | OPERATION_FORMS.md:282 | **76** | **76** | ok / ok | matches |
| f2_05 | `test_parameter_name_is_not_part_of_pattern_name`: the counter name does not change the pattern | OPERATION_FORMS.md:181 | **88** | **88** | ok / ok | matches |
| f2_06 | `test_attached_and_receiver_use_one_resolver`: `++var` and its receiver spelling give 8 | OPERATION_FORMS.md:282 says `` `++var`(x) `` is the receiver form of ++x; OPERATION_FORMS.md:274 says an exact identifier goes through ordinary lookup | refused: "The program has no method of this name. `++var`" | refused: a call of what is not one method of the program | refusal / refusal (no answer) | **(b)**: the contract's own text disagrees (274 and 282); the kernel follows 274, the model follows 282; decision for opus |
| f2_07 | `test_exact_names_are_opaque`: `` `++counter` `` is not an update of counter | OPERATION_FORMS.md:274 | **57** | **57** | ok / ok | matches |
| f2_08 | `test_absent_named_depth_is_not_zero`: scalar 2 + 3 | examples/operator_depth README (an omitted depth is not zero) | **5** | **5** | ok / ok | matches (scalar only: the depth reading is not tested by a scalar) |
| f2_09 | `test_named_depth_does_not_shift_receiver_positionals`: scalar 2 .(2)+ 3 | examples/operator_depth README (the depth is written before the operator) | refused: depth form not written in this position | refused: a value that is no number is not interpreted yet | no answer / no answer | (c) |
| f2_10 | `test_invalid_depth_does_not_read_place`: `.(-1)++x` refused, x unchanged | cases.json negative_depth | refused (depth form not written) | refused (words) | refusal ok / ok | (c): reason only |
| f2_11 | `test_attached_depth_does_not_become_a_dot_name`: `.(3)++x` is 88 | OPERATION_FORMS.md:274 (no depth is taken from an identifier) | refused: not written | refused | no answer / no answer | (c) |
| f2_12 | `test_complete_compound_place_is_resolved_once`: `cells[1]++` gives 11 and stores 12 | OPERATION_FORMS.md:181 | **88** (= 1112 mod 256, the exit code) | **1112** | ok (mod 256) / ok | matches |
| f2_13 | `test_assignment_receiver_uses_base_name_and_named_depth` (group part only) | examples/operation_forms 002: `(a b) := (b a)` assigns by position | **21** | **21** | ok / ok | matches (the named depth of the host test is not in this program) |
| f2_14 | `test_place_failure_has_no_read_or_write`: `cells[5]++` is outside the array | OPERATION_FORMS.md:181 (a place is resolved before any read) | **1** (no failure seen) | words: a failure that no caller handles left the method that was started | record / record | **(a)**: the two roads disagree; the translator answers 1, so the place failure is not seen; confirmed by the repeat (identical) |
| f2_15 | `test_resolution_failure_does_not_lower`: `++nosuch` with an undeclared name | OPERATION_FORMS.md:274 (an ordinary name must be declared) | refused: "the name is not declared nosuch" | refused: a write to what is no place of an activation | refusal ok / ok | matches (refusal) |
| f2_16 | `test_decimal_keeps_its_type`: the host Decimal 7.25 becomes 8.25 with its type; the kernel stand-in is double 7.25 becoming 825 | the host test; Decimal is not a kernel type here | **57** (= 825 mod 256) | **825** | ok (mod 256) / ok | matches with the stand-in; the decimal type itself is not tested here |
| f2_17 | `test_depth_expression_is_not_executed_during_translation`: one run of the depth expression, calls 1: 15 | examples/operator_depth 003 note (the depth expression is computed once) | refused: not written | refused: not a number | no answer / no answer | (c) |

Host-only cases (no program; each reason is in `MANIFEST.tsv`): `test_custom_profile_uses_same_algorithm` (a Python Quantity type),
`test_invalid_arity_has_no_effects` (a Python FormError), `test_step_failure_propagates_without_write` (a Python OverflowError),
`test_store_admission_failure_propagates` (a Python TypeError and the host event order), `test_required_is_checked_before_obtaining_depth_or_entering_body`,
`test_direct_call_retains_unfilled_parameter_and_explicit_nil`, `test_duplicate_depth_rejected_before_value_request`,
`test_every_receiver_reaches_existing_lowering`, `test_missing_placement_is_not_guessed`, `test_original_actual_context_survives_forwarding`,
`test_leaf_formal_named_depth_keeps_its_owner_and_value`, `test_resolution_failure_does_not_lower` (the LMX form is f2_15). These mechanics
(exceptions of Python types, event orders, host scopes) have no LMX writing; they are not counted as kernel answers.

Summary for file 2 (first run): ten programs match on both roads (f2_01–f2_05, f2_07, f2_08, f2_12, f2_13, f2_16; the translator's
answer for f2_12 and f2_16 is the exit code mod 256); f2_15 matches as a refusal; f2_10 is refused as expected (reason only);
three depth forms are refused by words (f2_09, f2_11, f2_17: class c); f2_06 is a contract conflict (class b); f2_14 is a disagreement
between the roads (class a, pending the repeat).

## Files 3–6

Not started (`ternary_slices_reference.py`, `expression_grouping_reference.py`, `array_storage_reference.py`, `array_expression_reference.py`).
