# lookup callers (Names\arena_slot\lookup) in kernel/ at a705e6c4e

Calls: 1140 scanned. The kernel has 1141 call sites written as `Names\arena_slot\lookup(`; one of them is in a comment (builder.lm2:2987), so 1140 is the count of code calls. Files: 26.

Classes (one per call; the first kind in this order: compared-with-word, compared-with-name, handed-on, reassigned, read-only-other, asked-only):

- asked-only: 459
- handed-on: 305
- compared-with-word: 235
- read-only-other: 77
- compared-with-name: 37
- result-not-named: 18
- reassigned: 9

In a loop (a `while:` inside the same method): 509 of 1140; of them the loop head is a length or count (`cells`): 436.
Same cell asked again in the same method: 322 calls; of them in a loop: 120.
Cell handed to a method that itself calls the lookup (direct body only): 304 calls.

Top 20 methods by asks inside loops (method path; loop asks; of them loops over length or count):

| method | file | loop asks | over length/count |
|---|---|---|---|
| Walk\state_holder_text_to_int\own | walk.lm2 | 9 | 9 |
| Walk\state_holder_text_to_int\aliases | walk.lm2 | 9 | 9 |
| Unit\arena_state_root_to_out\entry | unit.lm2 | 8 | 8 |
| Interpreter\state_group_holder_same_from_count_present_taken_result_to_int\filled | interpreter.lm2 | 7 | 7 |
| Walk\state_slot_indent_text_to_int\array_local | walk.lm2 | 7 | 2 |
| Walk\state_slot_char_char_to_int\c_call | walk.lm2 | 7 | 0 |
| Walk\state_name_to_ref_lmx\aliased | walk.lm2 | 7 | 7 |
| Walk\state_step_out_to_int\advance | walk.lm2 | 7 | 7 |
| Walk\state_method_faults_to_int\read_list | walk.lm2 | 7 | 7 |
| Builder\arena_level_name_to_ref_lmx\signed | builder.lm2 | 6 | 6 |
| Interpreter\state_holder_to_int\reached | interpreter.lm2 | 6 | 6 |
| Walk\state_slot_indent_text_to_int\statement_once | walk.lm2 | 6 | 6 |
| Interpreter\state_structure_to_int\statements | interpreter.lm2 | 5 | 5 |
| NativeRows\arena_base_bytes_count_from_to_found_met\reached | native_rows.lm2 | 5 | 5 |
| NativeRows\state_slot_char_char_to_int\c_made | native_rows.lm2 | 5 | 0 |
| Unit\arena_entries_declarations_methods_errors_to_int\write | unit.lm2 | 5 | 5 |
| Walk\state_many_text_to_int\assigned | walk.lm2 | 5 | 2 |
| Walk\state_slot_indent_text_to_int\cells | walk.lm2 | 5 | 5 |
| Walk\state_holder_text_to_int\result_type | walk.lm2 | 5 | 5 |
| Walk\state_group_to_ref_lmx\result | walk.lm2 | 5 | 5 |
