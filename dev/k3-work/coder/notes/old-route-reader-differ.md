# The sources whose graph the old route and the Reader make different

coder, 20 December 2026. A scratch probe by the Python bootstrap (not a gate): every source of the printer gate read by the two routes, the old
parser (`Parser\arena_source_count\parse`, as the trip of the printer gate test reads it) and the Reader (`Reader\arena_source_count\read`), both
with the Builder; each graph given to the writer of `sys.toLmx` and the text read again by its route; the two graphs compared. The run of the
probe: the run folder of BASE 67a690eb3 (the probe made again after its first output was removed; the first run said 155, this one 154).

## The table

| the old parser | the Reader | alike | sources |
| --- | --- | --- | --- |
| refuses the source | refuses the source | — | 129 |
| written, read back alike | refuses the source | — | 126 |
| written, read back alike | written, read back alike | the graphs are equal | 573 |
| written, read back alike | written, read back alike | **the graphs differ** | 65 |
| my writer refuses the graph | refuses the source | — | 220 |
| my writer refuses the graph | written, read back alike | **the graphs differ** | 87 |
| my writer refuses the graph | my writer refuses the graph | the graphs are equal | 38 |
| another graph or refused | refuses the source | — | 9 |
| another graph or refused | written, read back alike | **the graphs differ** | 2 |
| another graph or refused | written, read back alike | the graphs are equal | 1 |

The 154 = 65 + 87 + 2: the sources that both routes read and of which the two graphs differ. How they differ (the first run): an operation
stays atoms on the old route (`x + 1`: `x`, `+`, `1`; the Reader makes `+{x 1}`); `@name` (an atom against `@{name}`); a headless form; a declared
name (`q :[2]Point`: the old route makes a Structure `q{ { :| [ } }`).

## The 154 by file

The paths are as the probe read them: the parser set of the tests of the printer gate, its `current/` and its `imported/` under
`base-tests/tests/parser/`; the stream samples of `lmx-dev/kernel-3/tests/parser-stream-reference.txt` (each sample undone into a file of its
own); and the `single` trip of the printer gate test (`g09_single.lmx`).

### The parser set: 142

