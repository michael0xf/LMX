# Расписка Haiku: срез part 6, сводка по 183 карточкам (SONNET-HAIKU-TESTMIG-20261129-70)

Итог по классам (cards.tsv, 183 строки): A 28, B 114, C 31, D 10; сумма 183.
Исправление: g10 whole_kind и whole_missing переведены из B в C (решения g10 с контролями; cards.tsv обновлён).

## B по причинам (число строк)

| причина | строк |
| --- | --- |
| отказ по коду, причина не локализована | 30 |
| вопрос Q-N (нет попытки в part6) | 22 |
| прочее (см. маршрут) | 16 |
| вызов call: или :=: (правило 18/30) | 11 |
| путь data\ или DATA вызова (правило 18) | 9 |
| старая форма fn:/sub: осталась (правила 1–3) | 9 |
| вопрос Q-S (нет попытки в part6) | 4 |
| вопрос Q-X (нет попытки в part6) | 3 |
| старая форма private: (правила 13/20) | 3 |
| старая форма @: имя Тип (правило 12) | 2 |
| node/shared (правило 16) | 2 |
| вопрос Q-M (нет попытки в part6) | 1 |
| вопрос Q-O (нет попытки в part6) | 1 |
| значения после тела (правило 23) | 1 |

Группы: g3–g10 по первой старой форме, оставшейся в попытке (decide6) и по маршруту решения; g1–g2 по коду вопроса карточки (Q-N, Q-S, Q-X, Q-M, Q-O) — попытки в part6 для них нет. «Отказ по коду, причина не локализована» — класс B без однострочной причины.

## B по признаку: попытка по правилам не делалась

Всего 43 строк: g1–g2 (вопросы, без попытки в part6) и строки g3–g9, у которых попытка побайтно равна базе или в маршруте записано «не переписан».

- g1 named_arguments.lm3
- g1 named_duplicate.lm3
- g1 named_mixed_duplicate.lm3
- g1 named_positional_after.lm3
- g1 named_required.lm3
- g1 named_unknown.lm3
- g1 nested_expressions.lm3
- g1 node_bare_local.lm3
- g1 node_if_body.lm3
- g1 node_inner_read.lm3
- g1 node_inner_write.lm3
- g1 node_read.lm3
- g1 node_structure.lm3
- g1 node_structure_given.lm3
- g2 node_unexecuted.lm3
- g2 node_vs_dynamic.lm3
- g2 node_write.lm3
- g2 occurrence_index.lm3
- g2 ordinary_nested_methods.lm3
- g2 own_effects.lm3
- g2 own_error.lm3
- g2 own_initializer.lm3
- g2 own_publication.lm3
- g2 p0_argument_structure.lm3
- g2 p0_method_data.lm3
- g2 path_context_alias_after_call.lm2
- g2 path_context_alias_chain.lm2
- g2 path_context_alias_reassigned.lm2
- g2 path_context_rhs_call_once.lm2
- g2 path_write.lm3
- g2 path_write_double_field.lm3
- g3 private_binding.lm3
- g3 received_assignment_preflight_refused.lm3
- g4 receiver_actual_order.lm3
- g4 receiver_args_refused.lm3
- g4 receiver_colon_refused.lm3
- g4 receiver_forms.lm3
- g4 receiver_inert_group.lm3
- g4 receiver_name_refused.lm3
- g5 root_computed_early_refused.lm3
- g5 sc_nested_emitted_body.lm3
- g7 selector_escaped.lm3
- g9 trailer_return_named.lm3

## Все 183 строки

