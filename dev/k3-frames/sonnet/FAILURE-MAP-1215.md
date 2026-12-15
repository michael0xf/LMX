# Failure map of the 27-entry net on 99bc0c709 (15 December 2026)

Author: sonnet. Built from outputs that already existed, no new run: the net of k3-dc2 @ 0758d38b3 (kernel and tests byte-identical to main 99bc0c709), receipts
20261215-154337-a3278109a5c6 (binding, data_contract, expression) and 20261215-160209-0d36496b2803, -160646-65263eb7c40d, -161052-1cfe9d81fcc1 (the other 24 entries), plus the
sources of the kernel and the corpora read for each class. Confidence is marked on every class: PROVEN (output plus the code or the rule that explains it), PROBABLE
(the code explains it, the output does not contradict it), PROBE (one cheap run is needed before the cause can be stated).

## 1. Summary

98 failing items in 8 entries (binding 3, typing 15, expression 44, static 3, lower 1, lower_run 18, s3a_machine 13, l1_unit 1; the exit codes 3, 18, 88 of lower, lower_run and
l1_unit are a code, an item count and a check number, not case counts). Each is placed in exactly one class by its root cause.

| Class | Root cause (one line) | Cases | Owner (proposed) | Size | Depends on | Confidence |
| --- | --- | ---: | --- | :-: | --- | --- |
| C1a | user operators are registered in `sys.operators` by the language rules; nothing prepares or installs the registry, the corpora still declare operators by `operatorPriority` | 31 | registry slice (unassigned; I can take it) | L | two rulings (section 3) | PROVEN |
| C1b | the per-operator priority of the corpora is a removed feature (user operations share the highest precedence); the cases assert the old trees and the old E18/E19 values | 18 | same slice; Opus rules which cases die | M | C1a, ruling R2 | PROVEN (rule), PROBABLE (each tree) |
| C2 | `sys.priority("name that is no sign")` is not refused B10 | 3 | me, after one probe | S | none | PROBE |
| C3 | the name of a TYPE with a template is a Structure of slots written as text: low bytes of pointers | 13 | me: printer slice WRITTEN (k3-print @ a4fce4a78) | S | its slot, then a refreeze | PROVEN |
| C4 | tests/s3a_machine.lm2 and its reference encode the 12 December counter-descriptor design that redisign 5 replaced | 13 | me, after C3; Opus pins what the machine checks now | M | C3, ruling R3 | PROVEN |
| C5 | ordinary calls need their own invocation frame (`kernel3_separate_invocation_frames_pending`) | 6 | Terra, D1 | L | D1 | PROVEN |
| C6 | the TYPE of a callee's place, or of an own place that is a one-cell declaration, is not spelled: `place_type` | 9 | Terra, D1, consuming BindingData (published) | M | D1, my contract | PROVEN |
| C7 | a statement that is a one-cell declaration (`value :int Target\run(...)`) has no statement writer: `statement_field` | 3 | Terra in D1 or me | M | C5 for the three to turn green | PROVEN |
| C8 | L1Unit refuses the lowered text of `lexical_place_without_a_frame` (an index square after a path in a one-cell value) | 1 | me, after one probe | S/M | none | PROBE |
| C9 | l1_unit check 88: the C text of the `sys.alignof` probe differs from the expected text | 1 | me, after one probe | S/M | none | PROBE |

Total 98. Per entry: binding 3 = C1a; typing 15 = C1a 4 + C3 11; expression 44 = C1a 24 + C1b 18 + C2 2; static 3 = C2 1 + C3 2; lower 1 = C5; lower_run 18 = C5 5 + C6 9 + C7 3 + C8 1;
s3a_machine 13 = C4; l1_unit 1 = C9.

## 2. The classes

### C1a. User operators are not registered (31: binding 3, typing 4, expression 24)

Cases. binding: operator_binary, operator_prefix, operator_path. typing: word_explicit_result, word_generic_infix, word_generic_prefix, word_generic_suffix. expression: both_inputs_same_method,
malformed_second_marker, malformed_third_input, matrix_word, one_data_concrete_type, one_data_infix, one_data_prefix, one_data_suffix, one_data_zero, path_operation_deep, path_operation_doc,
path_operation_prefix, path_operation_suffix, required_both, required_left_absent, required_left_suffix, required_right_absent, required_right_prefix, word_bilateral, word_generic_args,
word_prefix, word_suffix, word_with_depth, word_without_depth.