| the source | by the old parser | by the Reader |
| --- | --- | --- |
| `current/assign_call_comma_fields.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_call_semicolon_segments.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_call_spaced_fields.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_group_after_indent.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_group_call_semicolon.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_group_call_spaced.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_group_in_field.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_group_token_end.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_group_two_groups.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_kept_double_colon_call.lmx` | written, read back alike | written, read back alike |
| `current/assign_kept_frame_spaced.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_kept_in_call.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_kept_in_group.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_kept_in_index.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_kept_index_group_assign.lmx` | the written text is refused or reads into another graph | written, read back alike |
| `current/assign_kept_no_value.lmx` | my writer refuses the graph | written, read back alike |
| `current/assign_kept_two_names.lmx` | my writer refuses the graph | written, read back alike |
| `imported/01-old-worked/tests/comma_semicolon_short_form.lmx` | written, read back alike | written, read back alike |
| `imported/01-old-worked/tests/multiline_paren.lmx` | my writer refuses the graph | written, read back alike |
| `imported/01-old-worked/tests/paren_bounded_multiline.lmx` | my writer refuses the graph | written, read back alike |
| `imported/03-l1/tests/p0_tree_contract/B_print_ab_semi_c.lmx` | written, read back alike | written, read back alike |
| `imported/03-l1/tests/p0_tree_contract/B_repeat_decl_p0.lmx` | written, read back alike | written, read back alike |
| `imported/03-l1/tests/p0_tree_contract/B_semicolon.lmx` | written, read back alike | written, read back alike |
| `current/blank_01_factory.lmx` | my writer refuses the graph | written, read back alike |
| `current/call_line_token_after.lmx` | my writer refuses the graph | written, read back alike |
| `current/conditional_multiline_group.lmx` | my writer refuses the graph | written, read back alike |
| `current/depth_joined_lib_path_refused.lmx` | written, read back alike | written, read back alike |
| `current/depth_line_quiet_depth_mark.lmx` | written, read back alike | written, read back alike |
| `current/double_colon_assign_kept.lmx` | my writer refuses the graph | written, read back alike |
| `current/double_colon_data.lmx` | written, read back alike | written, read back alike |
| `current/double_colon_one_group.lmx` | written, read back alike | written, read back alike |
| `current/double_colon_reference.lmx` | written, read back alike | written, read back alike |
| `current/double_colon_two_right.lmx` | written, read back alike | written, read back alike |
| `current/group_disabled_item.lmx` | my writer refuses the graph | written, read back alike |
| `current/group_line_in_index_slice.lmx` | the written text is refused or reads into another graph | written, read back alike |
| `current/group_line_under_question.lmx` | my writer refuses the graph | written, read back alike |
| `current/group_line_under_question_nested.lmx` | my writer refuses the graph | written, read back alike |
| `current/group_line_under_question_two.lmx` | my writer refuses the graph | written, read back alike |
| `current/headless_codex_fenced.lmx` | my writer refuses the graph | written, read back alike |
| `current/headless_forms.lmx` | my writer refuses the graph | written, read back alike |
| `current/iterate_inline_bare_return_is_item.lmx` | written, read back alike | written, read back alike |
| `current/iterate_inline_value_return_is_item.lmx` | written, read back alike | written, read back alike |
| `current/levels_colon_author_pair.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_colon_author_pair_semicolon.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_colon_colon_comma_before.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_colon_comma_decl_line.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_colon_compact_then_sign.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_colon_sign_inline.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_colon_sign_line.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_atoms_sign_same.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_deeper.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_in_block_deeper.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_in_block_outer.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_in_block_same.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_same_level.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_semicolon.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_author_two_deeper.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_compact_sign_same.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_hand_short_sign_same.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_mix_word_mark_path.lmx` | written, read back alike | written, read back alike |
| `current/levels_mix_word_number.lmx` | my writer refuses the graph | written, read back alike |
| `current/levels_mix_word_path_two_marks.lmx` | written, read back alike | written, read back alike |
| `current/levels_mix_word_prefixed_head.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_062920d1.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_0df493fc.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_1266e939.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_175352c6.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_510b687e.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_66f43934.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_79d20589.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_845919fb.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_8b7a9958.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_94c09671.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_a1f966ed.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_a3119245.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_a758b6b6.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_d3169f04.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_e5c7b662.lmx` | written, read back alike | written, read back alike |
| `current/levels_semi_e5f6e731.lmx` | written, read back alike | written, read back alike |
| `current/parenthesis_until_closes_loop.lmx` | my writer refuses the graph | written, read back alike |
| `current/path_head_bare_return_is_item.lmx` | written, read back alike | written, read back alike |
| `current/path_head_value_return_is_item.lmx` | written, read back alike | written, read back alike |
| `current/prefix_type_pointer_cast.lmx` | written, read back alike | written, read back alike |
| `current/prefix_type_pointer_lowering.lmx` | written, read back alike | written, read back alike |
| `current/remainder_percent_between.lmx` | my writer refuses the graph | written, read back alike |
| `current/remainder_percent_group.lmx` | my writer refuses the graph | written, read back alike |
| `current/semicolon_short_tail.lmx` | written, read back alike | written, read back alike |
| `current/slice_cannot_supply_conditional_else.lmx` | my writer refuses the graph | written, read back alike |
| `current/slice_multiline.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing2_and_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing2_plus_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing2_plus_4.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing2_plus_5.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing2_semicolon_1.lmx` | written, read back alike | written, read back alike |
| `current/spacing2_semicolon_2.lmx` | written, read back alike | written, read back alike |
| `current/spacing2_semicolon_3.lmx` | written, read back alike | written, read back alike |
| `current/spacing2_semicolon_4.lmx` | written, read back alike | written, read back alike |
| `current/spacing2_star_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signalone_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signalone_2.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signalone_3.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signend_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signend_3.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signend_4.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing3_signstart_2.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing4_paths_1.lmx` | written, read back alike | written, read back alike |
| `current/spacing4_paths_4.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_at_1.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_at_3.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_path_1.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_path_3.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_path_5.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_path_7.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_sign_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing5_sign_3.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing5_sign_4.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing5_sign_5.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing5_sq_3.lmx` | written, read back alike | written, read back alike |
| `current/spacing5_sq_5.lmx` | written, read back alike | written, read back alike |
| `current/spacing_assign_3.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing_comma_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing_comma_2.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing_comma_3.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing_double_colon_1.lmx` | written, read back alike | written, read back alike |
| `current/spacing_double_colon_2.lmx` | written, read back alike | written, read back alike |
| `current/spacing_group_assign_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing_semicolon_1.lmx` | my writer refuses the graph | written, read back alike |
| `current/spacing_semicolon_2.lmx` | my writer refuses the graph | written, read back alike |
| `current/t233_e09_separate_arrays_path.lmx` | written, read back alike | written, read back alike |
| `current/t233_e11_two_indexes.lmx` | written, read back alike | written, read back alike |
| `current/t233_f03_prefix_name.lmx` | written, read back alike | written, read back alike |
| `current/t233_f06_prefix_space_before.lmx` | written, read back alike | written, read back alike |
| `current/t233_f09_prefix_series.lmx` | written, read back alike | written, read back alike |
| `current/t233_f13_after_index.lmx` | written, read back alike | written, read back alike |
| `current/t233_f15_after_number.lmx` | written, read back alike | written, read back alike |
| `current/t233_f16_after_operator.lmx` | my writer refuses the graph | written, read back alike |
| `current/t233_g02_address_group.lmx` | written, read back alike | written, read back alike |
| `current/t233_g03_address_path.lmx` | written, read back alike | written, read back alike |
| `current/t233_g04_address_compact.lmx` | written, read back alike | written, read back alike |
| `current/t236_d05_address_prefix.lmx` | my writer refuses the graph | written, read back alike |
| `current/t236_i07_address_prefix_in_sizeof.lmx` | written, read back alike | written, read back alike |
| `current/t237_a03_flags_assign.lmx` | my writer refuses the graph | written, read back alike |

### The stream samples: 11

| the source | by the old parser | by the Reader |
| --- | --- | --- |
| `064_stars.lmx` | my writer refuses the graph | written, read back alike |
| `069_dot_numbers.lmx` | my writer refuses the graph | written, read back alike |
| `082_group_comma.lmx` | my writer refuses the graph | written, read back alike |
| `083_comma_expressions.lmx` | my writer refuses the graph | written, read back alike |
| `084_comma_between.lmx` | my writer refuses the graph | written, read back alike |
| `085_comma_body.lmx` | my writer refuses the graph | written, read back alike |
| `086_comma_colon_frame.lmx` | my writer refuses the graph | written, read back alike |
| `087_comma_segments.lmx` | my writer refuses the graph | written, read back alike |
| `088_comma_skipped.lmx` | my writer refuses the graph | written, read back alike |
| `089_comma_trailing.lmx` | my writer refuses the graph | written, read back alike |
| `106_string_mark_faults.lmx` | written, read back alike | written, read back alike |

### The `single` trip of the printer gate test: 1

| the source | by the old parser | by the Reader |
| --- | --- | --- |
| `g09_single.lmx` | my writer refuses the graph | written, read back alike |

