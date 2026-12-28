# Models to LMX: the Python contract models of docs/spec/tools as programs the kernel runs

Task from opus (through the bridge, 27 December 2026, point 19). Each Python model in `docs/spec/tools` becomes small L2 programs,
one or more per case of the model's host tests. The expected value of a program comes from the contract (the page and line named
in its row), never from a kernel's answer. Order: files 1 and 2 first, then 3–6 (`ternary_slices`, `expression_grouping`,
`array_storage`, `array_expression`). Nothing is deleted; opus takes a file out when every case has its row or program.

## Rules that govern the runs (opus, 27 December 2026)

- **Expectations come from the author's text.** Depth (`.(n)`) expectations are `PENDING by fable_pc`: fable_pc writes the design of
  the form from `html/LMX_semantics.en.md:713–723`. My earlier reading of `docs/spec/OPERATOR_DEPTH.ru.md:77` (d ≤ K) is not the author's
  text and is neither confirmed nor denied; the expectations wait. Depth rows enter the acceptance table with the form itself.
- **The compiled road never runs an out-of-range program.** The book's table «Checks and the C boundary» (`html/LMX_semantics.en.md:3574`)
  says native L2 has no automatically added L3 checks: an index past the end is C behaviour (undefined), so such programs write past the
  Array. They run only on the interpreter road (`MT_SKIP_COMPILED`, see below).
- **Classes.** (a) the kernel's fault against the author's text; (b) the contract's own text conflicts; (c) a writing the kernel refuses
  in words, the outcome as the contract says or not. Nothing here mends a table or a contract. No class (a) is claimed for indexes:
  opus withdrew it on 27 December (see «Narrowing»).
- **Methods.** A method's type line `return: T` stands before the method's name, not inside its body (the contract's example 003 and the
  acceptance row `throws_value_depth`). The counters of files 1–3 had it inside and were refused for that reason; corrected on 27 December.
- **Silent divergences go to opus at once** (opus, 27 December). Reported so far: M_link_c2 and M_link_c3 on the interpreter (see «227»).

## How the runs are made

- Translator road (T) and interpreter road (I). On 226: the released tool of 226 (`build/mac-haiku/tool-c5/lmx`) with the clean kernel
  copy `build/mac-haiku/k226-owed-copy`, and the LM3 runner of 226 (`build/mac-haiku/lm3-runner-226`). On 227: mac's third-generation tool
  (`build/mac/tool227/3/lmx`, sha256 50ba7965…, read-only copy in `build/mac-haiku/tool-227m/` with its `COMMIT`) with the kernel copy
  `build/mac-haiku/k227-copy` (`git archive 7098bae00`) and the runner `build/mac-haiku/lm3-runner-227m`.
- The interpreter road runs the **twin**: the same program without its `end:` line (`twins/`). The runner executes a root run line itself.
- `run_store.py` (`store-by-name-227/`): `MT_FOLDER` names a matrix folder; `MT_SKIP_COMPILED=name1,name2` skips the translator road for the
  named programs (their T column is `not run`); `MT_NO_INTERP=1` skips the interpreter road for all programs; `LMX_TESTS_COMMIT` names the
  commit the copy's `tests/` is cleaned to (226: d52cb02c7; 227: 7098bae00).
- Verdicts: an expected integer is ok when the kernel answers it (exit codes are taken mod 256 for the translator road, marked as such);
  an expected `refusal` is ok when the road refuses in words; a number where a refusal is expected is `WRONG (silent)`; words where a
  number is expected are `no answer (words)`; `record` keeps the raw answer and gives no verdict; `not run` means the road was not run.
- Building an interpreter runner (`lm3/build_lm3_src.sh`, my copy of the kernel's build script, moved here from `build/mac-haiku` on
  27 December). Three changes to run it on this Mac: **absolute** paths for the tool and the output (a relative tool path after the
  script's `cd` gives exit 4, "the recipe is unreadable", opus's reading); `exec timeout N` replaced by a perl alarm wrapper (macOS has no
  `timeout`); the `ulimit -v` guards removed (macOS refuses to set them). The window caps the memory instead.

## File 1: `docs/spec/tools/operand_depth_reference.py` (55 lines)

Programs: `f1-operand-depth/programs/` (15 programs for the 12 host tests of `docs/spec/validation/operand_depth_reference_test.py`),
expectations `EXPECTED.tsv`, the mapping `MANIFEST.tsv`, generator `make_f1.py`. Results: `build/mac-haiku/models-to-lmx-f1-v4.tsv`
(27 December 16:0x; the same verdicts as the earlier runs for every program that does not depend on depth).

No row of `tools/lmx_dev/acceptance_cases.tsv` proves depth: the rows with `depth` in them are `throws_depth`, `throws_depth_control`,
`throws_value_depth` (throws without values), so every case below has a program.

