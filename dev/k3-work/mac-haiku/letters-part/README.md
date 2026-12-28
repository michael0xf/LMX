# letters-part: the letter check of 231 over the clean 230 (mac-haiku, 28 December 2026)

## What the part changes
Files lmx-dev/kernel-3/kernel at be5e0b91d, as exact-text insertions (apply.py):
- names.lm2: group to_ref_char with method bare_letter, the one place of the words of the refusal; group bytes_count_to_int (bare, letters): the check by the bytes of a name.
- l1_emit_decl.lm2: the rule bare_letter takes its words from Names\to_ref_char\bare_letter(); the check of a local name, an input or a data field before it is printed, above the comment of if: name = 0.
- interpreter.lm2: the check in state_slot_name_record_to_int\declare; the check of the called method in state_group_method_to_int\started by the field name_checked; the reset of the field in state_group_method_to_ref_InterpreterHead\found; both refusals take their words from Names\to_ref_char\bare_letter().
- layout.lm2: the field name_checked :int in InterpreterHead (apart from letters in WalkState).
- unit.lm2: the check of the method name right after node := state\reach[number_now - 1U]; the refusal goes to the list state\refused (the rule, code 11), return: 1.

## Apply
    python3 apply.py <folder kernel of lmx-dev/kernel-3 at be5e0b91d>
Checked: on git archive be5e0b91d lmx-dev/kernel-3/kernel the first run gives files equal byte for byte to the overlays in dev/k3-work/mac-haiku/bare-letters/kernel-3/kernel; the second run changes nothing. The generation with these overlays: build/mac-haiku/letters-gen-overlay2, GENERATIONS EQUAL.

## The words of the refusal
"a bare name of executed code has a letter outside the Greek letters of grammar 1.2: write the name in backquotes"
- translator: refusal at code 11 (state\refused); the diagnostic names the name: "at the name число", "in Probe\Α" (tool.lm2:1493; corrected by opus). The list states the words of the rule; the method name follows from the diagnostic.
- interpreter: state_rule_to_int\refuse with this text; the answer 126 "a call of a post was not made: ..." carries the same words (checked on L02_letter and L08_letter).

## Results (generation overlay2, both roads)
Compiled road, 16 rows: PASS 9 (L01, L03, L05, L06, L07, L09, L10, L11, L12); refused 7: L02, L04, alpha_local, alpha_method, omicron_local by the words of the rule; L08 refused by the general words of the translator "the native rows and thunks of the unit are not written" (not the words of the rule; expected REFUSED); L13 refused "the name is not declared Arena".
Pairs, 2 rows: P1 cena_bare_call refused by the words of the rule; P2 cena_backquoted_call PASS.
Interpreter road, 11 rows: PASS 6 (L01, L06, L07, L10, L11, L13); refused 5: L02_letter and L08_letter (126 with our words), alpha_local_letter, alpha_method_letter, omicron_local_letter (the translator's refusal by the words of the rule).

Open:
- L13 (sys_names_roundtrip): on the compiled road the program in programs/ is refused "the name is not declared Arena" (the import: @layout does not resolve there). The same program placed in tests/ PASSES on the compiled road (result 0, checked on the clean 230 and by the same placement in the generation). The interpreter road passes it in programs/. So the cause is the placement of the program, not the kernel; the row of L13 should point to tests/.
- The name of a method is not printed by the interpreter's refusal; the words of the rule do not carry the name (recorded; does not hold the release).

Changes against the first run: ACCEPTANCE-CHANGED.tsv (18 rows, the rows whose answer changed and the new ones).