Symptom. The operator word is bound as a plain Structure (`name plus -> structure 0 5`, expected `operator`), the expression keeps a path step (`(\ Actions accelerate)`, expected `(pre accelerate 8)`),
operands vanish (`200` for `200 Percent\addPercent 5 * 2`).

Cause (PROVEN). The rules (html/LMX_semantics.en.md 586-588, LMX_grammar.en.md 779-796): a user operation is registered in `sys.operators`, records `{operation :@, template :lmx}` with `left`/`right`
0 or 1; `operatorPriority` in DATA no longer makes a method an operator. In the kernel the only consumer is Operand\walk_operation_row_to_int read -> OperatorRegistry\arena_registry_operation_to_int
uses over `walk\operators`; `walk\operators` is 0 in Binding\arena_roots_target_to_ref_walk make and its only setter Binding\walk_registry install (binding.lm2 ~3461) has NO caller in the kernel or
in any test; there is no preparer that reads `sys.operators` of a program and resolves its names to method addresses. The corpora (binding, typing, expression) still declare operators as
`operatorPriority: "+"` DATA fields. So every operator case is blind by construction.

Missing feature: (1) a preparer: program `sys.operators` records -> registry Structure (names resolved to addresses, template left/right validated), (2) installing it into the walk in the three
harnesses (BindingCheck, TypingCheck, ExpressionCheck) and in the real entry point, (3) corpus migration: each operator case gains its registration, loses `operatorPriority`.
Owner: the registry slice. Size L (a design ruling, a preparer of about 150 lines, three harnesses, 31 sources and their expected texts). Dependencies: R1 and R2 of section 3.
The rules about omitted sides and `required` (E22, E19 for `required_*`, `malformed_*`) and the depth modifier (E9/E10 for `word_with_depth`) ride on the same wiring and may need adjusting after it.

### C1b. Priority is a removed feature (18 expression cases)

Cases. priority_above_assignment_binds_inside, priority_least_int_suffix, priority_literal_above_a_product, priority_literal_below_a_sum, priority_negative_binds_outside_assignment,
priority_not_defined_is_refused, priority_of_a_power, priority_of_a_product, priority_of_a_sum, priority_of_a_sum_and_more, priority_of_a_sum_less, priority_positive_below_assignment_is_the_same,
priority_with_a_group (13); refuse_priority_below_int, refuse_priority_beyond_int, refuse_priority_floating, refuse_priority_of_a_name, refuse_priority_of_a_prefix_only_sign (5).

Cause (PROVEN as a rule, PROBABLE per tree). "User operations occupy the highest expression-precedence group" and the grammar example `200 Percent\addPercent 5 * 2` is 420 (LMX_grammar.en.md 796):
the thirteen priority trees assert `(addPercent 200 (* 5 2))`-style groupings that depend on a per-operator priority, and the five refuse_* assert E18/E19 on the value of `operatorPriority`, a field that
no longer exists. They cannot become green by wiring; they must be rewritten for the highest precedence (the trees change) or deleted. Owner: the registry slice; Opus decides which survive (R2).
Size M after C1a (about 18 expected texts re-derived by hand against the rule).

### C2. `sys.priority` of a name that names no sign (3: expression refuse_priority_name_in_code, refuse_priority_of_an_unknown_name, static refuse_priority_of_no_sign)

`sys.priority(name)` is still a language operation (LMX_semantics.en.md 681-685), and a string that names no operation is B10. Expected `refused B10 ...`; actual a listing in which `sys\priority`
is a path step typed `<int>` and `"nosuch"` a `[]char` (`(\ sys<?> priority:<int>)<int>`). The code that raises B10 (expression.lm2 ~201-230) is not reached: the call is not seen as the system word.
It failed the same way at ab76191ff, so it is not from g1, D6 or the DATA contract. PROBE: one binding/expression probe of `sys\priority("nosuch")` against `sys.priority("nosuch")` (the corpus spells it with a
backslash, the language with a dot; `dotted()` in Binding handles only the dot). Likely a stale spelling in the corpus or a missing step for `sys\priority`. Size S. Independent.

