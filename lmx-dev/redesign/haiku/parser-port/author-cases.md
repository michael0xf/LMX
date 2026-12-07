# Parser test set (tests/parser/current): classification under the 6 December 2026 rule

Prepared for the lead; no expected output was changed. Source of the rule: work_plan.md lines 207-236 (author, 6 Dec 2026): 
(1) explicit close optional in every context, a dedent of any number of levels closes nesting; 
(2) a `---` line of 3-80 dashes keeps its structural role; (3) return has no trailer role, it acts only where written; 
(4) P0 keeps end as an ordinary node, its handling belongs to the semantic consumer.

## Items for the lead

The lead checks these against the grammar before anyone edits the set. No expected output was changed.

1. **Count mismatch.** `tests/parser/current/expectations.json` holds 556 records for 499 distinct paths (494 current,
   5 imported), and 109 records with exit 1. `tests/parser/README.en.md` (lines 3 and 21) says 531 records for 474
   input files (469 current and 5 imported). The difference is 25 records and 25 current paths (checked in the file).
2. **Four names say "refused" but record exit 0** (checked for every record of each path):
   - `empty_colon_then_statement_refused.lmx`
   - `empty_end_other_target_refused.lmx`
   - `graph_refused_unclosed.lmx` (two graph records, `lines` and `chunk`, both exit 0)
   - `nested_record_empty_ping_refused.lmx`

   Under rule 1 a block is no longer unclosed for lack of an explicit close, so the name `unclosed` may not describe the
   expectation any more. Whether the name or the recorded status is wrong is the lead's decision.

## Scope and sources

- Case files: 726 (725 .lmx, 1 .lm2); 132 sit in cohort subdirectories (call_data_revision, prefix_revision_2026-12-01, imported_revision_2026-12-01, data_frames, dynamic_binding).
- Expected outputs: tests/parser/current/expectations.json holds 556 records for 499 distinct paths (494 current, 5 imported); 109 records exit 1 (refusals). Golden files in the folder: 61 *.out and 63 *.tree. Pending cohorts: five pending.json files.
- Discrepancy with tests/parser/README.en.md: the README says 531 records for 474 distinct inputs (469 current and 5 imported). The file has 556 records and 494 current paths: 25 more of each than the README states.
- Name/exit mismatches (names say refused, the expectation exits 0): empty_colon_then_statement_refused, empty_end_other_target_refused, graph_refused_unclosed, nested_record_empty_ping_refused (all classified decide).
- Status column: accepted/refused come from the expectation exit code; mixed = the modes disagree; 'accepted (pending)' = no exact output, status from the cohort's stated property; 'refused (name only)' = no output, refusal from the name.
- Rule column: the numbers of the rule forms the case uses (1 close, 2 fence, 3 return, 4 end); '-' = none. Classification: changes = the expectation changes under the rule; decide = the author must decide; unchanged = the expectation stands.
- Method: the input text and the expected tree were scanned for the four forms. A tree showing 'Tail cutter trailer spelling=...' is a trailer role that the rule removes; a tree showing 'head="return"' or 'head="end"' is already an ordinary item. Pending rows are classified from their cohort's stated property and the source words. Row descriptions for unchanged cases are derived from the file name and family.

- Ordinary-item forms in expected trees: a bare return after a block is 'atom "return"' at the outer level (for example if_then_bare_return, *_is_item cases); a return or end with a colon is 'frame head="return"' or 'frame head="end"'. Both are unchanged by the rule. The removed form is 'Tail cutter trailer spelling="return"' or '... spelling="end"'.
- Expected outputs contain no close, closed or unclosed word; those words occur only in case names and authority text.

## 1. Case table