| batch | путь | класс |
| --- | --- | --- |
| g1 | named_admission_order.lm3 | C |
| g1 | named_arguments.lm3 | B |
| g1 | named_duplicate.lm3 | B |
| g1 | named_mixed_duplicate.lm3 | B |
| g1 | named_positional_after.lm3 | B |
| g1 | named_required.lm3 | B |
| g1 | named_unknown.lm3 | B |
| g1 | nested_expressions.lm3 | B |
| g1 | nested_missing.lm3 | C |
| g1 | node_assign.lm3 | C |
| g1 | node_bare_local.lm3 | B |
| g1 | node_fn_name.lm3 | C |
| g1 | node_formal.lm3 | C |
| g1 | node_if_body.lm3 | B |
| g1 | node_inner_read.lm3 | B |
| g1 | node_inner_write.lm3 | B |
| g1 | node_read.lm3 | B |
| g1 | node_record.lm3 | C |
| g1 | node_structure.lm3 | B |
| g1 | node_structure_given.lm3 | B |
| g2 | node_unexecuted.lm3 | B |
| g2 | node_vs_dynamic.lm3 | B |
| g2 | node_write.lm3 | B |
| g2 | occurrence_bare_refused.lm3 | C |
| g2 | occurrence_index.lm3 | B |
| g2 | open_data_missing.lm3 | C |
| g2 | ordinary_nested_duplicate_refused.lm3 | C |
| g2 | ordinary_nested_methods.lm3 | B |
| g2 | own_effects.lm3 | B |
| g2 | own_error.lm3 | B |
| g2 | own_initializer.lm3 | B |
| g2 | own_publication.lm3 | B |
| g2 | p0_argument_structure.lm3 | B |
| g2 | p0_method_data.lm3 | B |
| g2 | path_context_alias_after_call.lm2 | B |
| g2 | path_context_alias_chain.lm2 | B |
| g2 | path_context_alias_reassigned.lm2 | B |
| g2 | path_context_rhs_call_once.lm2 | B |
| g2 | path_write.lm3 | B |
| g2 | path_write_double_field.lm3 | B |
| g3 | path_write_native_level2.lm2 | B |
| g3 | path_write_replaces_one_cell.lm3 | A |
| g3 | physical_reference_int_refused.lm3 | B |
| g3 | physical_reference_records.lm3 | B |
| g3 | physical_reference_structure_refused.lm3 | B |
| g3 | place_missing_selector_reached.lm3 | B |
| g3 | place_reference_launch.lm3 | B |
| g3 | place_reference_unknown.lm3 | B |
| g3 | point_fields.lm3 | A |
| g3 | point_missing.lm3 | C |
| g3 | point_required.lm3 | C |
| g3 | point_take.lm3 | A |
| g3 | post_error.lm3 | C |
| g3 | post_loop.lm3 | B |
| g3 | precedence.lm3 | A |
| g3 | private_binding.lm3 | B |
| g3 | private_data_write.lm3 | B |
| g3 | private_path_write.lm3 | B |
| g3 | received_assignment_preflight_refused.lm3 | B |
| g3 | received_assignment_snapshots.lm3 | B |
| g4 | received_field_read_refused.lm3 | C |
| g4 | received_structure_values.lm3 | B |
| g4 | receiver_actual_order.lm3 | B |
| g4 | receiver_args_refused.lm3 | B |
| g4 | receiver_code_refused.lm3 | C |
| g4 | receiver_colon_refused.lm3 | B |
| g4 | receiver_data_refused.lm3 | B |
| g4 | receiver_forms.lm3 | B |
| g4 | receiver_inert_group.lm3 | B |
| g4 | receiver_name_refused.lm3 | B |
| g4 | receiving_bare_read.lm3 | B |
| g4 | receiving_group_roles.lm2 | B |
| g4 | receiving_names.lm2 | B |
| g4 | receiving_unknown_door.lm2 | B |
| g4 | receiving_whole_read.lm3 | B |
| g4 | receiving_whole_read_list.lm3 | B |
| g4 | reference_alias.lm3 | A |
| g4 | reference_int_work.lm3 | B |
| g4 | reference_model_refused.lm3 | B |
| g4 | reference_number_refused.lm3 | C |
| g5 | reference_state_in_frame.lm3 | B |
| g5 | reference_work.lm3 | B |
| g5 | requirement_at_use_ok.lm3 | A |
| g5 | requirement_at_use_refused.lm3 | C |
| g5 | retained_declaration_rhs_write.lm3 | B |
| g5 | root_callable_before_line.lm3 | B |
| g5 | root_closed_names.lm3 | A |
| g5 | root_computed_early_refused.lm3 | B |
| g5 | root_computed_namespace.lm3 | B |
| g5 | root_frame_snapshots.lm3 | B |
| g5 | root_occurrence_index.lm3 | B |
| g5 | root_repeat_refused.lm3 | A |
| g5 | saved_address.lm3 | B |
| g5 | sc_nested_emitted_body.lm3 | B |
| g5 | sc_result_as_actual.lm3 | B |
| g5 | scan_callable_below_call.lm3 | B |
| g5 | scan_free_name_address_assigned.lm3 | B |
| g5 | scan_free_name_address_first_use.lm3 | B |
| g5 | scan_free_name_held.lm3 | B |
| g5 | scan_free_name_held_argument.lm3 | B |
| g6 | scan_free_name_written.lm3 | A |
| g6 | scan_structure_below_use.lm3 | A |
| g6 | scan_unknown_after_effect.lm3 | C |
| g6 | scan_unreached_branch_unknown.lm3 | A |
| g6 | scan_variable_below_read.lm3 | C |
| g6 | select_autofill_after.lm3 | A |
| g6 | select_both_one_decl.lm3 | B |
| g6 | select_both_one_field.lm3 | B |
| g6 | select_computed_opened.lm3 | C |
| g6 | select_form_before_effect.lm3 | C |
| g6 | select_group_receiver.lm3 | A |
| g6 | select_named_reverse_effects.lm3 | A |
| g6 | select_named_whole.lm3 | D |
| g6 | select_nested_carried.lm3 | D |
| g6 | select_nested_inner_ambiguous.lm3 | D |
| g6 | select_opened_name_field.lm3 | B |
| g6 | select_opened_one.lm3 | A |
| g6 | select_opened_two.lm3 | A |
| g6 | select_opened_value_field.lm3 | D |
| g6 | select_operator_long.lm3 | C |
| g7 | select_operator_u8.lm3 | C |
| g7 | select_receiver_sole_ref.lm3 | B |
| g7 | select_receiver_two_ref.lm3 | B |
| g7 | select_required_default.lm3 | A |
| g7 | select_required_hidden.lm3 | D |
| g7 | select_required_none.lm3 | B |
| g7 | select_sub_two_decls.lm3 | C |
| g7 | select_w_e_two_decls.lm3 | D |
| g7 | select_whole_w.lm3 | B |
| g7 | selector_admission.lm3 | B |
| g7 | selector_admission_missing.lm3 | B |
| g7 | selector_call_heads.lm3 | A |
| g7 | selector_collision.lm3 | B |
| g7 | selector_colon.lm3 | B |
| g7 | selector_component.lm3 | A |
| g7 | selector_escaped.lm3 | B |
| g7 | selector_lookahead.lm3 | A |
| g7 | selector_root.lm3 | B |
| g7 | self_record_dispatch.lm3 | B |
| g7 | send_exit.lm3 | A |
| g8 | send_in_fn.lm3 | A |
| g8 | slot_atom_copy.lm3 | B |
| g8 | slot_atom_lexical.lm3 | A |
| g8 | slot_atom_replace.lm3 | B |
| g8 | slot_atom_rhs.lm3 | B |
| g8 | slot_bounds_rhs_refused.lm3 | B |
| g8 | slot_fact_growth.lm3 | B |
| g8 | slot_typed_refused.lm3 | B |
| g8 | slot_typed_rhs_refused.lm3 | B |
| g8 | struct_actual_declaration.lm3 | B |
| g8 | struct_actual_default_suppressed.lm3 | A |
| g8 | struct_actual_named_data.lm3 | A |
| g8 | struct_actual_named_unknown_refused.lm3 | B |
| g8 | struct_index.lm3 | B |
| g8 | struct_index_admit.lm3 | B |
| g8 | struct_index_range.lm3 | C |
| g8 | struct_launch_args.lm3 | B |
| g8 | struct_launch_given.lm3 | B |
| g8 | struct_launch_literal.lm3 | A |
| g8 | struct_launch_method.lm3 | B |
| g9 | struct_launch_operand.lm3 | C |
| g9 | struct_launch_operand_root.lm3 | C |
| g9 | struct_launch_two.lm3 | B |
| g9 | sub_calls.lm3 | B |
| g9 | sub_error.lm3 | C |
| g9 | sub_void_value.lm3 | C |
| g9 | trailer_return_fn_body.lm3 | D |
| g9 | trailer_return_fn_data.lm3 | D |
| g9 | trailer_return_fn_empty.lm3 | D |
| g9 | trailer_return_fn_structure_type.lm3 | B |
| g9 | trailer_return_named.lm3 | B |
| g9 | trailer_return_sub.lm3 | D |
| g9 | typeof.lm3 | B |
| g9 | uninit_reference_merge.lm3 | B |
| g9 | uninit_reference_missing.lm3 | A |
| g9 | uninit_reference_places.lm3 | B |
| g9 | uninit_reference_visibility.lm3 | A |
| g9 | uninit_reference_wrong.lm3 | C |
| g9 | var_copy_nesting.lm3 | B |
| g9 | whole_arguments.lm3 | B |
| g10 | whole_empty.lm3 | B |
| g10 | whole_kind.lm3 | C |
| g10 | whole_missing.lm3 | C |

## Карточки (cards.tsv)

- 385a34f63fdc8fbeb111ac626d73fe6b5cd6cd56c725fde974307e772e8dab6a  part6/cards.tsv