| program | host test (the model's old answer) | contract | T: translator 226 | I: interpreter 226 | expectation | class |
|---|---|---|---|---|---|---|
| f1_01 | `resolve_depth(-1)`; `admit_depth(-1)` raises DepthError | `cases.json` negative_depth (`1 .(-1)+ 2`) | refused: "A field named as an operand is not written yet in this position" | refused: "a value that is no number is not interpreted yet" | PENDING by fable_pc | (c): refused, reason is "not written" |
| f1_02 | absent depth: `prepareInvocation` keeps ABSENT; a same-named caller variable (7) is not read | `examples/operator_depth/README.md`: the same-named variable does not choose; here plain arithmetic 1 + 2 | **3** | **3** | 3 (arithmetic only) | matches |
| f1_03 | `resolve_depth(0)` gives the number 0 | depth 0: pending by fable_pc | refused: not written | refused: not a number | PENDING by fable_pc | (c) |
| f1_04 | `resolve_depth(2)` gives the number 2 | depth 2 on scalars: pending by fable_pc | refused | refused | PENDING by fable_pc | (c) |
| f1_05 | one obtain of the depth expression | examples 003 note: computed once; value pending by fable_pc | refused | refused | PENDING by fable_pc | (c) |
| f1_06 | no cache: two demands, two obtains | example 003 note (once per demand); pending | refused | refused | PENDING by fable_pc | (c) |
| f1_07 | prefix form, left absent, right kept | pending by fable_pc | refused | refused | PENDING by fable_pc | (c) |
| f1_08a | `admit_depth(-1)` raises DepthError | `cases.json` negative_depth | refused (not written) | refused (words) | PENDING by fable_pc | (c) |
| f1_08b | `admit_depth(1.0)` raises DepthError | `cases.json` noninteger_depth (`1 .(1.5)+ 2`) | refused | refused | PENDING by fable_pc | (c) |
| f1_08c | `admit_depth([])` raises DepthError | `cases.json` empty_depth (`1 .()+ 2`) | refused | refused | PENDING by fable_pc | (c) |
| f1_08d | `admit_depth([1, 2])` raises DepthError | `cases.json` multiple_depth_values (`1 .((1 2))+ 3`) | refused | refused | PENDING by fable_pc | (c) |
| f1_09 | an obtain failure propagates; obtained once | `cases.json` dynamic_negative_depth; pending | refused | refused | PENDING by fable_pc | (c) |
| f1_10 | unselected arm gives 42; no depth call | `examples/operator_depth/005_lazy_depth`: the unselected arm is not evaluated; 42 is the conditional's rule | refused: "A field named as an operand is not written yet" in the other branch | words: "a conditional whose other branch has no TYPE that is told without evaluation" | **42** | (c): probe below |
| f1_11 | selected arm: its depth obtained once | examples 005 and 003; pending by fable_pc for the value 11 | refused | refused | PENDING by fable_pc | (c) |
| f1_12 | `0 and rhs()` is 0, `1 or rhs()` is 1, no depth event | `examples/operator_depth/005_lazy_depth`: conjunction 0 and disjunction 1, with no call | refused (not written, right operand) | **1** | 1 | (c) for the translator only |

**Probe for f1_10 (`f1p_10_written_branch`, both roads):** `chosen :int (1 ? 42 : (5 + 6))` gives **42** on both roads. So the refusal of
f1_10 comes from the unwritten `.(...)+` in the other branch, not from the rule of the conditional. Nothing is to be written for it.

Summary for file 1: one program matches on both roads (f1_02); f1_12 matches on the interpreter; f1_10 and f1_12 have expectations from
the conditional's rule (42 and 1). The other twelve depend on depth: they wait for fable_pc (`PENDING by fable_pc`), and both roads
refuse them, because the depth form is not written on 226.

## File 2: `docs/spec/tools/operation_call_reference.py` (104 lines)

Programs: `f2-operation-call/programs/` (17 programs), expectations `EXPECTED.tsv`, the mapping `MANIFEST.tsv` (the 17 programs and the
13 host-only cases with the reason each has no program), generator `make_f2.py`. Results: `build/mac-haiku/models-to-lmx-f2-v4.tsv`
(f2_14 on the interpreter only, the rest on both roads). The case list is from the host tests themselves; mac-finder's inventory
(`dev/k3-work/finder/models-to-lmx/files-1-2.tsv`) had not arrived when this was written, and it is checked against it when it does.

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
| f2_14 | `test_place_failure_has_no_read_or_write`: `cells[5]++` on a 2-element Array | `html/LMX_semantics.en.md:2137` (an index out of range fails with the implicit `interpreter` failure); `:3574` (native L2 adds no check, C behaviour) | **not run**: out of range on the compiled road | refused: "a failure that no caller handles left the method that was started" | **refusal** (interpreter row) | the interpreter row is the book's; the compiled road has no row |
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

Summary for file 2 (v4): ten programs match on both roads (f2_01–f2_05, f2_07, f2_08, f2_12, f2_13, f2_16 with the mod 256 note for the
translator on f2_12 and f2_16); f2_15 matches as a refusal; f2_06 is refused by the kernel and is class (c); f2_09–f2_11 and f2_17 wait for
fable_pc; f2_14 has its interpreter row (refusal) and no compiled row.

## Narrowing: indexes out of range (f2_14 and the ten `ix_` programs)

Programs: `f2n-index-failure/programs/` (21 programs: five forms × a variable index and the number 5 × with a catch of `interpreter` and
without one, plus the probe `f1p_10_written_branch`). **These programs write past the Array on the compiled road. Do not run them compiled**
(`f2n-index-failure/DO-NOT-RUN-COMPILED.txt`).

The compiled column below was measured before the rule, on 27 December at 15:26 and again at 15:38 (both gave the same numbers). It is not
repeated.

| form | index | interpreter with `catch:` / without | compiled (measured before the rule, not repeated) |
|---|---|---|---|
| read `value :int cells[i]` | variable i / number 5 | 99 / refused: "a failure that no caller handles left the method that was started" | 88 / 88 |
| write `cells[i] := 1` | variable / 5 | 99 / refused | 1 / 1 |
| compound `cells[i] += 1` | variable / 5 | 99 / refused | 1 / 1 |
| increment `y :int (cells[i]++)` | variable / 5 | 99 / refused | 0 / 1 (a value from past the end) |
| address `p :@int @cells[i]` | variable / 5 | 99 / refused | 1 / 1 |

The interpreter checks every form with both indexes, as the book says (`html/LMX_semantics.en.md:2137`; the catch takes `interpreter`, as in
the acceptance row `array_dynamic_refused`). The compiled numbers are values from past the end of the Array (88, 1, 0): what C does,
undefined by the book's table `:3574`. No class (a) is claimed: opus withdrew it on 27 December, after I had read the sentence at `:2137` as
covering the compiled road for indexes.

## File 3: `docs/spec/tools/ternary_slices_reference.py` (host tests `docs/spec/validation/ternary_slices_reference_test.py`, 13 methods)

Contract: `docs/spec/TERNARY_AND_SLICES.ru.md` and the examples `docs/spec/examples/expression_slices/001`–`010`.
Programs: `f3-ternary-slices/programs/` (35 programs after the 27 December cover run), expectations `EXPECTED.tsv`, the mapping `MANIFEST.tsv` (32 programs and 12 host-only
cases with reasons), `SKIP.txt` (the six programs that index, step or bound out of range: interpreter road only), generator `make_f3.py`.
Results: `build/mac-haiku/models-to-lmx-f3-v2.tsv` (226, 27 December, after the method-type fix; the four programs of the catching callers, f3_03 and f3_04 with f3_03b and f3_04b, in `models-to-lmx-f3-catch.tsv`, 18:19) and `build/mac-haiku/slices-227-m.tsv`
(227, three programs; see «227»). An Array result is shown as the checksum of its digits (`[6 5 4 ...]` is 654). The out-of-range checks of
the contract (`:138–140`) are not contradicted: those programs run only on the interpreter road.

**Slices are refused by both roads on 226 and on 227, by words.** On the translator road the slice programs stop at
`throws: copy(@(slice\throws))`: "throws list (what is copied is no list and no method of the program)", because `slice` is not a method
of the program. On the interpreter road every slice index is refused: "an index of this form is not interpreted yet". Strict `slice(...)`
is refused as "a call of what is not one method of the program", and the statements `nums[a:b] .: x` as "a statement of this form is not
interpreted yet". On 227 the interpreter still refuses the slice write of example 005 (f3_05), so the answer to the question «does 227 write
the slice on the interpreter» is **no**.

| program | host test / contract (expected) | T: translator 226 | I: interpreter 226 | verdict T / I | class |
|---|---|---|---|---|---|
| f3_01a–e | `test_author_examples`; 001: element 1 of `[::2]`, `[::-1]`, `[-3:]`, `[:-2]`, `[5:1:-1]` (2, 5, 5, 1, 4) | refused: throws list | refused: "an index of this form is not interpreted yet" | no answer ×2 | (c): slice forms not written |
| f3_02a | `test_omitted_stop_is_not_minus_one`; 002: element 0 of `[::-1]` (6) | refused: throws list | refused: index form | no answer ×2 | (c) |
| f3_02b | 002: `[:-1:-1]` is empty; the declaration is accepted, 42 marks it | refused: throws list | refused: index form | no answer ×2 | (c) |
| f3_02c | 002: element 1 of `[100:-100:-2]` (4) | refused: throws list | refused: index form | no answer ×2 | (c) |
| f3_03 | `test_only_selected_arm_runs_once`; 003 `1 ? 42 : Unselected\fail()` in a root that catches nothing: refused by `LMX_semantics.en:1813` (a caller provides a `catch` or declares the failure outward) | refused: \"a failure of the method called is neither caught nor declared in the throws of the caller NotChosen\" | **42: silent, owed by the interpreter (229)** | no answer / WRONG (silent) | (c): the translator is right; the interpreter's 42 is the debt |
| f3_03b | the same 003 with a method between the root and `run`: `go` calls `LazyConditional\run()` and then `catch: NotChosen` after the call; 42 on both roads | **42** | **42** | ok ×2 | matches |
| f3_04 | 004 `` `?:`(0, Unselected\fail(), 42) `` in a root that catches nothing: refused by the same rule | refused: as f3_03 | refused: \"a call of what is not one method of the program\" | ok ×2 | matches (refusal) |
| f3_04b | 004 with the caller that catches after the call. The call of the conditional operator under its canonical name with three inputs, `?:`(0, a, b), is owed: as `+`(1, 2) in f4_12, the canonical names are not written on 226 | refused: "The program has no method of this name. `?:`" | refused: "a call of what is not one method of the program" | no answer ×2 | owed: canonical call not written (c) |
| f3_05 | `test_overlap_assignment_no_resize_and_preflight`; 005: reversed `nums[::-1] := nums`, checksum 654 | refused: throws list | refused: index form (227 too) | no answer ×2 | (c): the slice write is not interpreted on 226 or 227 |
| f3_06 | contract example 006: `(a b c) := (b c a)` gives (2 3 1); checksum 231 | **231** | **231** | ok ×2 | matches |
| f3_07 | contract example 007: pointer neighbour `(p - 1)@` is 10 | **10** | **10** | ok ×2 | matches |
| f3_08a–c | `test_nested_conditional_and_failure_propagation`; 008: (1 0) → 10, (0 1) → 20, (0 0) → 30 | **10 / 20 / 30** | **10 / 20 / 30** | ok ×2 | matches |
| f3_09a–b | `test_structural_colon_context`; 009: flag 1 → `[1 3 5]` (135); flag 0 → `[2 4]` (24) | refused: throws list | refused: index form | no answer ×2 | (c) |
| f3_10 | `test_failures_and_exact_extreme_arithmetic` (SequenceStep); 010: `nums[::0]` caught gives 7 | not run (out of range / zero step: interpreter only) | refused: index form | not run / no answer | (c) |
| f3_11 | `test_scalar_negative_never_means_from_end`; table: `nums[-1]` is an invalid scalar index, refused | not run | **refused**: "a failure that no caller handles left the method that was started" | not run / ok | matches (interpreter); compiled not run |
| f3_12 | `test_only_selected_arm_runs_once`; 003 rule: the condition and the selected arm run once; 17 with two calls is 172 | **172** | **172** | ok ×2 | matches |
| f3_13a | `test_failures_and_exact_extreme_arithmetic` (huge): `slice(-10^150, 10^150, 10^150)` of `[1 2 3]` is `[1]` | not run | refused: index form | not run / no answer | (c) |
| f3_13b | same: `slice(10^150, -10^150, -10^150)` is `[3]` | not run | refused: index form | not run / no answer | (c) |
| f3_14 | `test_bounds_evaluate_in_order_and_reacquire_length`; `TERNARY_AND_SLICES.ru.md:60`: each bound once (3 calls) | refused: throws list | refused: index form | no answer ×2 | (c) |
| f3_15a | `test_overlap_assignment_no_resize_and_preflight` (FxShape); `:80`: three values into two places is refused | refused: throws list | refused: index form | ok ×2 (reason differs) | matches (refusal); reason is not FxShape: (c) |
| f3_15b | same, `:82`: a one-element RHS repeats: `nums[1:3] .: [9]` gives 99 | refused: throws list | refused: "a statement of this form is not interpreted yet" (227 too) | no answer ×2 | (c) |
| f3_15c | same, `:82`: a scalar fills the slice: `nums[1:3] .: 8` gives 88 | refused: throws list | refused: statement form (227 too) | no answer ×2 | (c) |
| f3_16a | `test_failures_and_exact_extreme_arithmetic` (ReceiverIndex, begin -1); `:131`: refused | not run | refused: "a call of what is not one method of the program" | not run / ok | matches (refusal); reason: (c) |
| f3_16b | same, end 9 past length 7 (`:131`): refused | not run | refused: as f3_16a | not run / ok | matches (refusal); reason: (c) |
| f3_16c | `:131`: strict `slice(nums 1 3)` is `[1 2]`; element 1 is 2 | refused: throws list | refused: strict call not one method | no answer ×2 | (c) |

Summary for file 3 (226): six programs match on both roads (f3_06, f3_07, f3_08a–c, f3_12); the interpreter matches f3_11 (refusal) and
f3_03b (42: the lazy conditional works there, with the caller that catches); f3_15a, f3_16a and f3_16b are refusals with the wrong reason. Everything else is refused in
words, for the reasons above. One silent divergence: the interpreter answers 42 for f3_03, the root that catches nothing (the translator refuses it, as the book says; owed by the interpreter, 229). f3_04b is refused by both roads (the `?:` call form is not written).

Host-only cases (no program; reasons in `MANIFEST.tsv`): the Python oracle sweep over bounds and steps (its rows are 001 and 002),
Python object identity, the order of start, stop and step (open by `TERNARY_AND_SLICES.ru.md:60`, «как в C»: the host test asserts one order,
the contract does not, so it is not checked), the length read after effects (needs an effect that changes the Array length), the Python
admission hook, the Python generator on the right-hand side, the Python split helpers (the LMX form is f3_09), the empty-target read and the
growing list in the overlap test, the Python float step and max_length, the helper `scalar_index_offset`, the failure propagation of the
nested conditional, and an empty Array literal with step -1.

### 27 December: the cover run for line 100 (test_nested_conditional_and_failure_propagation)

The uncovered parts were the counted arms (host 106: the selected innermost arm runs exactly once; the other arms make no calls) and the failure of the selected yes arm (host 109). The workflow `wf_bc806ae5-ccc` designed two counted programs: `f3_c100a` (130) and `f3_c100b` (110). The refutation rewrote their nested conditionals as a deferred method `inner` with a literal condition, because a conditional nested in a conditional with method-call arms, inside a parenthesized initializer, appears in no working program. Both give the expected value on both roads (`f3_c100a`: 1 * 100 + 30; `f3_c100b`: 1 * 100 + 10). The failure of host 109 is `f3_t100` (7 on both roads). Host-only: lines 101-104 (the host list, the lambda helper, the RawOccurrence wrappers), 107-108 (the SliceFailure class) and the assertRaises helper of 109. The constant 3 of host 105 is not a contract value; the contract value 30 is in `docs/spec/examples/expression_slices/README.md:19`.

Correction: the MANIFEST row of this test said the exception comes from the unselected branch. Host 109 selects the yes arm (r(1) = 1), so the failing arm is the selected one, as `f3_t100` uses it. The wording is corrected in `make_f3.py`, and the host-only line that repeated it is removed (the failure is covered by `f3_t100`).

## File 4: `docs/spec/tools/expression_grouping_reference.py` (428 lines; host tests `docs/spec/validation/expression_grouping_reference_test.py`, 38 methods)

Contract: `docs/spec/EXPRESSION_ALGORITHM.md` section 4 (priorities; power at 131 and right-associative; the unary threshold 130; `linear`),
line 125 (`10 * (2 + 3)` is 50), `docs/spec/OPERATION_FORMS.md:5` (the direct call of an exact name).
Programs: `f4-expression-grouping/programs/` (16), expectations `EXPECTED.tsv`, `MANIFEST.tsv` (**all 38 host tests**, each with its
disposition: a program, a cross-reference, the depth rule waiting for fable_pc, or host-only with the reason), generator `make_f4.py`.
Results: `build/mac-haiku/models-to-lmx-f4-v1.tsv` (27 December, 16:4x, both roads of 226).

| program | host test / contract (expected) | T: translator 226 | I: interpreter 226 | verdict T / I | class |
|---|---|---|---|---|---|
| f4_01 | `test_priority_and_right_associative_power`; §4: `1 + 2 * 3` is 7 | **7** | **7** | ok ×2 | matches |
| f4_02 | §4 and :125: `(1 + 2) * 3` is 9 | **9** | **9** | ok ×2 | matches |
| f4_03 | `test_priority_and_right_associative_power`; :199–201: `2 ** 3 ** 2` is 2 ** 9 = 512 | **512** (exit code 0 mod 256) | **512** | ok ×2 | matches |
| f4_04 | `test_power_and_unary_direction`; :201 (unary threshold 130 below ** at 131): `(-2 ** 2) + 10` is 6 | **6** | **6** | ok ×2 | matches |
| f4_05 | `test_power_and_unary_direction`; :211: `2 ** -2` depends on the numeric method | 0 | 0 | record ×2 | recorded: the integer method answers 0 on both roads (not expected by the contract) |
| f4_06 | §4 (C-like association): `10 - 3 - 2` is 5 | **5** | **5** | ok ×2 | matches |
| f4_07 | :125: `10 * (2 + 3)` is 50 | **50** | **50** | ok ×2 | matches |
| f4_08 | `test_required_side_cannot_be_synthesized`: `1 +` with no right side | refused: "the operation has no right operand" | refused (words) | ok ×2 | matches (refusal) |
| f4_09 | `test_single_argument_normalizes_with_source_identity`: `(1) + 2` is 3 | **3** | **3** | ok ×2 | matches (value; identity host-only) |
| f4_10 | §4: `2 * 3 + 4 * 5` is 26 | **26** | **26** | ok ×2 | matches |
| f4_11 | §4 (prefix): `-3 + 5` is 2 | **2** | **2** | ok ×2 | matches |
| f4_12 | `test_direct_and_grouped_use_one_method_and_one_formal_order`; OPERATION_FORMS:5: `+`(1, 2) is 3 | refused: "The program has no method of this name. `+`" | refused: "a call of what is not one method of the program" | no answer ×2 | owed: the canonical call of an operator is not written on 226 (as `++var` in f2_06) (c) |
| f4_13 | `test_linear_ignores_precedence_and_association`; :93: `linear(1 + 2 * 3)` is 9 | **9** | **9** | ok ×2 | matches |
| f4_14 | `test_assignment_refuses_a_left_group_without_a_place_before_any_store`: `(a 1) := (b a)` is refused | refused: "the left side of an assignment is a place" | refused: "a write to what is no place of an activation" | ok ×2 | matches (refusal) |
| f4_15 | `test_lone_place_is_the_assignment_occurrence`: `(a) := 5` gives a = 5 | **5** | refused: "an assignment of this form is not interpreted yet" | ok / no answer | (c) on the interpreter |
| f4_16 | `test_different_occurrences_keep_separate_effects`: two `get()` calls, each once; 2 calls → 22 | **22** | **22** | ok ×2 | matches |

Summary for file 4: thirteen programs match on both roads (f4_01–f4_04, f4_06, f4_07, f4_09–f4_11, f4_13, f4_14 and f4_16, with the two refusals
counted as matches); f4_05 is recorded (the contract leaves the method open); f4_12 is owed (the canonical call, class c), refused by both roads; f4_15 is refused on
the interpreter (class c). No silent divergence.

The depth tests (`test_data_required_depth_checks_both_spellings_and_accepts_zero`, `test_depth_is_not_obtained_by_planning`,
`test_demanded_transport_preserves_one_group_and_gets_depth_once`) are PENDING by fable_pc. The rest are host-only (the planner's shapes, the
binding objects, the links, the computed lmx, the admission hook) or cross-references (f2_13, f3_06, f4_09).

## 227: results (mac's tool, kernel 7098bae00)

- Tool: `build/mac/tool227/3/lmx`, sha256 `50ba7965cd98d8d7dcaf9e0c258f7cbe07ed6c86051541b06978b6d9c83376d2`, a self-build from the seed
  commit 04d781d92 with equal generations (mac's report). My copy in `build/mac-haiku/tool-227m/` is byte-identical (checked by sha256); the
  folder of mac is not changed. z1 (mac-opus's first generation) is not used for any verdict.
- Runner: built from 7098bae00 with that tool (`build/mac-haiku/lm3-runner-227m`, «BUILT … kernel source 7098bae00; runner 7098bae00»).
- Owed list (53 programs; `owed-227/`, both roads, `LMX_TESTS_COMMIT=7098bae00`): translator 26 ok, 9 record, 18 refused in words;
  interpreter 26 ok, 9 record, 16 refused in words, **2 WRONG (silent)**: M_link_c2 and M_link_c3 answer 0 and 1 where the refusal is expected
  (opus's override of 27 December). The same two answers were given on 226: the kernel behaviour did not change; only their expectation did.
  Compared with 226 for the same 53 programs, no other verdict changed.
- Book rows that do not pass on 227 (and did not on 226): `F_yield_loop_book` (both roads refuse: "A `yield` in the body of `fo…`"),
  `M_link_book` (both roads without answer), `H_path_read_book` (known; fix for 228).
- Empty text (`empty-text-227/`, 4) and variants (`empty-variants-227/`, 2): the translator answers 1 for all six. The interpreter answers 7
  for `empty_actual` and refuses the other five in words: "the running program holds no machine code of a method whose address is taken as
  `@`: join" — the rule about root run lines in the twins (`words-tw/RESULT-control-space.md`). A refusal in words, not a silent answer.
- The slice check on 227 (f3_05, f3_15b, f3_15c; `slices-227-m.tsv`): translator refused (throws list); interpreter refused in words, as
  on 226. The slice write is not interpreted on 227.
- Not run on 227 (as opus asked): the step, by-name, graph and array-field matrices.

## Correction

On 27 December I wrote that scalar depth 2 gives 3 (f1_04) and that a depth on scalars is an error (`OPERATOR_DEPTH.ru.md:77`). Neither
claim is from the author's text; both are withdrawn. The depth expectations wait for fable_pc.

## File 5: `docs/spec/tools/array_storage_reference.py` (48 host tests in `docs/spec/validation/array_storage_reference_test.py`)

Contract: `docs/spec/ARRAY_STORAGE.ru.md` (sections 1–7; the compatibility table of 2.2, lines 327–340; the table of section 3, lines 489–500; section 4.3).
Programs: `f5-array-storage/programs/` (101 programs after the 27 December cover run; the first 12 are the table above), `EXPECTED.tsv`, `MANIFEST.tsv` (**all 48 host tests**, with their dispositions), `SKIP.txt` (the programs that run on the interpreter road only, from `INTERPRETER_ONLY` and `COVER_INTERP`), generator `make_f5.py` (the cover programs are in `cover_cases.py`, the rewritten ones in `opus_cases.py`).

| program | host test / contract (expected) | T: translator 226 | I: interpreter 226 | verdict T / I | class |
|---|---|---|---|---|---|
| f5_01 | `test_array_declaration_without_initializer_has_an_instance_value`; section 2 (no zero fill is invented): write 5, read 5 | **5** | **5** | ok ×2 | matches |
| f5_02 | `test_named_array_assignment_keeps_existing_instance_and_type`; 2.2: `a := b` copies the elements: a[0] × 10 + a[2] = 79 | **79** | **79** | ok ×2 | matches |
| f5_03 | `test_generic_type_identity…`, `test_fixed_shape_and_unspecified_shape…`; :338: `[]int` of length 3 into `[3]int` is not an error (a warning): a[1] = 5 | **5** | **5** | ok ×2 | matches |
| f5_04 | `test_written_shape_contradiction_before_value_effects`; :340: `[3][2]int` into `[2][3]int` is a refusal | refused: "the Array does not take that shape" | refused (words) | ok ×2 | matches (refusal) |
| f5_05 | `test_both_unequal_row_forms…`, `test_partial_subarrays…`; :106 and 4.3: `[[1 2 3] [4 5]]` into `[2][3]int` is refused | refused (words) | refused (words) | ok ×2 | matches (refusal) |
| f5_06 | `test_exact_author_unequal_three_three_four…`; 4.3: a typed 3 3 4 form is a diagnostic | not run (interpreter only: the extra element would be written past the row on the compiled road) | refused: "the Array does not take that shape" | not run / ok | matches (refusal), interpreter only |
| f5_07 | `test_explicit_groups_cannot_exceed_multidimensional_rank`: `v :[]int [[1 2] [3 4]]`; at rank one the anonymous Structures open into one stream in source order (ARRAY_STORAGE.en.md:679): v[0] is 1 | **1** | **1** | ok ×2 | matches the contract (the older Python test expected a refusal) |
| f5_07a | the same case: the stream is 1 2 3 4, so `length(v)` is 4 | **4** | **4** | ok ×2 | matches the contract |
| f5_07b | the same case: `v[2]` is 3 | **3** | **3** | ok ×2 | matches the contract |
| f5_08 | `test_bad_flat_and_partial_coordinate_access`; section 3, first row: `arr[k]` is one linear index from 0 to length−1, also for rank > 1: `m[1]` is 2 | **2** | **2** | ok ×2 | matches (the expectation was corrected: a refusal was my error) |
| f5_09 | `test_one_unknown_extent_is_derived_from_type_and_length`; section 1 and 4.3: `[][3]int` with two rows; m[1][2] = 6 | **6** | **6** | ok ×2 | matches |
| f5_10 | `test_leaf_obtaining_is_once_in_source_context_and_order`: each leaf of a written list is obtained once, in order: 2 calls → 22 | **22** | **22** | ok ×2 | matches |

Summary for file 5: eleven programs match on both roads (the refusals counted as matches); f5_06 is refused by the interpreter only (the
compiled road is not run); f5_07, f5_07a and f5_07b give 1, 4 and 3 on both roads, as ARRAY_STORAGE.en.md:679 says (the older Python test expected a refusal). The other 35 host tests:
19 cited by acceptance rows (`array_computed`, `array_three_axes`, `array_pointer`, `array_links_copy`, `sys_array_fixed`, `sys_array_grow`,
`array_literal`, `array_listed_structures`, and others, by name), 16 host-only (slot allocation, pointer and void-pointer admission, link types,
Structure shapes, arena provenance, raw pointer storage: model objects).

### 27 December: the cover run for the uncovered lines of file 5

Opus's rule (point 19): a test with several assertions is not covered by a program that asks one. Each uncovered LMX-visible assertion of the M5 lines gets its own small program, or one program that answers a number made of parts that stand together. The expectations come from the contract sentences quoted in each program's header, never from a kernel run.

- **Design and refutation.** Workflow `wer2192eh` designed 61 programs for the 17 uncovered lines: a designer per group of lines, then an adversarial checker per group that recomputes every answer and checks every quoted line. 33 were kept as written, 24 were fixed, 4 were dropped (`f5_c249a`, `f5_c249b`, `f5_c522b`, `f5_c538a`): the first two refuse an open inner extent in the kernel's words, a limit rather than the contract's diagnostic; the last two use constructs that no working program writes yet.
- **Dropped on the run.** `f5_c259a` and `f5_c259b` refuse the same case in the same words ("is not interpreted yet"), so they are dropped too: the contract's diagnosis of missing geometry is not yet observed.
- **Added.** `f5_c022b`, the exact capacity 0 of host line 30. The first draft said the contract gives only `>=`, which was wrong: without a separate reserve record `sys.capacity` of a dynamic Array returns its length (`ARRAY_STORAGE.ru.md:233-234`), so with length 0 the capacity is 0. It gives 1 (capacity equals length) on both roads.
- **Results on kernel 227** (`rows-227-27dec-cover.tsv` and `rows-227-27dec-c022b.tsv`, both roads): 47 programs agree on both roads (values, and refusals that the contract words name on both roads). 7 refusals are on the interpreter road only: six are the implicit failure of an index past the end, which native L2 omits (html/LMX_semantics.en.md:2187), so the compiled road is not run for them (`f5_c214a`, `f5_c370a`, `f5_c441e`, `f5_c449p`, `f5_c449q`, `f5_c449r`); one is a pointer of another TYPE (`f5_c150b`, a satisfies check: no automatic satisfies call on compiled L2, html/LMX_semantics.en.md:1517). One is a translator defect: `f5_c139b`, whose C does not build (TinyCC takes the int, GCC 14 and clang do not; the interpreter answers 7, as expected). One is a silent interpreter defect: `f5_c115a` answers 0 where the contract requires a refusal (`html/LMX_semantics_guide.en.md:1093` and `:1095`, `ARRAY_STORAGE.ru.md:478`). The probe `f5_p115a` (`a != 0`, `dev/k3-work/mac-haiku/models-to-lmx/f5-array-storage/probe115/`) gives 1 on both roads: the value `a` is nonzero. It does not show that `a` equals the address of `d`.
- **Status of the M5 lines.** Covered on both roads: 22 (`f5_01`, `f5_t022`, `f5_c022a`, `f5_c022b`), 32, 43, 150 (the compiled road makes no automatic `satisfies` call, html/LMX_semantics.en.md:1517), 384, 394, 405. Covered on the interpreter road, the compiled road omitting the index check by the book (html/LMX_semantics.en.md:2187): 214, 370, 441 and 449. Owed for a defect: 115 (the interpreter does not check the TYPE at the address, html/LMX_semantics_guide.en.md:1093; the compiled road's 0 is what 9.1.4 allows: no automatic satisfies call there) and 139 (the translator's C needs a cast: TinyCC takes it, GCC 14 and clang do not). Owed for a form: 249 and 259 (the kernel's words), 522 and 538 (constructs written in no working program).
- **The rule of one `return:` per group** (WALK-NOTES section 74) is applied in all six generators by `one_return.py`: 46 repeated `return:` lines removed in 38 files, nothing added. The rewritten programs: `f5_t104` (take in its own group: 17 on both roads); `f5_t508` (20 on the translator; the interpreter gives a signal, -10, with `import: @layout`, reproduced twice); `f5_t508b` (the same without the import line: 20, and the interpreter answers in words, "a path that names no one value is not interpreted yet", with no signal). So the signal goes with the import line.
- **Corrections to the text above.** (a) `f5_05` is not a match on the translator: its refusal is the kernel's form words ("is not written in this position yet"); the interpreter's words are the contract's ("the Array does not take that shape"). (b) The expectation 21 of `f5_t508` came from an old model (WALK-NOTES section 73); the compiled 20 is no fault, because an edit of the graph does not reach the compiled code before an explicit compile (15.15.3). (c) The defect of `f5_t104` was the two `return:` lines of one group, not the translator.
- **Next.** M3:100, M6:234 and M6:248, in the same way (design, refutation, run), in opus's order; the diagnostic that `a` is the address of `d` (for `f5_c115a`) follows as a separate probe, not as coverage.

## File 6: `docs/spec/tools/test_array_expression_reference.py` (45 host tests)

Contract: `docs/spec/ARRAY_EXPRESSIONS.ru.md` (section 2: componentwise `A * B`, :46; section 3: depth; section 4.1: the matrix product `[*]`, :48; trace 5, :151) and `docs/spec/FUSION.ru.md` (fuse, the minimum; not written on 226).
Programs: `f6-array-expression/programs/` (12 programs: four from before the 27 December cover run and eight from it), `EXPECTED.tsv`, `MANIFEST.tsv` (**all 45 host tests**: 2 programs, 7 waiting for fable_pc (depth), 4 acceptance-row citations, 2 cross-references, 30 host-only with reasons), generator `make_f6.py`. Results: `build/mac-haiku/models-to-lmx-f6-v1.tsv` (226, 27 December, 18:19).

| program | host test / contract (expected) | T: translator 226 | I: interpreter 226 | verdict T / I | class |
|---|---|---|---|---|---|
| f6_01 | `test_plain_multiply_is_componentwise`; :46: componentwise `a * b` gives `[5 12; 21 32]`; c[0][1] = 12 | refused: "An operator applied to a whole Array is not written yet" | refused: "arithmetic on a pointer is not interpreted yet" | no answer ×2 | owed, with depth: the whole-array operator is not written on 226 (c) |
| f6_02 | `test_matrix_multiply_is_explicit`; 4.1 `[*]`: `[19 22; 43 50]`; c[0][0] = 19 | refused: "This operator sign in an expression is not written yet" | refused: "an operation of this sign is not interpreted yet" | no answer ×2 | owed, with depth: the matrix operator is not written on 226 (c) |
| f6_03 | `test_depth_zero_is_maximum_and_positive_two_matches` (depth 0): pending by fable_pc | refused: "an Array declared from a value that is not written" | refused: not a number | record ×2 | PENDING by fable_pc |
| f6_04 | `test_depth_one_rows_reach_base_dot` (depth 1): pending by fable_pc | as f6_03 | as f6_03 | record ×2 | PENDING by fable_pc |
| f6_05 | `test_depth_exceeding_rank_is_diagnostic_not_clipped`: pending by fable_pc | as f6_03 | as f6_03 | record ×2 | PENDING by fable_pc |

Summary for file 6: the two whole-array operators (componentwise and `[*]`) are refused by both roads owed, with depth: both roads refuse them in words, not written on 226; the
depth programs wait for fable_pc. No silent divergence.

### 27 December: the cover run for lines 234 and 248

Line 248 (`test_fixed_has_no_capacity_but_equal_length_dynamic_remains_dynamic`) is covered on both roads: `f6_c248a` refuses the capacity query of a fixed Array (host 253; `docs/spec/ARRAY_STORAGE.en.md:243`), and `f6_c248b` answers the capacity query of a dynamic instance and checks capacity >= length (host 255–256; `docs/spec/ARRAY_STORAGE.en.md:230`). Host-only: line 254 (a constructor capacity argument; LMX has no such argument) and line 257 (`capacity_entry`, a host attribute). The exact value 2 of line 256 is not stated by the contract (`ARRAY_STORAGE.en.md:228`, `:807–808`), so no program asserts it. The earlier program `f6_t248`, which expected 2, is removed on opus's decision (27 Dec): an expectation the contract does not give would turn red for no fault.

Line 234 (`test_whole_array_assignment_copies_elements_without_rebinding`) is owed. `f6_c234b` (length 4), `f6_c234d` (capacity refused on the fixed destination) and `f6_c234e` (the source stays its own instance; 15) agree on both roads. `f6_c234a` (the alias reads 5 6 7 8, so the destination keeps its instance; 15) gives 15 on the translator; the interpreter answers in kernel words ("a place of this TYPE is not interpreted yet"). The form is lawful, since the translator answers; the interpreter's debt goes to mac-numbers, who has the arrays and strides in the interpreter (opus, 27 Dec). To examine again after the five queries that come with 229: `sys.storage` of lines 239 and 243 (no working program writes it; `f6_c234c` was dropped by the refutation) and `sys.descriptor` of lines 239–244 (its result type is not stated). The parent equality of lines 235–236 has no LMX equality form stated.

## What is left

- Files 3–6 are done on 226 (file 6 and the catching callers ran; file 5 ran). The 228 candidate is awaited from mac; when it arrives, the
  owed list and the slice check are run on it, as on 227.
- The silent answer 42 of the interpreter for f3_03 (the root that catches nothing) is owed by the interpreter (229). f5_07 is closed:
  ARRAY_STORAGE.en.md:679 gives the stream 1 2 3 4 at rank one; both roads answer 1, 4 and 3 (f5_07, f5_07a, f5_07b).

## Dispositions of every test (corrected, 27 December 2026)

Opus asked for one table per model: the tests in all, the ones covered by an acceptance row (by name), by a program of mine, host-only (with the reason), and owed. The per-test rows are in [dispositions.tsv](dispositions.tsv): 189 rows, 185 distinct tests, the four tests shared by two models counted in both. The first pass of the workflow is kept unchanged in [dispositions-first-pass.tsv](dispositions-first-pass.tsv); [make_dispositions.py](make_dispositions.py) applies the corrections and writes the table.

| Model | Tests in all | Acceptance row (name) | Program (ids) | Host only | Owed (of which partial) |
|---|---:|---|---|---:|---:|
| M1 | 12 | 0: - | 1: f1_02 | 0 | 11 (0) |
| M2 | 31 | 0: - | 6: f2_01, f2_02, f2_03, f2_04, f2_07, f2_12 | 3 | 22 (2) |
| M3 | 15 | 0: - | 0: - | 2 | 13 (1) |
| M4 | 38 | 2: group_assign, refused_no_left | 4: f4_01, f4_03, f4_05, f4_09, f4_16 | 17 | 15 (4) |
| M5 | 48 | 5: array_count_interpreter, array_pointer, array_three_axes, rule_s1990_01a | 2: f5_03, f5_10 | 3 | 38 (7) |
| M6 | 45 | 0: - | 0: - | 3 | 42 (0) |

**Rules applied.** An acceptance row counts only when every row cited for the test is judged "same". A program counts only when it gives the answer on both roads (a value or an expected refusal that both roads give). A test is host-only only when it cites no LMX rule. Everything else is owed, and partial coverage is owed and marked "partial" in the reason.

**Corrections to the first pass (52 rows).** Five acceptance rows became programs (M2 69, 72, 75, 78 on f2_01–f2_04; M4 213 on f4_01 and f4_03). Six acceptance rows became owed, because the row is only partial (M4 88 and 221; M5 214, 355, 394, 405). Twelve programs became owed: refused in words on a road (M2 313 on f2_15; M4 431 on f4_14; M5 267, 421, 458 on f5_05) or partial (M2 97 and 167; M3 100; M4 76; M5 22, 32, 370). Thirty-one host-only tests became owed, because the test cites an LMX rule (M2 220, 227, 238, 267, 278; M4 165, 253, 375, 423, 470; 21 in M5). The list is in `dispositions.tsv` (column `first_pass`). Fourteen owed tests are partial: M2 2, M3 1, M4 4, M5 7.

**Second pass (after mac-finder's asserts and opus's order rule).** Test 469 (M5) stays host-only, pending the author: the contract does not state the refusal, and ARRAY_STORAGE.en.md:682–686 reads both ways. Test 253 (M4) is owed for fuse only: the value 50 is covered by f4_07 on both roads. Test 278 (M2) is owed as a form, a repeated named depth argument. Tests 53 (M1) and 267 (M2) wait for the author's ruling on nil or ABSENT for the omitted side. Test 111 (M3) is split: the order assert (line 125) is host-only, because the contract defines no order; the length read after the bound effects is owed.

**Open for the lead.**
- f5_07, f5_07a and f5_07b give 1, 4 and 3 on both roads (ARRAY_STORAGE.en.md:679–680; the Russian text says the same at 681–682). They are cases of the rank-one clause, not Python tests.
- The Python test 469 asserts a refusal at rank two (three group levels, axes (None, 2)). It stays host-only with that reason, and the LMX rank-two refusal is not written yet.
- f3_04b (the canonical call `?:`(0, a, b)) is owed: the same class as `+`(1, 2) in f4_12, which the kernel does not write on 226. The canonical-name rule is in dev/k3-actors/fable/DEPTH-AND-RECEIVER-NAMES-20261227.md (section 2.2), not in a contract file.
- `a * b` (componentwise, OPERATION_FORMS/ARRAY_EXPRESSIONS.ru.md:34–45) and `a [*] b` (matrix product, ARRAY_EXPRESSIONS.ru.md:162–182) are owed, with depth. Both f6_01 and f6_02 are refused in words on both roads.
- The contract says a nil is supplied for an omitted side (OPERATION_FORMS.md:253), while the Python test checks ABSENT (operand_depth_reference_test.py:56). It is recorded in the reason of M1 53 and M2 267.
- The contract has a conflict on the order of the slice bounds: TERNARY_AND_SLICES.ru.md:60 says start, stop and step are "not defined, as in C", but :196 says "start, then stop, then step".

**Known gaps (not fixed in this pass).**
- M1: f1_07 uses depth 0 where test line 58 asserts depth 2; f1_08b writes `1 .(1.5)+ 2` where test line 69 checks `admit_depth(1.0)`; f1_09 has no throw and no call counter, so the README claim "an obtain failure propagates; obtained once" is not shown by that program. The f1 MANIFEST has no row for test 60.
- MANIFEST mappings to correct on the next regeneration: M5 f5_07, f5_07a and f5_07b are mapped to test 469 (the rank-two refusal); M6 f6_04 is mapped to test 37 (which needs `.(1)[*]`).
- Contract examples without a Python test: f3_06, f3_07, f4_02, f4_06, f4_07, f4_10.
- Citations: f4_02 cites EXPRESSION_ALGORITHM.md:125 for (1 + 2) * 3 = 9, but line 125 gives 10 * (2 + 3) = 50; f4_11 cites :130, a blank line. M2 cites docs/spec/LMX_semantics.en.md:885 and :2137; the text is in html/LMX_semantics.en.md.
- The acceptance verdicts come from the rows' notes and the test names; no row was re-run for this table. The check's "same" for array_two_axes_index was wrong for M6 test 146 (the row checks adjacency, not the composite axis), so that test is owed now.
- M3 test 85 is owed (its canonical-call part), though f3_03b (42) and f3_12 (172) agree on both roads.