| case | accepted or refused | what it tests | classification | rule |
|---|---|---|---|---|
| assign_colon_space_equal_refused.lmx | refused | assignment colon: assign colon space equal refused | unchanged | - |
| assign_group_after_indent.lmx | accepted | assignment colon: assign group after indent | unchanged | - |
| assign_group_call_glued.lmx | accepted | assignment colon: assign group call glued | unchanged | - |
| assign_group_call_semicolon.lmx | accepted | assignment colon: assign group call semicolon | unchanged | - |
| assign_group_call_spaced.lmx | accepted | assignment colon: assign group call spaced | unchanged | - |
| assign_group_in_field.lmx | accepted | assignment colon: assign group in field | unchanged | - |
| assign_group_token_end.lmx | accepted | assignment colon: assign group token end | unchanged | - |
| assign_group_two_groups.lmx | accepted | assignment colon: assign group two groups | unchanged | - |
| assign_kept_double_colon_call.lmx | accepted | assignment colon: assign kept double colon call | unchanged | - |
| assign_kept_frame_glued.lmx | accepted | assignment colon: assign kept frame glued | unchanged | - |
| assign_kept_frame_spaced.lmx | accepted | assignment colon: assign kept frame spaced | unchanged | - |
| assign_kept_head_double_colon.lmx | accepted | assignment colon: assign kept head double colon | unchanged | - |
| assign_kept_head_group_colon.lmx | accepted | assignment colon: assign kept head group colon | unchanged | - |
| assign_kept_in_call.lmx | accepted | assignment colon: assign kept in call | unchanged | - |
| assign_kept_in_group.lmx | accepted | assignment colon: assign kept in group | unchanged | - |
| assign_kept_in_index.lmx | accepted | assignment colon: assign kept in index | unchanged | - |
| assign_kept_index_group_assign.lmx | accepted | assignment colon: assign kept index group assign | unchanged | - |
| assign_kept_no_value.lmx | accepted | assignment colon: assign kept no value | unchanged | - |
| assign_kept_slice.lmx | accepted | assignment colon: assign kept slice | unchanged | - |
| assign_kept_two_names.lmx | accepted | assignment colon: assign kept two names | unchanged | - |
| assign_token_bare.lmx | accepted | assignment colon: assign token bare | unchanged | - |
| assign_token_first_in_group.lmx | accepted | assignment colon: assign token first in group | unchanged | - |
| blank_01_factory.lmx | accepted | blank-line rule: blank 01 factory | unchanged | 3 |
| blank_02_deep_then_root_declaration.lmx | accepted | blank-line rule: blank 02 deep then root declaration | unchanged | - |
| blank_02b_root_dash_before_blank.lmx | accepted | blank-line rule: blank 02b root dash before blank | unchanged | 2 |
| blank_03_blank_is_spaces_and_tabs.lmx | accepted | blank-line rule: blank 03 blank is spaces and tabs | unchanged | - |
| blank_04_many_blanks_start_inside_end.lmx | accepted | blank-line rule: blank 04 many blanks start inside end | unchanged | - |
| blank_05_single_newline_continues.lmx | accepted | blank-line rule: blank 05 single newline continues | unchanged | - |
| blank_06a_indent_after_blank_one_level.lmx | accepted | blank-line rule: blank 06a indent after blank one level | unchanged | - |
| blank_06b_same_text_at_start_one_level.lmx | accepted | blank-line rule: blank 06b same text at start one level | unchanged | - |
| blank_06c_indent_after_blank_two_levels.lmx | accepted | blank-line rule: blank 06c indent after blank two levels | unchanged | - |
| blank_06d_same_text_at_start_two_levels.lmx | accepted | blank-line rule: blank 06d same text at start two levels | unchanged | - |
| blank_06e_indent_after_blank_three_levels.lmx | accepted | blank-line rule: blank 06e indent after blank three levels | unchanged | - |
| blank_06f_same_text_at_start_three_levels.lmx | accepted | blank-line rule: blank 06f same text at start three levels | unchanged | - |
| blank_07_comment_line_is_not_blank.lmx | accepted | blank-line rule: blank 07 comment line is not blank | unchanged | - |
| blank_08a_blank_inside_block_text.lmx | accepted | blank-line rule: blank 08a blank inside block text | changes: end: doc closes a === block text after a blank line | 4 |
| blank_08b_blank_inside_raw_comment.lmx | accepted | blank-line rule: blank 08b blank inside raw comment | unchanged | - |
| blank_09a_blank_with_open_paren_refused.lmx | refused | blank-line rule: blank 09a blank with open paren refused | unchanged | - |
| blank_09b_blank_with_open_bracket_refused.lmx | refused | blank-line rule: blank 09b blank with open bracket refused | unchanged | - |
| blank_10_mix_two_blocks.lmx | accepted | blank-line rule: blank 10 mix two blocks | unchanged | 1 |
| blank_10b_mix_two_blocks_at_column_zero.lmx | accepted | blank-line rule: blank 10b mix two blocks at column zero | unchanged | 1 |
| blank_11a_eof_with_final_lf.lmx | accepted | blank-line rule: blank 11a eof with final lf | unchanged | - |
| blank_11b_eof_without_final_lf.lmx | accepted | blank-line rule: blank 11b eof without final lf | unchanged | - |
| blank_12a_crlf.lmx | accepted | blank-line rule: blank 12a crlf | unchanged | - |
| blank_12b_cr.lmx | accepted | blank-line rule: blank 12b cr | unchanged | - |
| blank_12c_lf.lmx | accepted | blank-line rule: blank 12c lf | unchanged | - |
| blank_14_mix_only_then_blank_then_declaration.lmx | accepted | blank-line rule: blank 14 mix only then blank then declaration | unchanged | - |
| blank_14b_pending_mix_then_blank_then_indent.lmx | accepted | blank-line rule: blank 14b pending mix then blank then indent | unchanged | - |
| blank_15_empty_colon_then_blank.lmx | accepted | blank-line rule: blank 15 empty colon then blank | unchanged | - |
| blank_16_level_jump_without_blank_refused.lmx | refused | blank-line rule: blank 16 level jump without blank refused | decide: three-level dedent without a blank line refused (2026-11-20 check 16); rule 1 accepts any dedent | 1 |
| blank_17_dots_layout_then_blank.lmx | accepted | blank-line rule: blank 17 dots layout then blank | unchanged | - |
| blank_18b_dashes_closer_then_blank_then_deeper.lmx | accepted | blank-line rule: blank 18b dashes closer then blank then deeper | unchanged | 2 |
| brace_in_protected_content.lmx | accepted | brace content: brace in protected content | unchanged | - |
| call_data_revision/closed_structure_then_column0_return.lmx | accepted (pending) | call/DATA revision (pending): closed structure then column0 return | changes: pending: column-0 return closes the structure today (rule 3); end words are also present (rule 4) | 3,4 |
| call_data_revision/composed_head_array_bare_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): composed head array bare return is item | unchanged | 3 |
| call_data_revision/composed_head_array_value_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): composed head array value return is item | unchanged | 3 |
| call_data_revision/composed_head_ref_bare_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): composed head ref bare return is item | unchanged | 3 |
| call_data_revision/composed_head_ref_value_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): composed head ref value return is item | unchanged | 3 |
| call_data_revision/else_then_bare_return.lmx | accepted (pending) | call/DATA revision (pending): else then bare return | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/empty_parenthesized_trailer.lmx | accepted (pending) | call/DATA revision (pending): empty parenthesized trailer | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/empty_vertical_trailer.lmx | accepted (pending) | call/DATA revision (pending): empty vertical trailer | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/open_structure_then_column0_return.lmx | accepted (pending) | call/DATA revision (pending): open structure then column0 return | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/procedure_closed_by_bare_return.lmx | accepted (pending) | call/DATA revision (pending): procedure closed by bare return | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/procedure_then_value_return.lmx | accepted (pending) | call/DATA revision (pending): procedure then value return | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/raw_receiver_name_is_data.lmx | accepted (pending) | call/DATA revision (pending): raw receiver name is data | unchanged | - |
| call_data_revision/symbolic_head_at_bare_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head at bare return is item | unchanged | 3 |
| call_data_revision/symbolic_head_at_value_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head at value return is item | unchanged | 3 |
| call_data_revision/symbolic_head_empty_group_bare_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head empty group bare return is item | unchanged | 3 |
| call_data_revision/symbolic_head_empty_group_value_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head empty group value return is item | unchanged | 3 |
| call_data_revision/symbolic_head_refarray_value_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head refarray value return is item | unchanged | 3 |
| call_data_revision/symbolic_head_square_bare_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head square bare return is item | unchanged | 3 |
| call_data_revision/symbolic_head_square_value_return_is_item.lmx | accepted (pending) | call/DATA revision (pending): symbolic head square value return is item | unchanged | 3 |
| call_data_revision/t233_b10_in_code_body.lmx | accepted (pending) | call/DATA revision (pending): t233 b10 in code body | unchanged | 3 |
| call_data_revision/t233_c01_group_depth2_value_return.lmx | accepted (pending) | call/DATA revision (pending): t233 c01 group depth2 value return | unchanged | 3 |
| call_data_revision/t233_c02_group_depth2_bare_return.lmx | accepted (pending) | call/DATA revision (pending): t233 c02 group depth2 bare return | decide: pending: bare return inside a group; trailer or item under rule 3 is not fixed | 3 |
| call_data_revision/t233_c03_group_plain_value_return.lmx | accepted (pending) | call/DATA revision (pending): t233 c03 group plain value return | unchanged | 3 |
| call_data_revision/t233_c04_group_plain_bare_return.lmx | accepted (pending) | call/DATA revision (pending): t233 c04 group plain bare return | decide: pending: bare return inside a group; trailer or item under rule 3 is not fixed | 3 |
| call_data_revision/t233_c05_group_two_atoms_value_return.lmx | accepted (pending) | call/DATA revision (pending): t233 c05 group two atoms value return | unchanged | 3 |
| call_data_revision/t233_c06_empty_group_suffix_value_return.lmx | accepted (pending) | call/DATA revision (pending): t233 c06 empty group suffix value return | unchanged | 3 |
| call_data_revision/t236_a09_in_code.lmx | accepted (pending) | call/DATA revision (pending): t236 a09 in code | unchanged | 3 |
| call_data_revision/t236_b01_const_formal.lmx | accepted (pending) | call/DATA revision (pending): t236 b01 const formal | unchanged | 3 |
| call_data_revision/t236_b02_formals.lmx | accepted (pending) | call/DATA revision (pending): t236 b02 formals | unchanged | 3 |
| call_data_revision/t236_b03_result.lmx | accepted (pending) | call/DATA revision (pending): t236 b03 result | unchanged | 3 |
| call_data_revision/t236_b04_result_depth2.lmx | accepted (pending) | call/DATA revision (pending): t236 b04 result depth2 | unchanged | 3 |
| call_data_revision/t236_b05_result_void.lmx | accepted (pending) | call/DATA revision (pending): t236 b05 result void | unchanged | 3 |
| call_data_revision/t236_b06_const_result.lmx | accepted (pending) | call/DATA revision (pending): t236 b06 const result | unchanged | 3 |
| call_data_revision/t236_b07_procedure.lmx | accepted (pending) | call/DATA revision (pending): t236 b07 procedure | unchanged | 3 |
| call_data_revision/t236_b08_result_c_type.lmx | accepted (pending) | call/DATA revision (pending): t236 b08 result c type | unchanged | 3 |
| call_data_revision/t236_b09_two_code_owners.lmx | accepted (pending) | call/DATA revision (pending): t236 b09 two code owners | unchanged | 3 |
| call_data_revision/t236_b10_c_formal_and_result.lmx | accepted (pending) | call/DATA revision (pending): t236 b10 c formal and result | unchanged | 3 |
| call_data_revision/t236_d01_internal_form.lmx | accepted (pending) | call/DATA revision (pending): t236 d01 internal form | unchanged | 3 |
| call_data_revision/t236_e04_array_in_code.lmx | accepted (pending) | call/DATA revision (pending): t236 e04 array in code | unchanged | 3 |
| call_data_revision/t236_g06_path_base_formal.lmx | accepted (pending) | call/DATA revision (pending): t236 g06 path base formal | unchanged | 3 |
| call_data_revision/t236_h02_result_path.lmx | accepted (pending) | call/DATA revision (pending): t236 h02 result path | unchanged | 3 |
| call_data_revision/t236_i01_result_bare.lmx | accepted (pending) | call/DATA revision (pending): t236 i01 result bare | unchanged | 3 |
| call_data_revision/t236_i02_result_bare_depth2.lmx | accepted (pending) | call/DATA revision (pending): t236 i02 result bare depth2 | unchanged | 3 |
| call_data_revision/t236_i05_all_places.lmx | accepted (pending) | call/DATA revision (pending): t236 i05 all places | unchanged | 3 |
| call_data_revision/t236_i06_qualifier_group.lmx | accepted (pending) | call/DATA revision (pending): t236 i06 qualifier group | unchanged | 3 |
| call_data_revision/t236_i08_formals_not_result.lmx | accepted (pending) | call/DATA revision (pending): t236 i08 formals not result | unchanged | 3 |
| call_data_revision/t237_a04_flags_separator_closed.lmx | accepted (pending) | call/DATA revision (pending): t237 a04 flags separator closed | unchanged | 3 |
| call_data_revision/t237_a05_flags_tail_cutter.lmx | accepted (pending) | call/DATA revision (pending): t237 a05 flags tail cutter | changes: pending: end: run and end: Owner are tail cutters; under rule 4 they are ordinary nodes | 4 |
| call_data_revision/t237_a06_nodes_positions_lines.lmx | accepted (pending) | call/DATA revision (pending): t237 a06 nodes positions lines | decide: pending: end words present; rule 4 makes end an ordinary node, expectation to regenerate | 3,4 |
| call_data_revision/t237_a12_flags_lowered_cast_result.lmx | accepted (pending) | call/DATA revision (pending): t237 a12 flags lowered cast result | unchanged | 3 |
| call_data_revision/throws_then_bare_return.lmx | accepted (pending) | call/DATA revision (pending): throws then bare return | changes: pending: a bare or value return trails or closes a structure; rule 3 removes the trailer role | 3 |
| call_data_revision/value_return_l2_record_in_code.lmx | accepted (pending) | call/DATA revision (pending): value return l2 record in code | unchanged | 3 |
| call_line_backquote_with_paren.lmx | accepted | one-line call body: call line backquote with paren | unchanged | - |
| call_line_bracket_in_string.lmx | accepted | one-line call body: call line bracket in string | unchanged | - |
| call_line_bracket_inside_refused.lmx | refused | one-line call body: call line bracket inside refused | unchanged | - |
| call_line_bracket_no_close_refused.lmx | refused | one-line call body: call line bracket no close refused | unchanged | - |
| call_line_bracket_only_refused.lmx | refused | one-line call body: call line bracket only refused | unchanged | - |
| call_line_comment_after_call.lmx | accepted | one-line call body: call line comment after call | unchanged | - |
| call_line_comment_swallows_close_refused.lmx | refused | one-line call body: call line comment swallows close refused | unchanged | - |
| call_line_empty_then_token.lmx | accepted | one-line call body: call line empty then token | unchanged | - |
| call_line_frame_inside.lmx | accepted | one-line call body: call line frame inside | unchanged | - |
| call_line_group_bad_paren_refused.lmx | refused | one-line call body: call line group bad paren refused | unchanged | - |
| call_line_in_group.lmx | accepted | one-line call body: call line in group | unchanged | - |
| call_line_in_index.lmx | accepted | one-line call body: call line in index | unchanged | - |
| call_line_index_inside.lmx | accepted | one-line call body: call line index inside | unchanged | - |
| call_line_inner_bad_bracket_refused.lmx | refused | one-line call body: call line inner bad bracket refused | unchanged | - |
| call_line_inner_unclosed_bracket_refused.lmx | refused | one-line call body: call line inner unclosed bracket refused | unchanged | - |
| call_line_multiline.lmx | accepted | one-line call body: call line multiline | unchanged | - |
| call_line_nested_bracket_refused.lmx | refused | one-line call body: call line nested bracket refused | unchanged | - |
| call_line_nested_call.lmx | accepted | one-line call body: call line nested call | unchanged | - |
| call_line_semicolon_inside.lmx | accepted | one-line call body: call line semicolon inside | unchanged | - |
| call_line_string_with_paren.lmx | accepted | one-line call body: call line string with paren | unchanged | - |
| call_line_then_index.lmx | accepted | one-line call body: call line then index | unchanged | - |
| call_line_token_after.lmx | accepted | one-line call body: call line token after | unchanged | - |
| call_line_trailing_comma.lmx | accepted | one-line call body: call line trailing comma | unchanged | - |
| call_line_two_calls.lmx | accepted | one-line call body: call line two calls | unchanged | - |
| call_line_two_statements.lmx | accepted | one-line call body: call line two statements | unchanged | - |
| call_line_unclosed_refused.lmx | refused | one-line call body: call line unclosed refused | unchanged | - |
| catch_then_bare_return_is_item.lmx | accepted (pending) | catch form: catch then bare return is item | unchanged | 3 |
| compact_no_arguments.lmx | accepted | compact call: compact no arguments | unchanged | - |
| composed_head_array_toplevel_value_return_is_item.lmx | accepted (pending) | composed head: composed head array toplevel value return is item | unchanged | 3 |
| conditional_fields.lmx | accepted | conditional: conditional fields | unchanged | - |
| conditional_missing_colon.lmx | refused | conditional: conditional missing colon | unchanged | 3 |
| conditional_missing_else.lmx | refused | conditional: conditional missing else | unchanged | 3 |
| conditional_missing_then.lmx | refused | conditional: conditional missing then | unchanged | 3 |
| conditional_multiline_group.lmx | accepted | conditional: conditional multiline group | unchanged | 1 |
| data_frames/001_own_and_retained_outer.lmx | accepted (pending) | data-frame example (pending): 001 own and retained outer | decide: canonical data-frame example with end closers; mirror must follow the docs example | 4 |
| data_frames/002_multiple_depths.lmx | accepted (pending) | data-frame example (pending): 002 multiple depths | decide: canonical data-frame example with end closers; mirror must follow the docs example | 4 |
| data_frames/003_sibling_branches.lmx | accepted (pending) | data-frame example (pending): 003 sibling branches | decide: canonical data-frame example with end closers; mirror must follow the docs example | 4 |
| data_frames/004_recursive_own_data.lmx | accepted (pending) | data-frame example (pending): 004 recursive own data | decide: canonical data-frame example with end closers; mirror must follow the docs example | 4 |
| data_frames/005_independent_activations.lmx | accepted (pending) | data-frame example (pending): 005 independent activations | decide: canonical data-frame example with end closers; mirror must follow the docs example | 4 |
| data_frames/006_inactive_intermediate.lmx | accepted (pending) | data-frame example (pending): 006 inactive intermediate | decide: canonical data-frame example with end closers; mirror must follow the docs example | 4 |
| data_frames/007_code_local_isolation.lmx | accepted (pending) | data-frame example (pending): 007 code local isolation | decide: canonical data-frame example with return words; mirror must follow the docs example | 3 |
| data_frames/008_raw_graph_modifiers.lmx | accepted (pending) | data-frame example (pending): 008 raw graph modifiers | decide: canonical data-frame example with return words; mirror must follow the docs example | 3 |
| data_frames/009_primitive_graph_records.lmx | accepted (pending) | data-frame example (pending): 009 primitive graph records | decide: canonical data-frame example with return words; mirror must follow the docs example | 3 |
| data_frames/010_root_without_data.lmx | accepted (pending) | data-frame example (pending): 010 root without data | decide: canonical data-frame example with return words; mirror must follow the docs example | 3 |
| data_frames/011_repeated_argument_binding.lmx | accepted (pending) | data-frame example (pending): 011 repeated argument binding | decide: canonical data-frame example with return words; mirror must follow the docs example | 3 |
| data_frames/012_code_local_and_raw_record.lmx | accepted (pending) | data-frame example (pending): 012 code local and raw record | decide: canonical data-frame example with return words; mirror must follow the docs example | 3 |
| depth_dotted_head_refused.lmx | refused | depth modifier: depth dotted head refused | unchanged | - |
| depth_joined_call_head_refused.lmx | refused | depth modifier: depth joined call head refused | unchanged | - |
| depth_joined_call_refused.lmx | refused | depth modifier: depth joined call refused | unchanged | - |
| depth_joined_double_colon_refused.lmx | refused | depth modifier: depth joined double colon refused | unchanged | - |
| depth_joined_group_refused.lmx | refused | depth modifier: depth joined group refused | unchanged | - |
| depth_joined_hex_tail_refused.lmx | refused | depth modifier: depth joined hex tail refused | unchanged | - |
| depth_joined_index_refused.lmx | refused | depth modifier: depth joined index refused | unchanged | - |
| depth_joined_left_space_refused.lmx | refused | depth modifier: depth joined left space refused | unchanged | - |
| depth_joined_lib_path_refused.lmx | refused | depth modifier: depth joined lib path refused | unchanged | - |
| depth_joined_name_refused.lmx | refused | depth modifier: depth joined name refused | unchanged | - |
| depth_joined_number_tail_refused.lmx | refused | depth modifier: depth joined number tail refused | unchanged | - |
| depth_joined_operator_refused.lmx | refused | depth modifier: depth joined operator refused | unchanged | - |
| depth_joined_path_refused.lmx | refused | depth modifier: depth joined path refused | unchanged | - |
| depth_kept_c_surface_chain.lmx | accepted | depth modifier: depth kept c surface chain | unchanged | - |
| depth_kept_c_surface_head.lmx | accepted | depth modifier: depth kept c surface head | unchanged | - |
| depth_kept_comment_with_dots.lmx | accepted | depth modifier: depth kept comment with dots | unchanged | - |
| depth_kept_dot_colon_glued.lmx | accepted | depth modifier: depth kept dot colon glued | unchanged | - |
| depth_kept_dot_colon_head.lmx | accepted | depth modifier: depth kept dot colon head | unchanged | - |
| depth_kept_dot_in_group.lmx | accepted | depth modifier: depth kept dot in group | unchanged | - |
| depth_kept_dot_layout_after_indent.lmx | accepted | depth modifier: depth kept dot layout after indent | unchanged | - |
| depth_kept_dot_then_digit.lmx | accepted | depth modifier: depth kept dot then digit | unchanged | - |
| depth_kept_dot_then_index.lmx | accepted | depth modifier: depth kept dot then index | unchanged | - |
| depth_kept_dot_then_space.lmx | accepted | depth modifier: depth kept dot then space | unchanged | - |
| depth_kept_dot_with_spaces.lmx | accepted | depth modifier: depth kept dot with spaces | unchanged | - |
| depth_kept_exact_name_with_dots.lmx | accepted | depth modifier: depth kept exact name with dots | unchanged | - |
| depth_kept_exact_operator.lmx | accepted | depth modifier: depth kept exact operator | unchanged | - |
| depth_kept_explicit_after_number.lmx | accepted | depth modifier: depth kept explicit after number | unchanged | - |
| depth_kept_explicit_custom_operand.lmx | accepted | depth modifier: depth kept explicit custom operand | unchanged | - |
| depth_kept_explicit_multiline_group.lmx | accepted | depth modifier: depth kept explicit multiline group | unchanged | - |
| depth_kept_head_c_surface_call.lmx | accepted | depth modifier: depth kept head c surface call | unchanged | - |
| depth_kept_lone_dot_end.lmx | accepted | depth modifier: depth kept lone dot end | unchanged | - |
| depth_kept_mix_in_string.lmx | accepted | depth modifier: depth kept mix in string | unchanged | - |
| depth_kept_mix_plain.lmx | accepted | depth modifier: depth kept mix plain | unchanged | - |
| depth_kept_number_dot_assign.lmx | accepted | depth modifier: depth kept number dot assign | unchanged | - |
| depth_kept_number_dot_digit.lmx | accepted | depth modifier: depth kept number dot digit | unchanged | - |
| depth_kept_number_dot_plus.lmx | accepted | depth modifier: depth kept number dot plus | unchanged | - |
| depth_kept_string_with_dots.lmx | accepted | depth modifier: depth kept string with dots | unchanged | - |
| depth_kept_two_dots.lmx | accepted | depth modifier: depth kept two dots | unchanged | - |
| depth_line_bracket_group_kept.lmx | refused | depth modifier: depth line bracket group kept | unchanged | - |
| depth_line_bracket_then_close_refused.lmx | refused | depth modifier: depth line bracket then close refused | unchanged | - |
| depth_line_bracket_unclosed_refused.lmx | refused | depth modifier: depth line bracket unclosed refused | unchanged | - |
| depth_line_custom_operand_kept.lmx | accepted | depth modifier: depth line custom operand kept | unchanged | - |
| depth_line_exact_with_spaces.lmx | accepted | depth modifier: depth line exact with spaces | unchanged | - |
| depth_line_multiline_kept.lmx | accepted | depth modifier: depth line multiline kept | unchanged | - |
| depth_line_next_line_kept.lmx | accepted | depth modifier: depth line next line kept | unchanged | - |
| depth_line_quiet_call_control.lmx | accepted | depth modifier: depth line quiet call control | unchanged | - |
| depth_line_quiet_depth_mark.lmx | accepted | depth modifier: depth line quiet depth mark | unchanged | - |
| depth_line_unclosed_kept.lmx | refused | depth modifier: depth line unclosed kept | unchanged | - |
| depth_mix_in_string_dotted_kept.lmx | accepted | depth modifier: depth mix in string dotted kept | unchanged | - |
| depth_mix_in_string_neighbors_kept.lmx | accepted | depth modifier: depth mix in string neighbors kept | unchanged | - |
| depth_mix_mark_dotted_refused.lmx | refused | depth modifier: depth mix mark dotted refused | unchanged | - |
| depth_root_joined_refused.lmx | refused | depth modifier: depth root joined refused | unchanged | - |
| depth_short_after_indent_refused.lmx | refused | depth modifier: depth short after indent refused | unchanged | - |
| depth_short_double_colon_refused.lmx | refused | depth modifier: depth short double colon refused | unchanged | - |
| depth_short_equal_glued_refused.lmx | refused | depth modifier: depth short equal glued refused | unchanged | - |
| depth_short_equal_refused.lmx | refused | depth modifier: depth short equal refused | unchanged | - |
| depth_short_field_start_refused.lmx | refused | depth modifier: depth short field start refused | unchanged | - |
| depth_short_path_exact_refused.lmx | refused | depth modifier: depth short path exact refused | unchanged | - |
| depth_short_path_refused.lmx | refused | depth modifier: depth short path refused | unchanged | - |
| depth_short_plus_refused.lmx | refused | depth modifier: depth short plus refused | unchanged | - |
| depth_short_power_assign_refused.lmx | refused | depth modifier: depth short power assign refused | unchanged | - |
| depth_short_power_refused.lmx | refused | depth modifier: depth short power refused | unchanged | - |
| depth_short_square_group_refused.lmx | refused | depth modifier: depth short square group refused | unchanged | - |
| disabled_balanced_forms.lmx | accepted | disabled item: disabled balanced forms | unchanged | - |
| disabled_lost_brace.lmx | refused | disabled item: disabled lost brace | unchanged | - |
| disabled_lost_bracket.lmx | refused | disabled item: disabled lost bracket | unchanged | - |
| disabled_lost_bracket_in_call.lmx | refused | disabled item: disabled lost bracket in call | unchanged | - |
| disabled_lost_paren.lmx | refused | disabled item: disabled lost paren | unchanged | - |
| disabled_lost_paren_in_bracket_form.lmx | refused | disabled item: disabled lost paren in bracket form | unchanged | - |
| disabled_mark_comment.lmx | accepted | disabled item: disabled mark comment | unchanged | - |
| double_colon_assign_kept.lmx | accepted | double colon: double colon assign kept | unchanged | - |
| double_colon_compact.lmx | accepted | double colon: double colon compact | unchanged | - |
| double_colon_data.lmx | accepted | double colon: double colon data | unchanged | 3 |
| double_colon_one_group.lmx | accepted | double colon: double colon one group | unchanged | - |
| double_colon_reference.lmx | accepted | double colon: double colon reference | unchanged | - |
| double_colon_three_refused.lmx | refused | double colon: double colon three refused | unchanged | - |
| double_colon_two_right.lmx | accepted | double colon: double colon two right | unchanged | - |
| dynamic_binding/001_typed_own.lmx | accepted (pending) | dynamic-binding example (pending): 001 typed own | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/002_computed_formal.lmx | accepted (pending) | dynamic-binding example (pending): 002 computed formal | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/003_computed_local.lmx | accepted (pending) | dynamic-binding example (pending): 003 computed local | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/004_external_place.lmx | accepted (pending) | dynamic-binding example (pending): 004 external place | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/005_lexical_and_default.lmx | accepted (pending) | dynamic-binding example (pending): 005 lexical and default | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/006_unmarked_missing.lmx | accepted (pending) | dynamic-binding example (pending): 006 unmarked missing | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/007_source_write_permission.lmx | accepted (pending) | dynamic-binding example (pending): 007 source write permission | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/008_frame_value_binding.lmx | accepted (pending) | dynamic-binding example (pending): 008 frame value binding | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/008_fused_update.lmx | accepted (pending) | dynamic-binding example (pending): 008 fused update | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/009_fused_assignment.lmx | accepted (pending) | dynamic-binding example (pending): 009 fused assignment | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/009_uninit_graph_write_rejected.lmx | accepted (pending) | dynamic-binding example (pending): 009 uninit graph write rejected | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| dynamic_binding/010_matrix_bridge_models.lmx | accepted (pending) | dynamic-binding example (pending): 010 matrix bridge models | decide: canonical dynamic-binding example with return words; mirror must follow the docs example | 3 |
| empty_colon_then_statement_refused.lmx | accepted | empty head/body: empty colon then statement refused | decide: empty head f: followed by g: 1; name says refused, record exit 0 | - |
| empty_compact_f.lmx | accepted | empty head/body: empty compact f | unchanged | - |
| empty_compact_mystruct.lmx | accepted | empty head/body: empty compact mystruct | unchanged | - |
| empty_end_f.lmx | accepted | empty head/body: empty end f | changes: f: closed by end: f (explicitly closed empty body; end consumed without a node today) | 4 |
| empty_end_nested.lmx | accepted | empty head/body: empty end nested | changes: receiver: closed by end: receiver inside outer (end consumed without a node today) | 4 |
| empty_end_other_target_refused.lmx | accepted | empty head/body: empty end other target refused | decide: end: h after f: (other target); name says refused, record exit 0; tail becomes an ordinary node | 4 |
| empty_paren_f.lmx | accepted | empty head/body: empty paren f | unchanged | - |
| empty_paren_mystruct.lmx | accepted | empty head/body: empty paren mystruct | unchanged | - |
| empty_parenthesized_argument.lmx | accepted | empty head/body: empty parenthesized argument | unchanged | - |
| empty_parenthesized_nested.lmx | accepted | empty head/body: empty parenthesized nested | unchanged | 2 |
| empty_vertical_body.lmx | accepted | empty head/body: empty vertical body | unchanged | 2 |
| empty_vertical_comment.lmx | accepted | empty head/body: empty vertical comment | unchanged | - |
| empty_vertical_f.lmx | accepted | empty head/body: empty vertical f | unchanged | 2 |
| empty_vertical_nested.lmx | accepted | empty head/body: empty vertical nested | unchanged | 2 |
| empty_vertical_then_parenthesized.lmx | accepted | empty head/body: empty vertical then parenthesized | unchanged | 2 |
| exact_name_value_return_closes_declaration.lmx | accepted | exact-name declaration: exact name value return closes declaration | changes: value return closes a backquoted-name declaration; becomes an item at its own level | 3 |
| fm_closed_by_bare_return.lmx | accepted | fm block: fm closed by bare return | changes: bare return closes an fm; return becomes an item at its own place | 3 |
| for_then_bare_return_is_item.lmx | accepted | for/then: for then bare return is item | unchanged | 3 |
| foreign_ab.lmx | refused | foreign surface: foreign ab | unchanged | - |
| foreign_alone.lmx | accepted | foreign surface: foreign alone | unchanged | - |
| foreign_c_forms.lmx | accepted (pending) | foreign surface: foreign c forms | unchanged | - |
| foreign_empty_eof_c.lmx | refused | foreign surface: foreign empty eof c | unchanged | - |
| foreign_empty_eof_py.lmx | mixed | foreign surface: foreign empty eof py | unchanged | - |
| foreign_empty_group_c.lmx | refused | foreign surface: foreign empty group c | unchanged | - |
| foreign_empty_group_py.lmx | mixed | foreign surface: foreign empty group py | unchanged | - |
| foreign_empty_head_c.lmx | refused | foreign surface: foreign empty head c | unchanged | - |
| foreign_empty_head_py.lmx | mixed | foreign surface: foreign empty head py | unchanged | - |
| foreign_empty_index_c.lmx | mixed | foreign surface: foreign empty index c | unchanged | - |
| foreign_empty_index_py.lmx | refused | foreign surface: foreign empty index py | unchanged | - |
| foreign_empty_paren_c.lmx | refused | foreign surface: foreign empty paren c | unchanged | - |
| foreign_empty_paren_py.lmx | mixed | foreign surface: foreign empty paren py | unchanged | - |
| foreign_empty_space_c.lmx | refused | foreign surface: foreign empty space c | unchanged | - |
| foreign_empty_space_dot_c.lmx | refused | foreign surface: foreign empty space dot c | unchanged | - |
| foreign_empty_space_dot_py.lmx | mixed | foreign surface: foreign empty space dot py | unchanged | - |
| foreign_empty_space_py.lmx | refused | foreign surface: foreign empty space py | unchanged | - |
| foreign_mixed_c.lmx | accepted | foreign surface: foreign mixed c | unchanged | - |
| foreign_mixed_py.lmx | accepted | foreign surface: foreign mixed py | unchanged | - |
| foreign_not_prefix.lmx | refused | foreign surface: foreign not prefix | unchanged | - |
| foreign_py_forms.lmx | accepted (pending) | foreign surface: foreign py forms | unchanged | - |
| graph_mix_nested.lmx | accepted | graph mode: graph mix nested | unchanged | - |
| graph_nested_l2.lm2 | accepted | graph mode: graph nested l2 | unchanged | 1 |
| graph_nested_square_call.lmx | accepted | graph mode: graph nested square call | unchanged | 1 |
| graph_refused_unclosed.lmx | accepted | graph mode: graph refused unclosed | decide: unclosed call bracket f( at end of text; name says refused, graph records exit 0 | 1 |
| graph_square_lines.lmx | accepted | graph mode: graph square lines | unchanged | 1 |
| group_bracket_end_closes_block.lmx | accepted | group form: group bracket end closes block | changes: end closes a block inside square brackets | 4 |
| group_bracket_two_level_drop_refused.lmx | refused | group form: group bracket two level drop refused | changes: two-level dedent inside square brackets refused today; accepted under rule 1 | 1 |
| group_call_end_closes_block.lmx | accepted | group form: group call end closes block | changes: end closes a block inside a compact call written on several lines | 4 |
| group_closing_on_content_line.lmx | accepted | group form: group closing on content line | unchanged | - |
| group_comment_lines.lmx | accepted | group form: group comment lines | unchanged | 1 |
| group_deeper_line_is_structure.lmx | accepted | group form: group deeper line is structure | unchanged | 1 |
| group_disabled_item.lmx | accepted | group form: group disabled item | unchanged | 1 |
| group_dot_after_indent_is_atom.lmx | accepted | group form: group dot after indent is atom | unchanged | - |
| group_expect_after_closed_frame.lmx | accepted | group form: group expect after closed frame | unchanged | 1 |
| group_in_mark.lmx | accepted | group form: group in mark | changes: end closes a block inside a mark and a group | 4 |
| group_index_end_closes_block.lmx | accepted | group form: group index end closes block | changes: end closes a block inside index brackets | 4 |
| group_inline_body_continuation.lmx | accepted | group form: group inline body continuation | unchanged | 1 |
| group_leading_separator_line.lmx | accepted | group form: group leading separator line | unchanged | 1 |
| group_line_break_in_string.lmx | accepted | group line: group line break in string | unchanged | - |
| group_line_in_index.lmx | accepted | group line: group line in index | unchanged | - |
| group_line_in_index_empty.lmx | accepted | group line: group line in index empty | unchanged | - |
| group_line_in_index_nested.lmx | accepted | group line: group line in index nested | unchanged | - |
| group_line_in_index_slice.lmx | accepted | group line: group line in index slice | unchanged | - |
| group_line_in_index_two.lmx | accepted | group line: group line in index two | unchanged | - |
| group_line_in_index_unclosed_refused.lmx | refused | group line: group line in index unclosed refused | unchanged | - |
| group_line_inside_and_after.lmx | accepted | group line: group line inside and after | unchanged | - |
| group_line_multiline.lmx | accepted | group line: group line multiline | unchanged | - |
| group_line_nested.lmx | accepted | group line: group line nested | unchanged | - |
| group_line_square.lmx | accepted | group line: group line square | unchanged | - |
| group_line_under_question.lmx | accepted | group line: group line under question | unchanged | - |
| group_line_under_question_nested.lmx | accepted | group line: group line under question nested | unchanged | - |
| group_line_under_question_two.lmx | accepted | group line: group line under question two | unchanged | - |
| group_lost_paren_after.lmx | refused | group form: group lost paren after | unchanged | 1 |
| group_nested_groups.lmx | accepted | group form: group nested groups | changes: end closes a block inside nested groups | 4 |
| group_shallow_line_refused.lmx | refused | group form: group shallow line refused | decide: line left of the group's first line refused as outside the form; does a dedent close the group? | 1 |
| group_skipped_position_across_lines.lmx | accepted | group form: group skipped position across lines | unchanged | 1 |
| group_tail_fields_then_lines.lmx | accepted | group form: group tail fields then lines | unchanged | - |
| group_two_level_drop_refused.lmx | refused | group form: group two level drop refused | changes: two-level dedent inside parentheses refused today; accepted when any dedent closes nesting | 1 |
| headless_codex_dotted.lmx | accepted | headless form: headless codex dotted | unchanged | 1,3 |
| headless_codex_fenced.lmx | accepted | headless form: headless codex fenced | unchanged | 2,3 |
| headless_forms.lmx | accepted | headless form: headless forms | unchanged | 3 |
| headless_forms_vertical.lmx | accepted | headless form: headless forms vertical | unchanged | 1,3 |
| if_then_bare_return.lmx | accepted | if/then: if then bare return | unchanged | 3 |
| imported_revision_2026-12-01/src/01-old-worked__tests__repeat_head_groups.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  repeat head groups | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__short_form_body_after_inline_return.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  short form body after inline return | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3 |
| imported_revision_2026-12-01/src/01-old-worked__tests__t1.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  t1 | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__t2.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  t2 | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_anonymous_structure_quoted_names.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans anonymous structure quoted names | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_array_reference_quoted_formal.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans array reference quoted formal | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_c_surface_call_parens.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans c surface call parens | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_c_surface_compact.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans c surface compact | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_c_surface_variable_expr.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans c surface variable expr | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_contextual_literal_none_ok.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans contextual literal none ok | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_getenv_index_probe.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans getenv index probe | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_index_bracket_spaces.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans index bracket spaces | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_index_semantic_nested.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans index semantic nested | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_l2_table_module_c_surface_prefix_collision.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans l2 table module c surface prefix collision | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_l4_generic_table_key.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans l4 generic table key | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_multiline_paren_expr.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans multiline paren expr | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_nested_call_namespace.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans nested call namespace | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_parser_managed_abi.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans parser managed abi | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_parser_thread_registry_isolation.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans parser thread registry isolation | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_registry_default_lookup.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans registry default lookup | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_registry_empty_join.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans registry empty join | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_registry_multicolumn.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans registry multicolumn | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_registry_none_cell.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans registry none cell | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_registry_view_parity.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans registry view parity | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/01-old-worked__tests__trans_value_field_dot.lmx | accepted (pending) | imported L1 source (pending): 01-old-worked  tests  trans value field dot | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__l1src__make.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  l1src  make | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_arg_segments.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr arg segments | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_binop_unary_arg.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr binop unary arg | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_c_surface_reference.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr c surface reference | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_cast.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr cast | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_cast_bound.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr cast bound | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_deref_arg.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr deref arg | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_deref_assign.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr deref assign | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_deref_call.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr deref call | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_deref_mix.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr deref mix | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_deref_read.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr deref read | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_field_arg.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr field arg | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_inc_arg.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr inc arg | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_index_arg.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr index arg | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_index_call.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr index call | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_index_deref.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr index deref | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_index_inc.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr index inc | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_mix_anchor.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr mix anchor | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_nested_call.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr nested call | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_parens.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr parens | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_fence.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr str fence | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_quoted.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr str quoted | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_triple_args.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr str triple args | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 1,2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_triple_double.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr str triple double | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_triple_single.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr str triple single | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_strict_slash.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  expr strict slash | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 2,3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__integer_add.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  integer add | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__invalid_deref_target.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  invalid deref target | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__quote_run.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  quote run | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__shift_ops.lmx | accepted (pending) | imported L1 source (pending): 02-lingvamyxa  tests  l1  shift ops | decide: pending imported L1 source with gate dependencies; keep as P0 input or retire | 3,4 |
| iterate_inline_bare_return_is_item.lmx | accepted | iterate form: iterate inline bare return is item | unchanged | 3 |
| iterate_inline_value_return_is_item.lmx | accepted | iterate form: iterate inline value return is item | unchanged | 3 |
| lost_brace_after_mark.lmx | refused | lost brace: lost brace after mark | unchanged | - |
| lost_brace_alone.lmx | refused | lost brace: lost brace alone | unchanged | 1 |
| lost_brace_in_c_surface.lmx | refused | lost brace: lost brace in c surface | unchanged | - |
| lost_brace_in_call.lmx | refused | lost brace: lost brace in call | unchanged | - |
| lost_brace_in_group.lmx | refused | lost brace: lost brace in group | unchanged | 1 |
| lost_brace_in_index.lmx | refused | lost brace: lost brace in index | unchanged | - |
| lost_brace_in_item.lmx | refused | lost brace: lost brace in item | unchanged | - |
| lost_brace_in_word.lmx | refused | lost brace: lost brace in word | unchanged | - |
| lost_bracket_in_call.lmx | refused | lost bracket: lost bracket in call | unchanged | - |
| lost_bracket_in_item.lmx | refused | lost bracket: lost bracket in item | unchanged | - |
| lost_bracket_in_mark.lmx | refused | lost bracket: lost bracket in mark | unchanged | - |
| lost_paren_after_group.lmx | refused | lost parenthesis: lost paren after group | unchanged | - |
| lost_paren_alone.lmx | refused | lost parenthesis: lost paren alone | unchanged | 1 |
| lost_paren_in_bracket_form.lmx | refused | lost parenthesis: lost paren in bracket form | unchanged | - |
| lost_paren_in_index.lmx | refused | lost parenthesis: lost paren in index | unchanged | - |
| lost_paren_in_item.lmx | refused | lost parenthesis: lost paren in item | unchanged | - |
| lost_paren_in_mark.lmx | refused | lost parenthesis: lost paren in mark | unchanged | - |
| lost_paren_in_mark_in_call.lmx | refused | lost parenthesis: lost paren in mark in call | unchanged | - |
| lost_paren_in_plain_end.lmx | refused | lost parenthesis: lost paren in plain end | unchanged | 4 |
| mark_comment_ends_at_brace.lmx | accepted | mark comment: mark comment ends at brace | unchanged | - |
| mark_comment_in_call.lmx | accepted | mark comment: mark comment in call | unchanged | - |
| mark_comment_multiline.lmx | accepted | mark comment: mark comment multiline | unchanged | - |
| mark_comment_nested.lmx | accepted | mark comment: mark comment nested | unchanged | - |
| mark_inline_body_wrapped_once.lmx | accepted | mark: mark inline body wrapped once | unchanged | 1 |
| mark_sole_structure_read_once.lmx | accepted | mark: mark sole structure read once | unchanged | - |
| missing_colon_argument.lmx | accepted | missing colon: missing colon argument | unchanged | - |
| missing_colon_argument_bounded.lmx | accepted | missing colon: missing colon argument bounded | unchanged | - |
| missing_colon_argument_semicolon.lmx | accepted | missing colon: missing colon argument semicolon | unchanged | - |
| missing_colon_f.lmx | accepted | missing colon: missing colon f | unchanged | - |
| mix_brace_keeps_structure.lmx | accepted | MIX brace: mix brace keeps structure | unchanged | - |
| mix_mark_plain.lmx | accepted | MIX read: mix mark plain | unchanged | - |
| mix_marks_chars.lmx | accepted | MIX read: mix marks chars | unchanged | - |
| named_structure_closed_by_bare_return.lmx | accepted | named Structure: named structure closed by bare return | changes: bare return closes named Structure S; the following column-0 return is an item | 3 |
| named_structure_then_value_return.lmx | accepted | named Structure: named structure then value return | changes: value return closes named Structure S (terminal return after a declaration) | 3 |
| nested_record_beside_body.lmx | accepted | nested record: nested record beside body | unchanged | 2 |
| nested_record_beside_oneline.lmx | accepted | nested record: nested record beside oneline | unchanged | 2 |
| nested_record_empty_ping_refused.lmx | accepted | nested record: nested record empty ping refused | decide: empty ping: followed by a fence; name says refused, record exit 0 | 2 |
| nested_record_in_body.lmx | accepted | nested record: nested record in body | unchanged | 2 |
| nonempty_colon_paren_f.lmx | accepted | nonempty colon paren f | unchanged | - |
| nonempty_paren_f.lmx | accepted | nonempty paren f | unchanged | - |
| nonempty_vertical_f.lmx | accepted | nonempty vertical f | unchanged | 2 |
| operand_depth_designators.lmx | accepted | operand depth designators | unchanged | - |
| operand_depth_missing_designator.lmx | refused | operand depth missing designator | unchanged | - |
| operand_depth_one_tokens.lmx | accepted | operand depth one tokens | unchanged | - |
| paren_sole_unwraps.lmx | accepted | parenthesis: paren sole unwraps | unchanged | - |
| parenthesis_bare_return_closes_block.lmx | accepted | parenthesis block: parenthesis bare return closes block | changes: bare return closes a block inside parentheses | 3 |
| parenthesis_end_after_semicolon_is_field.lmx | accepted | parenthesis block: parenthesis end after semicolon is field | unchanged | 4 |
| parenthesis_end_closes_block.lmx | accepted | parenthesis block: parenthesis end closes block | changes: end closes a block inside parentheses | 4 |
| parenthesis_end_closes_empty_block.lmx | accepted | parenthesis block: parenthesis end closes empty block | changes: end closes an empty block inside parentheses (end consumed without a node today) | 4 |
| parenthesis_end_closes_nested_block.lmx | accepted | parenthesis block: parenthesis end closes nested block | changes: end closes the inner of two nested blocks | 4 |
| parenthesis_end_closes_two_blocks.lmx | accepted | parenthesis block: parenthesis end closes two blocks | changes: end closes two sequential blocks inside parentheses | 4 |
| parenthesis_end_without_block_is_field.lmx | accepted | parenthesis block: parenthesis end without block is field | unchanged | 1,4 |
| parenthesis_fence_closes_block.lmx | accepted | parenthesis block: parenthesis fence closes block | unchanged | 1,2 |
| parenthesis_fence_closes_empty_block.lmx | accepted | parenthesis block: parenthesis fence closes empty block | unchanged | 1,2 |
| parenthesis_fence_opens_structure.lmx | accepted | parenthesis block: parenthesis fence opens structure | unchanged | 1,2 |
| parenthesis_fence_trailing_text_refused.lmx | refused | parenthesis block: parenthesis fence trailing text refused | unchanged | 1 |
| parenthesis_until_closes_loop.lmx | accepted | parenthesis block: parenthesis until closes loop | unchanged | 1 |
| parts_constructs.lmx | accepted | parts read: parts constructs | changes: parts-mode construct read; the goldens hold six end tails | 4 |
| parts_crlf.lmx | accepted | parts read: parts crlf | unchanged | - |
| parts_disabled_long.lmx | accepted | parts read: parts disabled long | unchanged | - |
| parts_dotted_prefix.lmx | accepted | parts read: parts dotted prefix | unchanged | 1,3 |
| parts_empty.lmx | accepted | parts read: parts empty | unchanged | - |
| parts_marks_multiline.lmx | accepted | parts read: parts marks multiline | unchanged | - |
| parts_mix_pending.lmx | accepted | parts read: parts mix pending | unchanged | - |
| parts_newline_in_string.lmx | accepted | parts read: parts newline in string | unchanged | - |
| parts_split_dotted_prefix.lmx | accepted | parts read: parts split dotted prefix | unchanged | 1,3 |
| parts_tokens.lmx | accepted | parts read: parts tokens | unchanged | - |
| parts_unclosed_paren.lmx | accepted | parts read: parts unclosed paren | unchanged | - |
| parts_unterminated_disabled.lmx | accepted | parts read: parts unterminated disabled | unchanged | - |
| parts_unterminated_fence.lmx | accepted | parts read: parts unterminated fence | unchanged | - |
| path_head_bare_return_is_item.lmx | accepted | path head: path head bare return is item | unchanged | 3 |
| path_head_value_return_is_item.lmx | accepted | path head: path head value return is item | unchanged | 3 |
| prefix_revision_2026-12-01/named_signature_reference.lmx | accepted (pending) | named signature reference | decide: signature-typed reference with named actuals; return lines in the signature example | 3 |
| prefix_type_and_index_roles.lmx | accepted | prefix type: prefix type and index roles | unchanged | - |
| prefix_type_array_axes.lmx | accepted | prefix type: prefix type array axes | unchanged | - |
| prefix_type_count_operand_scope.lmx | accepted | prefix type: prefix type count operand scope | unchanged | 3 |
| prefix_type_counted_group_base.lmx | accepted | prefix type: prefix type counted group base | unchanged | - |
| prefix_type_counter_heads.lmx | accepted (pending) | prefix type: prefix type counter heads | unchanged | - |
| prefix_type_counter_value_boundary.lmx | accepted (pending) | prefix type: prefix type counter value boundary | unchanged | - |
| prefix_type_exact_heads.lmx | accepted | prefix type: prefix type exact heads | unchanged | 3 |
| prefix_type_grouped_heads.lmx | accepted | prefix type: prefix type grouped heads | unchanged | - |
| prefix_type_literal_count_heads.lmx | accepted | prefix type: prefix type literal count heads | unchanged | - |
| prefix_type_literal_count_lowering.lmx | accepted | prefix type: prefix type literal count lowering | unchanged | - |
| prefix_type_literal_count_named.lmx | accepted | prefix type: prefix type literal count named | unchanged | - |
| prefix_type_literal_count_operands.lmx | accepted | prefix type: prefix type literal count operands | unchanged | 3 |
| prefix_type_mixed_counts.lmx | accepted (pending) | prefix type: prefix type mixed counts | unchanged | 3 |
| prefix_type_pointer_cast.lmx | accepted | prefix type: prefix type pointer cast | unchanged | 3 |
| prefix_type_pointer_lowering.lmx | accepted | prefix type: prefix type pointer lowering | unchanged | 3 |
| prefix_type_reference_arrays.lmx | accepted | prefix type: prefix type reference arrays | unchanged | - |
| preserved_groups.lmx | accepted | preserved groups | unchanged | - |
| primitive_head_bare_return_is_item.lmx | accepted | primitive head: primitive head bare return is item | unchanged | 3 |
| primitive_head_value_return_is_item.lmx | accepted | primitive head: primitive head value return is item | unchanged | 3 |
| primitive_name_without_cell_bare_return_closes.lmx | accepted | primitive head: primitive name without cell bare return closes | changes: bare return closes a void: declaration; second return is an item | 3 |
| quotes_81_double_refused.lmx | refused | quoted block: quotes 81 double refused | unchanged | - |
| quotes_81_single_refused.lmx | refused | quoted block: quotes 81 single refused | unchanged | - |
| quotes_adjacent_separate.lmx | accepted | quoted block: quotes adjacent separate | unchanged | - |
| quotes_backslash.lmx | accepted | quoted block: quotes backslash | unchanged | - |
| quotes_block_n3.lmx | accepted | quoted block: quotes block n3 | changes: end: doc after a quoted block (N-quote fence) closes it | 4 |
| quotes_block_n4.lmx | accepted | quoted block: quotes block n4 | changes: end: doc after a quoted block (N-quote fence) closes it | 4 |
| quotes_block_n80.lmx | accepted | quoted block: quotes block n80 | changes: end: doc after a quoted block (N-quote fence) closes it | 4 |
| quotes_dash_81_refused.lmx | refused | quoted block: quotes dash 81 refused | unchanged | - |
| quotes_dash_lengths.lmx | accepted | quoted block: quotes dash lengths | unchanged | 1,2 |
| quotes_field_and_nested.lmx | accepted | quoted block: quotes field and nested | unchanged | 1 |
| quotes_inner_n3.lmx | accepted | quoted block: quotes inner n3 | unchanged | - |
| quotes_inner_n4.lmx | accepted | quoted block: quotes inner n4 | unchanged | - |
| quotes_inner_n80.lmx | accepted | quoted block: quotes inner n80 | unchanged | - |
| quotes_n3.lmx | accepted | quoted block: quotes n3 | unchanged | - |
| quotes_n4.lmx | accepted | quoted block: quotes n4 | unchanged | - |
| quotes_n80.lmx | accepted | quoted block: quotes n80 | unchanged | - |
| quotes_nul.lmx | accepted | quoted block: quotes nul | unchanged | - |
| quotes_raw_n3.lmx | accepted | quoted block: quotes raw n3 | unchanged | - |
| quotes_raw_n4.lmx | accepted | quoted block: quotes raw n4 | unchanged | - |
| quotes_raw_n80.lmx | accepted | quoted block: quotes raw n80 | unchanged | - |
| quotes_table_examples.lmx | accepted | quoted block: quotes table examples | unchanged | - |
| quotes_unclosed_double_refused.lmx | refused | quoted block: quotes unclosed double refused | decide: unclosed quoted block at end of text; does an optional explicit close extend to quoted blocks? | 1 |
| quotes_unclosed_n80_refused.lmx | refused | quoted block: quotes unclosed n80 refused | decide: unclosed quoted block at end of text; does an optional explicit close extend to quoted blocks? | 1 |
| quotes_unclosed_single_refused.lmx | refused | quoted block: quotes unclosed single refused | decide: unclosed quoted block at end of text; does an optional explicit close extend to quoted blocks? | 1 |
| receiveMessage_colon_paren.lmx | accepted | receiveMessage form: receiveMessage colon paren | unchanged | - |
| receiveMessage_paren.lmx | accepted | receiveMessage form: receiveMessage paren | unchanged | - |
| receiveMessage_vertical.lmx | accepted | receiveMessage form: receiveMessage vertical | unchanged | 2 |
| receiver_head_bare_return_is_item.lmx | accepted | receiver head bare return is item | unchanged | 3 |
| receiver_head_merge_bare_return_is_item.lmx | accepted | receiver head merge bare return is item | unchanged | 3 |
| resume_chunk_cr.lmx | accepted | resumable parts: resume chunk cr | unchanged | - |
| resume_chunk_crlf.lmx | accepted | resumable parts: resume chunk crlf | unchanged | - |
| resume_empty_line.lmx | accepted | resumable parts: resume empty line | unchanged | - |
| resume_empty_line_crlf.lmx | accepted | resumable parts: resume empty line crlf | unchanged | - |
| resume_escaped_crlf.lmx | accepted | resumable parts: resume escaped crlf | unchanged | - |
| resume_fence_crlf.lmx | accepted | resumable parts: resume fence crlf | unchanged | - |
| resume_long_depth.lmx | accepted | resumable parts: resume long depth | unchanged | 1,3 |
| resume_long_prefix.lmx | accepted | resumable parts: resume long prefix | unchanged | 1,3 |
| resume_nested.lmx | accepted | resumable parts: resume nested | unchanged | 1 |
| resume_split_depth.lmx | accepted | resumable parts: resume split depth | unchanged | 1,3 |
| semicolon_anonymous_segments.lmx | accepted | semicolon segments: semicolon anonymous segments | unchanged | - |
| semicolon_call_groups.lmx | accepted | semicolon segments: semicolon call groups | unchanged | - |
| semicolon_nested_segments.lmx | accepted | semicolon segments: semicolon nested segments | unchanged | 1 |
| semicolon_short_tail.lmx | accepted | semicolon segments: semicolon short tail | unchanged | - |
| semicolon_vertical_tail.lmx | accepted | semicolon segments: semicolon vertical tail | unchanged | - |
| slice_cannot_close_inner_conditional.lmx | refused | slice/conditional: slice cannot close inner conditional | unchanged | - |
| slice_cannot_close_outer_conditional.lmx | refused | slice/conditional: slice cannot close outer conditional | unchanged | - |
| slice_cannot_supply_conditional_else.lmx | refused | slice/conditional: slice cannot supply conditional else | unchanged | - |
| slice_dotted_document.lmx | accepted | slice/conditional: slice dotted document | changes: end: Point closes a block inside an index with dotted structure | 4 |
| slice_double_separator_cannot_close_conditional.lmx | refused | slice/conditional: slice double separator cannot close conditional | unchanged | - |
| slice_fields.lmx | accepted | slice/conditional: slice fields | unchanged | - |
| slice_multiline.lmx | accepted | slice/conditional: slice multiline | unchanged | 1 |
| slice_omissions_spans.lmx | accepted | slice/conditional: slice omissions spans | unchanged | - |
| slice_too_many_separators.lmx | refused | slice/conditional: slice too many separators | unchanged | - |
| standalone_fence.lmx | accepted | fence: standalone fence | unchanged | 2 |
| string_mark_backslash_brace.lmx | accepted | string mark: string mark backslash brace | unchanged | - |
| string_mark_block.lmx | accepted | string mark: string mark block | changes: end: doc after a string block with marks closes it | 4 |
| string_mark_c_prefix.lmx | accepted | string mark: string mark c prefix | unchanged | - |
| string_mark_character_number.lmx | accepted | string mark: string mark character number | unchanged | - |
| string_mark_comment.lmx | accepted | string mark: string mark comment | unchanged | - |
| string_mark_disabled_item.lmx | accepted | string mark: string mark disabled item | unchanged | - |
| string_mark_empty.lmx | accepted | string mark: string mark empty | unchanged | - |
| string_mark_error_passed_whole.lmx | accepted | string mark: string mark error passed whole | unchanged | - |
| string_mark_in_group.lmx | accepted | string mark: string mark in group | unchanged | 1 |
| string_mark_in_mark.lmx | accepted | string mark: string mark in mark | unchanged | - |
| string_mark_nested.lmx | accepted | string mark: string mark nested | unchanged | - |
| string_mark_non_bmp_character.lmx | accepted | string mark: string mark non bmp character | unchanged | - |
| string_mark_not_in_char_or_exact.lmx | accepted | string mark: string mark not in char or exact | unchanged | - |
| string_mark_not_in_head.lmx | accepted | string mark: string mark not in head | unchanged | - |
| string_mark_quote_inside.lmx | accepted | string mark: string mark quote inside | unchanged | - |
| string_mark_tree.lmx | accepted | string mark: string mark tree | unchanged | - |
| string_mark_triple.lmx | accepted | string mark: string mark triple | unchanged | - |
| string_mark_triple_multiline.lmx | accepted | string mark: string mark triple multiline | unchanged | 1 |
| string_mark_two.lmx | accepted | string mark: string mark two | unchanged | - |
| string_mark_unclosed_then_closed.lmx | accepted | string mark: string mark unclosed then closed | unchanged | - |
| t233_a01_array_init.lmx | accepted (pending) | t233 structural: t233 a01 array init | unchanged | - |
| t233_a02_array_empty_init.lmx | accepted (pending) | t233 structural: t233 a02 array empty init | unchanged | - |
| t233_a03_array_uninit.lmx | accepted (pending) | t233 structural: t233 a03 array uninit | unchanged | - |
| t233_a04_array_anonymous.lmx | accepted (pending) | t233 structural: t233 a04 array anonymous | unchanged | - |
| t233_a05_generic_anonymous.lmx | accepted | t233 structural: t233 a05 generic anonymous | unchanged | - |
| t233_a06_ref_typed_value.lmx | accepted (pending) | t233 structural: t233 a06 ref typed value | unchanged | - |
| t233_a07_ref_typed_null.lmx | accepted (pending) | t233 structural: t233 a07 ref typed null | unchanged | - |
| t233_a08_ref_typed_uninit.lmx | accepted (pending) | t233 structural: t233 a08 ref typed uninit | unchanged | - |
| t233_a09_refarray.lmx | accepted | t233 structural: t233 a09 refarray | unchanged | - |
| t233_a10_generic_uninit.lmx | accepted | t233 structural: t233 a10 generic uninit | unchanged | - |
| t233_a11_any_ref.lmx | accepted | t233 structural: t233 a11 any ref | unchanged | - |
| t233_a12_any_any.lmx | accepted | t233 structural: t233 a12 any any | unchanged | - |
| t233_a13_depth3.lmx | accepted (pending) | t233 structural: t233 a13 depth3 | unchanged | - |
| t233_a14_ptr_array.lmx | accepted (pending) | t233 structural: t233 a14 ptr array | unchanged | - |
| t233_a15_array_ptr.lmx | accepted (pending) | t233 structural: t233 a15 array ptr | unchanged | - |
| t233_a16_array_array.lmx | accepted (pending) | t233 structural: t233 a16 array array | unchanged | - |
| t233_a17_universal_ref.lmx | accepted | t233 structural: t233 a17 universal ref | unchanged | - |
| t233_a18_universal_depth2.lmx | accepted | t233 structural: t233 a18 universal depth2 | unchanged | - |
| t233_a19_array_destination.lmx | accepted (pending) | t233 structural: t233 a19 array destination | unchanged | - |
| t233_a20_lmx_ptr.lmx | accepted (pending) | t233 structural: t233 a20 lmx ptr | unchanged | - |
| t233_a21_char_array.lmx | accepted (pending) | t233 structural: t233 a21 char array | unchanged | - |
| t233_a22_empty_suffix_space.lmx | accepted (pending) | t233 structural: t233 a22 empty suffix space | unchanged | - |
| t233_a23_empty_suffix_comment.lmx | accepted (pending) | t233 structural: t233 a23 empty suffix comment | unchanged | 1 |
| t233_a24_exact_name_suffix.lmx | accepted (pending) | t233 structural: t233 a24 exact name suffix | unchanged | - |
| t233_a25_path_suffix.lmx | accepted (pending) | t233 structural: t233 a25 path suffix | unchanged | - |
| t233_a26_compact_ref.lmx | accepted | t233 structural: t233 a26 compact ref | unchanged | - |
| t233_a27_compact_array.lmx | accepted | t233 structural: t233 a27 compact array | unchanged | - |
| t233_a28_compact_ref2.lmx | accepted | t233 structural: t233 a28 compact ref2 | unchanged | - |
| t233_a29_square_base_ref.lmx | accepted | t233 structural: t233 a29 square base ref | unchanged | - |
| t233_a30_square_base_plain.lmx | accepted | t233 structural: t233 a30 square base plain | unchanged | - |
| t233_a31_char_ptr_ptr.lmx | accepted (pending) | t233 structural: t233 a31 char ptr ptr | unchanged | - |
| t233_a32_size_array_init.lmx | accepted (pending) | t233 structural: t233 a32 size array init | unchanged | - |
| t233_b01_group_depth2.lmx | accepted (pending) | t233 structural: t233 b01 group depth2 | unchanged | - |
| t233_b02_group_array.lmx | accepted (pending) | t233 structural: t233 b02 group array | unchanged | - |
| t233_b03_group_ref_value.lmx | accepted (pending) | t233 structural: t233 b03 group ref value | unchanged | - |
| t233_b04_group_ref_uninit.lmx | accepted (pending) | t233 structural: t233 b04 group ref uninit | unchanged | - |
| t233_b05_group_array_ref.lmx | accepted (pending) | t233 structural: t233 b05 group array ref | unchanged | - |
| t233_b07_group_path.lmx | accepted (pending) | t233 structural: t233 b07 group path | unchanged | - |
| t233_b11_vertical_body.lmx | accepted (pending) | t233 structural: t233 b11 vertical body | unchanged | - |
| t233_b12_value_position_depth2.lmx | accepted (pending) | t233 structural: t233 b12 value position depth2 | unchanged | - |
| t233_b13_value_position_array.lmx | accepted (pending) | t233 structural: t233 b13 value position array | unchanged | - |
| t233_b14_space_before_colon.lmx | accepted (pending) | t233 structural: t233 b14 space before colon | unchanged | - |
| t233_b15_group_no_suffix.lmx | accepted | t233 structural: t233 b15 group no suffix | unchanged | - |
| t233_b16_group_two_atoms_plain.lmx | accepted | t233 structural: t233 b16 group two atoms plain | unchanged | - |
| t233_b17_group_multiline_base.lmx | accepted (pending) | t233 structural: t233 b17 group multiline base | unchanged | - |
| t233_b18_empty_group_head.lmx | accepted | t233 structural: t233 b18 empty group head | unchanged | - |
| t233_b19_multiline_head_body_error_inline.lmx | accepted (pending) | t233 structural: t233 b19 multiline head body error inline | unchanged | - |
| t233_b20_multiline_head_body_error_vertical.lmx | accepted (pending) | t233 structural: t233 b20 multiline head body error vertical | unchanged | - |
| t233_d01_standalone.lmx | accepted | t233 structural: t233 d01 standalone | unchanged | - |
| t233_d02_standalone_empty.lmx | accepted | t233 structural: t233 d02 standalone empty | unchanged | - |
| t233_d03_value.lmx | accepted | t233 structural: t233 d03 value | unchanged | - |
| t233_d04_nested_square.lmx | accepted | t233 structural: t233 d04 nested square | unchanged | - |
| t233_d05_square_of_round.lmx | accepted | t233 structural: t233 d05 square of round | unchanged | - |
| t233_d06_round_of_square.lmx | accepted | t233 structural: t233 d06 round of square | unchanged | - |
| t233_d07_argument.lmx | accepted | t233 structural: t233 d07 argument | unchanged | - |
| t233_d08_argument_empty.lmx | accepted | t233 structural: t233 d08 argument empty | unchanged | - |
| t233_d09_multiline.lmx | accepted | t233 structural: t233 d09 multiline | unchanged | 1 |
| t233_d10_after_name_and_before_item.lmx | accepted (pending) | t233 structural: t233 d10 after name and before item | unchanged | - |
| t233_d11_round_control.lmx | accepted | t233 structural: t233 d11 round control | unchanged | - |
| t233_d12_index_control.lmx | accepted | t233 structural: t233 d12 index control | unchanged | - |
| t233_d13_two_groups.lmx | accepted | t233 structural: t233 d13 two groups | unchanged | - |
| t233_d14_group_with_mix.lmx | accepted | t233 structural: t233 d14 group with mix | unchanged | - |
| t233_d15_group_with_comment.lmx | accepted | t233 structural: t233 d15 group with comment | unchanged | - |
| t233_d17_empty_square_space.lmx | accepted | t233 structural: t233 d17 empty square space | unchanged | - |
| t233_e01_suffix_empty.lmx | accepted (pending) | t233 structural: t233 e01 suffix empty | unchanged | - |
| t233_e02_index_empty_group.lmx | accepted | t233 structural: t233 e02 index empty group | unchanged | - |
| t233_e03_suffix_space.lmx | accepted (pending) | t233 structural: t233 e03 suffix space | unchanged | - |
| t233_e04_suffix_comment.lmx | accepted (pending) | t233 structural: t233 e04 suffix comment | unchanged | 1 |
| t233_e05_index_copy.lmx | accepted | t233 structural: t233 e05 index copy | unchanged | - |
| t233_e06_index_name.lmx | accepted | t233 structural: t233 e06 index name | unchanged | - |
| t233_e07_ptr_array_value.lmx | accepted (pending) | t233 structural: t233 e07 ptr array value | unchanged | - |
| t233_e08_array_array_value.lmx | accepted (pending) | t233 structural: t233 e08 array array value | unchanged | - |
| t233_e09_separate_arrays_path.lmx | accepted | t233 structural: t233 e09 separate arrays path | unchanged | - |
| t233_e10_variable_suffix.lmx | accepted (pending) | t233 structural: t233 e10 variable suffix | unchanged | - |
| t233_e11_two_indexes.lmx | accepted | t233 structural: t233 e11 two indexes | unchanged | - |
| t233_e12_index_two_fields.lmx | accepted | t233 structural: t233 e12 index two fields | unchanged | - |
| t233_f03_prefix_name.lmx | accepted | t233 structural: t233 f03 prefix name | unchanged | - |
| t233_f04_two_actuals_semicolon.lmx | accepted (pending) | t233 structural: t233 f04 two actuals semicolon | unchanged | - |
| t233_f06_prefix_space_before.lmx | accepted | t233 structural: t233 f06 prefix space before | unchanged | - |
| t233_f09_prefix_series.lmx | accepted | t233 structural: t233 f09 prefix series | unchanged | - |
| t233_f10_typed_head_with_address.lmx | accepted (pending) | t233 structural: t233 f10 typed head with address | unchanged | - |
| t233_f11_after_group.lmx | accepted (pending) | t233 structural: t233 f11 after group | unchanged | - |
| t233_f13_after_index.lmx | accepted | t233 structural: t233 f13 after index | unchanged | - |
| t233_f14_spaced_both_sides.lmx | accepted | t233 structural: t233 f14 spaced both sides | unchanged | - |
| t233_f15_after_number.lmx | accepted | t233 structural: t233 f15 after number | unchanged | - |
| t233_f16_after_operator.lmx | accepted | t233 structural: t233 f16 after operator | unchanged | - |
| t233_g01_old_three_argument.lmx | accepted (pending) | t233 structural: t233 g01 old three argument | unchanged | - |
| t233_g02_address_group.lmx | accepted | t233 structural: t233 g02 address group | unchanged | - |
| t233_g03_address_path.lmx | accepted | t233 structural: t233 g03 address path | unchanged | - |
| t233_g04_address_compact.lmx | accepted | t233 structural: t233 g04 address compact | unchanged | - |
| t233_g05_empty_group_assign.lmx | accepted | t233 structural: t233 g05 empty group assign | unchanged | - |
| t236_a01_place_plain.lmx | accepted (pending) | t236 structural: t236 a01 place plain | unchanged | - |
| t236_a02_place_value.lmx | accepted (pending) | t236 structural: t236 a02 place value | unchanged | - |
| t236_a03_depth2.lmx | accepted (pending) | t236 structural: t236 a03 depth2 | unchanged | - |
| t236_a04_depth3.lmx | accepted (pending) | t236 structural: t236 a04 depth3 | unchanged | - |
| t236_a05_c_type.lmx | accepted (pending) | t236 structural: t236 a05 c type | unchanged | - |
| t236_a06_named_type.lmx | accepted (pending) | t236 structural: t236 a06 named type | unchanged | - |
| t236_a08_call_value.lmx | accepted (pending) | t236 structural: t236 a08 call value | unchanged | - |
| t236_a10_const_group.lmx | accepted (pending) | t236 structural: t236 a10 const group | unchanged | - |
| t236_a11_in_blocks.lmx | accepted (pending) | t236 structural: t236 a11 in blocks | unchanged | - |
| t236_a12_two_in_a_row.lmx | accepted (pending) | t236 structural: t236 a12 two in a row | unchanged | - |
| t236_a13_semicolons.lmx | accepted (pending) | t236 structural: t236 a13 semicolons | unchanged | - |
| t236_c01_cast.lmx | accepted (pending) | t236 structural: t236 c01 cast | unchanged | - |
| t236_c02_cast_depth2.lmx | accepted (pending) | t236 structural: t236 c02 cast depth2 | unchanged | - |
| t236_c03_cast_const.lmx | accepted (pending) | t236 structural: t236 c03 cast const | unchanged | - |
| t236_c04_cast_bare.lmx | accepted | t236 structural: t236 c04 cast bare | unchanged | - |
| t236_c05_sizeof.lmx | accepted (pending) | t236 structural: t236 c05 sizeof | unchanged | - |
| t236_c06_sizeof_depth2.lmx | accepted (pending) | t236 structural: t236 c06 sizeof depth2 | unchanged | - |
| t236_c07_cast_in_cast.lmx | accepted (pending) | t236 structural: t236 c07 cast in cast | unchanged | - |
| t236_c08_cast_of_call.lmx | accepted (pending) | t236 structural: t236 c08 cast of call | unchanged | - |
| t236_c09_cast_c_type.lmx | accepted (pending) | t236 structural: t236 c09 cast c type | unchanged | - |
| t236_c10_sizeof_c_type.lmx | accepted (pending) | t236 structural: t236 c10 sizeof c type | unchanged | - |
| t236_c11_cast_const_c_type.lmx | accepted (pending) | t236 structural: t236 c11 cast const c type | unchanged | - |
| t236_d02_mixed.lmx | accepted (pending) | t236 structural: t236 d02 mixed | unchanged | - |
| t236_d03_empty_base.lmx | accepted (pending) | t236 structural: t236 d03 empty base | unchanged | - |
| t236_d04_primitive_head.lmx | accepted | t236 structural: t236 d04 primitive head | unchanged | - |
| t236_d05_address_prefix.lmx | accepted | t236 structural: t236 d05 address prefix | unchanged | - |
| t236_d06_inactive_array.lmx | accepted (pending) | t236 structural: t236 d06 inactive array | unchanged | - |
| t236_d07_mix_mark.lmx | accepted (pending) | t236 structural: t236 d07 mix mark | unchanged | - |
| t236_d08_assign_head.lmx | accepted (pending) | t236 structural: t236 d08 assign head | unchanged | - |
| t236_d09_compact_head.lmx | accepted (pending) | t236 structural: t236 d09 compact head | unchanged | - |
| t236_f01_path_base.lmx | accepted (pending) | t236 structural: t236 f01 path base | unchanged | - |
| t236_f02_group_base.lmx | accepted (pending) | t236 structural: t236 f02 group base | unchanged | - |
| t236_g01_path_base_value.lmx | accepted (pending) | t236 structural: t236 g01 path base value | unchanged | - |
| t236_g02_path_base_depth2.lmx | accepted (pending) | t236 structural: t236 g02 path base depth2 | unchanged | - |
| t236_g03_path_base_long.lmx | accepted (pending) | t236 structural: t236 g03 path base long | unchanged | - |
| t236_g04_group_base_value.lmx | accepted (pending) | t236 structural: t236 g04 group base value | unchanged | - |
| t236_g05_path_base_comma.lmx | accepted (pending) | t236 structural: t236 g05 path base comma | unchanged | - |
| t236_g07_path_base_const_group.lmx | accepted (pending) | t236 structural: t236 g07 path base const group | unchanged | - |
| t236_g08_index_base.lmx | accepted | t236 structural: t236 g08 index base | unchanged | - |
| t236_g09_path_index_base.lmx | accepted | t236 structural: t236 g09 path index base | unchanged | - |
| t236_h01_cast_path_operand.lmx | accepted (pending) | t236 structural: t236 h01 cast path operand | unchanged | - |
| t236_h03_sizeof_path.lmx | accepted (pending) | t236 structural: t236 h03 sizeof path | unchanged | - |
| t236_h04_cast_path_depth2.lmx | accepted (pending) | t236 structural: t236 h04 cast path depth2 | unchanged | - |
| t236_h06_exact_name_path.lmx | accepted (pending) | t236 structural: t236 h06 exact name path | unchanged | - |
| t236_i03_sizeof_bare.lmx | accepted | t236 structural: t236 i03 sizeof bare | unchanged | - |
| t236_i04_const_bare.lmx | accepted | t236 structural: t236 i04 const bare | unchanged | - |
| t236_i07_address_prefix_in_sizeof.lmx | accepted | t236 structural: t236 i07 address prefix in sizeof | unchanged | - |
| t236_p04_c_name_in_cast.lmx | accepted (pending) | t236 structural: t236 p04 c name in cast | unchanged | - |
| t236_p08_exact_name_in_call.lmx | accepted (pending) | t236 structural: t236 p08 exact name in call | unchanged | - |
| t236_p09_exact_name_in_cast.lmx | accepted (pending) | t236 structural: t236 p09 exact name in cast | unchanged | - |
| t236_q01_c_call.lmx | accepted | t236 structural: t236 q01 c call | unchanged | - |
| t236_q02_c_path.lmx | accepted | t236 structural: t236 q02 c path | unchanged | - |
| t236_q03_c_index.lmx | accepted | t236 structural: t236 q03 c index | unchanged | - |
| t236_q04_c_name.lmx | accepted | t236 structural: t236 q04 c name | unchanged | - |
| t236_q05_c_name_prefix_at.lmx | accepted (pending) | t236 structural: t236 q05 c name prefix at | unchanged | - |
| t236_q06_c_at_in_brackets.lmx | accepted | t236 structural: t236 q06 c at in brackets | unchanged | - |
| t236_q07_c_arrow.lmx | accepted | t236 structural: t236 q07 c arrow | unchanged | - |
| t236_q08_c_head_whole.lmx | accepted (pending) | t236 structural: t236 q08 c head whole | unchanged | - |
| t236_q09_string_postfix.lmx | refused | t236 structural: t236 q09 string postfix | unchanged | - |
| t237_a01_flags_separator.lmx | accepted (pending) | t237 structural: t237 a01 flags separator | unchanged | - |
| t237_a02_nodes_positions.lmx | accepted (pending) | t237 structural: t237 a02 nodes positions | unchanged | - |
| t237_a03_flags_assign.lmx | accepted | t237 structural: t237 a03 flags assign | unchanged | - |
| t237_a07_flags_square_group.lmx | accepted | t237 structural: t237 a07 flags square group | unchanged | - |
| t237_a09_flags_compact.lmx | accepted | t237 structural: t237 a09 flags compact | unchanged | - |
| t237_a10_flags_lowered_place.lmx | accepted (pending) | t237 structural: t237 a10 flags lowered place | unchanged | - |
| t237_a11_flags_lowered_sizeof_bare.lmx | accepted (pending) | t237 structural: t237 a11 flags lowered sizeof bare | unchanged | - |
| t237_a13_flags_inactive.lmx | accepted (pending) | t237 structural: t237 a13 flags inactive | unchanged | - |
| t237_a14_flags_mark.lmx | accepted | t237 structural: t237 a14 flags mark | unchanged | - |
| value_return_after_blank_is_item.lmx | accepted | value return: value return after blank is item | unchanged | 3 |
| value_return_after_end_inside_named.lmx | accepted | value return: value return after end inside named | changes: end: args closes the args block; the value return after it is an item | 4 |
| value_return_after_end_is_item.lmx | accepted | value return: value return after end is item | changes: end: S closes S; the value return after it is an item | 4 |
| value_return_after_neighbour_is_item.lmx | accepted | value return: value return after neighbour is item | unchanged | 3 |
| value_return_after_receiver_prefix_name_closes.lmx | accepted | value return: value return after receiver prefix name closes | changes: value return closes a receiver-prefixed declaration | 3 |
| value_return_after_repeated_name_is_declaration.lmx | accepted | value return: value return after repeated name is declaration | changes: value return closes the second S: declaration | 3 |
| value_return_args_in_prepared.lmx | accepted | value return: value return args in prepared | unchanged | 3 |
| value_return_closes_nested_named.lmx | accepted | value return: value return closes nested named | changes: value return closes nested named declaration C inside D | 3 |
| value_return_flyweight_demo.lmx | accepted | value return: value return flyweight demo | changes: value return closes the demo: declaration | 3 |
| value_return_in_group_closes_block.lmx | accepted | value return: value return in group closes block | changes: value return inside parentheses closes block Point; size_t after it stays in the group | 3 |
| value_return_indented_after_blank_is_item.lmx | accepted | value return: value return indented after blank is item | unchanged | 3 |
| value_return_inside_body_is_item.lmx | accepted | value return: value return inside body is item | unchanged | 3 |
| value_return_not_after_control_head.lmx | accepted | value return: value return not after control head | unchanged | 3 |
| value_return_not_after_inline_body.lmx | accepted | value return: value return not after inline body | unchanged | 3 |
| value_return_one_level_after_block.lmx | accepted | value return: value return one level after block | unchanged | 3 |
| value_return_second_is_item.lmx | accepted | value return: value return second is item | changes: first value return closes S; the second return is an item | 3 |
| value_return_two_level_drop.lmx | refused | value return: value return two level drop | changes: value return after a two-level dedent refused today; accepted, return placed where written | 1,3 |
| value_return_two_level_drop_with_cutter.lmx | accepted | value return: value return two level drop with cutter | unchanged | 2,3 |
| value_return_two_level_while.lmx | refused | value return: value return two level while | changes: value return after a two-level dedent from while refused today; accepted under rules 1 and 3 | 1,3 |
| vertical_call_then_value_return.lmx | accepted | vertical call then value return | changes: value return after the vertical call ping: closes the call body | 3 |
| while_then_bare_return_is_item.lmx | accepted | while/then: while then bare return is item | unchanged | 3 |

## 2. Counts

Per classification (rows = 726):

| classification | rows |
|---|---|
| changes | 46 |
| decide | 92 |
| unchanged | 588 |

Per classification and status:

| classification | accepted | refused | mixed | accepted (pending) | refused (name only) | total |
|---|---|---|---|---|---|---|
| changes | 33 | 4 | 0 | 9 | 0 | 46 |
| decide | 4 | 5 | 0 | 83 | 0 | 92 |
| unchanged | 349 | 93 | 6 | 140 | 0 | 588 |
| total | 386 | 102 | 6 | 232 | 0 | 726 |

Records and cases with an exact expectation: 494 cases have a record; 232 have no record (pending or golden-only checks).

## 3. Cases whose expected output contains return, end, unclosed or close

The words are searched in the expected output only: expectations.json stdout_exact and stdout_file, and the *.out and *.tree goldens. expectations.json#N is the 0-based index of the record in that array. The listed classification says whether that word is a trailer (changes) or an ordinary item (unchanged).

| case | expected-output file(s) | words | classification |
|---|---|---|---|
| blank_01_factory.lmx | tests/parser/current/blank_01_factory.tree | return | unchanged |
| blank_08a_blank_inside_block_text.lmx | expectations.json#145 | end | changes |
| double_colon_data.lmx | expectations.json#164 | return | unchanged |
| empty_end_other_target_refused.lmx | expectations.json#40 | end | decide |
| exact_name_value_return_closes_declaration.lmx | expectations.json#199 | return | changes |
| fm_closed_by_bare_return.lmx | expectations.json#25 | return | changes |
| for_then_bare_return_is_item.lmx | expectations.json#198 | return | unchanged |
| graph_nested_l2.lm2 | tests/parser/current/graph_nested_l2.lm2.graph-lines.out; tests/parser/current/graph_nested_l2.lm2.graph-bytes.out | end | unchanged |
| group_bracket_end_closes_block.lmx | expectations.json#56 | end | changes |
| group_call_end_closes_block.lmx | expectations.json#58 | end | changes |
| group_in_mark.lmx | expectations.json#68 | end | changes |
| group_index_end_closes_block.lmx | expectations.json#57 | end | changes |
| group_nested_groups.lmx | expectations.json#67 | end | changes |
| headless_codex_dotted.lmx | expectations.json#30 | return | unchanged |
| headless_codex_fenced.lmx | expectations.json#31 | return | unchanged |
| headless_forms.lmx | expectations.json#32 | return | unchanged |
| headless_forms_vertical.lmx | expectations.json#33 | return | unchanged |
| if_then_bare_return.lmx | expectations.json#28 | return | unchanged |
| iterate_inline_bare_return_is_item.lmx | expectations.json#196 | return | unchanged |
| iterate_inline_value_return_is_item.lmx | expectations.json#195 | return | unchanged |
| named_structure_closed_by_bare_return.lmx | expectations.json#26 | return | changes |
| named_structure_then_value_return.lmx | expectations.json#27 | return | changes |
| parenthesis_bare_return_closes_block.lmx | expectations.json#52 | return | changes |
| parenthesis_end_after_semicolon_is_field.lmx | expectations.json#47 | end | unchanged |
| parenthesis_end_closes_block.lmx | expectations.json#42 | end | changes |
| parenthesis_end_closes_nested_block.lmx | expectations.json#44 | end | changes |
| parenthesis_end_closes_two_blocks.lmx | expectations.json#45 | end | changes |
| parenthesis_end_without_block_is_field.lmx | expectations.json#46 | end | unchanged |
| parts_constructs.lmx | tests/parser/current/parts_constructs.parts-lines.out; tests/parser/current/parts_constructs.parts-bytes.out; tests/parser/current/parts_constructs.parts-offsets.out | end | changes |
| parts_dotted_prefix.lmx | tests/parser/current/parts_dotted_prefix.parts-bytes.out | return | unchanged |
| path_head_bare_return_is_item.lmx | expectations.json#188 | return | unchanged |
| path_head_value_return_is_item.lmx | expectations.json#187 | return | unchanged |
| prefix_type_count_operand_scope.lmx | expectations.json#291 | return | unchanged |
| prefix_type_exact_heads.lmx | expectations.json#284 | return | unchanged |
| prefix_type_literal_count_operands.lmx | expectations.json#292 | return | unchanged |
| prefix_type_pointer_cast.lmx | expectations.json#289 | return | unchanged |
| prefix_type_pointer_lowering.lmx | expectations.json#286 | return | unchanged |
| primitive_head_bare_return_is_item.lmx | expectations.json#192 | return | unchanged |
| primitive_head_value_return_is_item.lmx | expectations.json#193 | return | unchanged |
| primitive_name_without_cell_bare_return_closes.lmx | expectations.json#194 | return | changes |
| quotes_block_n3.lmx | expectations.json#548 | end | changes |
| quotes_block_n4.lmx | expectations.json#549 | end | changes |
| quotes_block_n80.lmx | expectations.json#550 | end | changes |
| receiver_head_bare_return_is_item.lmx | expectations.json#186 | return | unchanged |
| receiver_head_merge_bare_return_is_item.lmx | expectations.json#190 | return | unchanged |
| resume_long_depth.lmx | tests/parser/current/resume_long_depth.parts-bytes.deep.out; tests/parser/current/resume_long_depth.parts-each-offsets.deep.out | return | unchanged |
| resume_long_prefix.lmx | tests/parser/current/resume_long_prefix.parts-bytes.deep.out; tests/parser/current/resume_long_prefix.parts-each-offsets.deep.out | return | unchanged |
| resume_split_depth.lmx | tests/parser/current/resume_split_depth.parts-bytes.deep.out; tests/parser/current/resume_split_depth.parts-each-offsets.deep.out | return | unchanged |
| slice_dotted_document.lmx | expectations.json#281 | end | changes |
| string_mark_block.lmx | expectations.json#116 | end | changes |
| value_return_after_blank_is_item.lmx | expectations.json#172 | return | unchanged |
| value_return_after_end_inside_named.lmx | expectations.json#178 | end,return | changes |
| value_return_after_end_is_item.lmx | expectations.json#174 | end,return | changes |
| value_return_after_neighbour_is_item.lmx | expectations.json#170 | return | unchanged |
| value_return_after_receiver_prefix_name_closes.lmx | expectations.json#191 | return | changes |
| value_return_after_repeated_name_is_declaration.lmx | expectations.json#189 | return | changes |
| value_return_args_in_prepared.lmx | expectations.json#180 | return | unchanged |
| value_return_closes_nested_named.lmx | expectations.json#179 | return | changes |
| value_return_flyweight_demo.lmx | expectations.json#185 | return | changes |
| value_return_in_group_closes_block.lmx | expectations.json#177 | return | changes |
| value_return_indented_after_blank_is_item.lmx | expectations.json#173 | return | unchanged |
| value_return_inside_body_is_item.lmx | expectations.json#171 | return | unchanged |
| value_return_not_after_control_head.lmx | expectations.json#175 | return | unchanged |
| value_return_not_after_inline_body.lmx | expectations.json#176 | return | unchanged |
| value_return_one_level_after_block.lmx | expectations.json#181 | return | unchanged |
| value_return_second_is_item.lmx | expectations.json#169 | return | changes |
| value_return_two_level_drop_with_cutter.lmx | expectations.json#183 | return | unchanged |
| vertical_call_then_value_return.lmx | expectations.json#29 | return | changes |
| while_then_bare_return_is_item.lmx | expectations.json#197 | return | unchanged |


Notes: graph_nested_l2.lm2 holds 'end' only as the graph printer's closing line 'end: L2' in its golden, not as an input end; it stays unchanged.