### C3. A template TYPE is written as text from its slots (13: typing extent_* 4 and counted_* 7, static s8_name_keeps_the_tree and s8_call_keeps_the_tree)

PROVEN (answered to Opus on 15 December; evidence in SONNET-K3-G1-NET-REPORT-1215 correction): Types internal_name/template_name return the raw expression Structure of a TYPE with a template;
Printer state_value type wrote its slots as characters, so the output holds the low byte(s) of 8-aligned pointers (every garbage byte is a multiple of 8; ASan cannot see it). Fix WRITTEN, not run:
k3-print @ a4fce4a78 (Printer arena_head text; internal_name text or 0; four test sites). After the run the expected texts are frozen from the actual (the template shows as the head as written,
`[a + 1]int`, `[](n)int`; check `list code X:` against `<X>`). The typing counted_* cases also expect the place row `v<?>` while the actual prints a TYPE there (garbage now); after the fix that row will show a head, not `?`:
to be confirmed by the run and refrozen if so. Size S, my slot is queued after the names-index slot. Independent.

### C4. s3a_machine tests the replaced counter design (13: m01 m02 m03 m04 m05 m06 m07 m08 m09, p1, g1, t1, t2)

PROVEN. The test (header of tests/s3a_machine.lm2) pins "the template name and the fields of the counters Structure", renaming a counter after the bind (modes 4 and 5), and "one type for a pair" whose
counters differ only in their names (mode 2, p1). Since redisign 5 the template is the whole head as written and "a display spelling never serves as type identity; never rename counters"
(types.lm2 template_name, builder.lm2 arena_head_status_template_to_ref_lmx). Three symptoms of one premise: (a) m02 m03 m07 g1 print garbage names (C3), (b) m01 m04 m05 m06 m08 m09 t1 t2 stop with
`check error 14`, PROBABLE cause: a part of the head (a literal or empty square, the `@` word) is not a counter word and the loop assumes counters only, (c) p1 gets "different types" where the old design said "one type",
which is the NEW rule (two heads with different words are two recipes). The test and the reference need rewriting for the new design, not repair. Owner: me after C3; Opus pins what the machine cases
assert now (R3). Size M (13 cases; modes 4 and 5 may go). Depends on C3.

### C5. Separate invocation frames (6: lower 1, lower_run 5)

Cases. lower (the selected call tree), lower_run or_stops_at_a_true_left, or_goes_on_at_a_false_left, and_stops_at_a_false_left, and_goes_on_at_a_true_left, lexical_place_with_the_frame.
PROVEN: lower_call.lm2 279 and 327 and lower_synth.lm2 71 refuse `kernel3_separate_invocation_frames_pending` for any ordinary call (`number != 0 && result\kind != variable`): the old shared-e.cells
call is retained as draft code, never emitted. Owner Terra, D1 (K3-D1-DESIGN). Size L. This is the critical-path class: C7's three cases and most of lower_run reach it next.

### C6. The TYPE of a place is not spelled (9 lower_run: sum_literals, sum_nested_actual, sum_through_doubled, fill_shares_the_frame, recursion_with_a_copy, recursion_on_the_shared_place, ref_default_in_the_entry, ref_default_address, ref_bare_method)

PROVEN by the code path for the first six, PROBABLE for the three ref_*. LowerRef job_slot_to_int spelled reads the row of the place in the walk of the method being lowered (job\grouping\binding), and the owner
of a callee's DATA (Lower job_data_to_int owner, lower.lm2 ~440-466) is made from the CALLER's job. The places of a CALLEE (`int: a`, `int: b` of `pair`; also `a`, `n` of the same-named groups of fill_shares_the_frame
and the recursion cases) are NAMEs of the callee's DATA: their rows are in the callee's walk, not the caller's, so Lower binding_slot_to_int group_text finds no row and returns 2: `place_type`.
For an own place that is a one-cell declaration (`add :@ @Pair\sum`) Lower arena_slot_to_int type_text accepts only a record or a Frame and returns 2. Both go away when the lowerer takes the places of the owner
and of the call target from the DATA contract (Binding walk_to_ref_data own, walk_result_to_ref_data target: formals with head, type, source), which is what the contract was made for. Owner Terra in D1. Size M inside D1.

### C7. A one-cell declaration as a statement (3 lower_run: named_actual_effect_order, ref_call_through_a_reference, ref_assignment_and_actual)

PROVEN. lower.lm2 ~1295-1323: the statement writer handles a record (literal value), a keyword atom and a Frame; every other field kind is `statement_field`. The single declaration with a computed value
(`value :int Target\run(y := Counter\next(), x := Counter\next())`, `x :int add(5 3)`) is field kind `declaration` (Printer\field\declaration = 14), written by the Builder as ONE cell. It needs a statement
writer that reads the head and the value cells with the shared reader (Builder arena_place_declared_to_ref_lmx head, cell 1 onward) and writes what the Frame form wrote. The three cases then meet C5 (they call).
Size M, in the lowerer. Owner Terra with D1, or me on request (it is separable and has no dependency for the writer itself).

### C8. L1Unit refuses the lowered text of lexical_place_without_a_frame (1)

The lowerer emitted `lm_x1 :@Frame_1 e\cells[0]` (a one-cell declaration whose value is a path with an index square). L1Unit refuses: at ab76191ff "a composite head is printed only as a square glued after a
word ... the occurrence form [N]f is not printed yet", at 99bc0c709 "a language Array ([]: or []T, [N]T) has no C header form". The message changed with g1, so the reading of this shape changed; the case was
failing before. PROBE: print the L1 graph of the line. Size S/M (L1Graph/L1Headers reading of a head followed by an indexed value). Independent.

### C9. l1_unit check 88 (1)

Passed 86 after D1; fails at 88: the C text generated for `n1 :size_t sys.alignof(int)`, `n2 :size_t sys.alignof(@byte)`, `n3 :size_t sys.alignof(@)` (one-cell declarations with a system call as value) differs from
the expected `size_t n1 = offsetof(struct { char c; int v; }, v); ...`. The output holds no text, so the difference is unknown. PROBE: print the generated text at check 88 (one native, l1_unit only). The failure is the
same on main and on every candidate tree, so it is not from my slices. Size S/M. Independent.

## 3. Rulings and decisions that gate the work (for Opus)

- R1. The source form of an operator registration in a test case (and in a program). The rule says `sys.operators` is "ordinary LMX data". The corpora need one concrete spelling per case; the preparer reads it.
- R2. Which priority cases survive: the grammar rule (highest precedence) gives new trees for the thirteen `priority_*`; the five `refuse_priority_*` that validate `operatorPriority` values have no object.
- R3. What the s3a machine cases pin under the new template design (head text as written, identity by graph, marker axis); modes 4 and 5 (rename trip) probably end.

## 4. Order to green and parallel work

1. Wave 1, no dependencies, can run in parallel: C3 (written, slot queued; 13 green after the refreeze), one probe run for C2 + C8 + C9 (three small questions, one slot), the rulings R1-R3.
2. Wave 2: D1 (C5, C6, C7: 19 items, Terra; the DATA contract it needs is on main), C4 (after C3 and R3).
3. Wave 3: the registry slice (C1a, C1b: 49 items, the largest group, after R1 and R2).
Items that turn green by wave if all go well: wave 1 up to 18 (13 + 3 + 1 + 1), wave 2 up to 32 (19 + 13), wave 3 up to 49 (31 + 18, fewer if cases die).
Not in this map: the draft gates (binding_draft, expression_draft, lower_draft) and the ASan/UBSan subset of the WSL run; they were not run in the net.

## 5. Evidence (absolute paths, my scratchpad)

C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/native/: run_dcr_binding.txt, run_dr_typing.txt, run_dcr_expression.txt, run_dr_static.txt,
run_dr_lower.txt, run_dr_lower_run.txt, run_dr_s3a_machine.txt, run_dr_l1_unit.txt (the 99bc0c709 net, references of that tree); base outputs of main ab76191ff: run_mb_*.txt; class membership: s23/failure_classes.json.
