# Сводка Haiku по части graph n–z (SONNET-HAIKU-TESTMIG-20261129-52)

Карточки всего: 183. Решения по партиям g3–g10: 143 строк. Партии g1, g2: только расписки (A 0, B 31, C 9).

| класс | число (g3–g10) |
| --- | --- |
| A | 22 |
| B | 103 |
| C | 15 |
| D | 3 |
| ? | 0 |

## B по маршрутам

- старая форма data\ не переписана (правило 18), открыто: 42
- код/фаза не локализован (открыто): 26
- правило 16/21 (node/shared): 12
- правила 1–3 (fn:/sub:): 7
- правило 18 (путь, индекс, слот): 4
- правило 9/22/27 (запись Name:, корень): 3
- D: история (правило 41): 2
- прочее: rules 22 and 9: entry record Main and separator not converte: 2
- правило 12 (тип в записи): 2
- прочее: pair: c.Custom: p (prior local p) changed to c.Custom: p_cas: 1
- прочее: rule 9/22: names in backquotes (R\Q) not converted; code 3 n: 1
- правило 23 (Observed): 1

## C (контроли)

- whole_kind.lm3 (g10): правило 23: результат main читается через Observed\result; контроль (Wrong с полями c и a) PASS: отказ 4 — вид структуры
- whole_missing.lm3 (g10): правило 23: результат через Observed\result; контроль (OnlyC с полем a) PASS: отказ 5 — отсутствует поле a
- post_error.lm3 (g3): отказ 6 в базе и в попытке; контроль post_error.control.lm3 (1 / 1) даёт выход 1
- received_field_read_refused.lm3 (g4): control received_field_read_refused.control.lm3 (field read replaced by literal) exits 0; cause: read line 21
- reference_number_refused.lm3 (g4): control reference_number_refused.control.lm3 (merge replaced by plain call) exits 0; cause: merge in numeric context
- scan_unknown_after_effect.lm3 (g6): control scan_unknown_after_effect.control.lm3 exits 0; cause: unknown name nosuch(1) after effect
- scan_variable_below_read.lm3 (g6): control scan_variable_below_read.control.lm3 exits 0; cause: read of later before its declaration
- select_computed_opened.lm3 (g6): control select_computed_opened.control.lm3 (f(1; 2)) exits 0; cause: merge operand
- select_form_before_effect.lm3 (g6): control select_form_before_effect.control.lm3 exits 0; cause: unknown name z before the effect
- select_operator_long.lm3 (g6): control select_operator_long.control.lm3 (int formal, operator kept) exits 0; cause: long formal admission
- select_operator_u8.lm3 (g7): control select_operator_u8.control.lm3 (u8 formal replaced by int) exits 0; cause: u8 formal admission
- select_sub_two_decls.lm3 (g7): control select_sub_two_decls.control.lm3 (sub actual replaced by 1, both descriptions kept) exits 0; cause: sub without value as actual
- struct_launch_operand.lm3 (g9): контроль struct_launch_operand.control.lm3 (int: r 3 вместо launch в операнде) PASS; отказ 5 из-за launch без результата
- sub_void_value.lm3 (g9): контроль sub_void_value.control.lm3 (effect() вместо sink()) PASS; отказ 5 из-за sub без значения как фактического аргумента
- uninit_reference_wrong.lm3 (g9): контроль uninit_reference_wrong.control.lm3 (вызов take удалён) PASS; пара @int: p и фактический аргумент даёт 4 (контроль с адресом @before

## A

- path_write_replaces_one_cell.lm3 (g3)
- precedence.lm3 (g3)
- root_closed_names.lm3 (g5)
- root_repeat_refused.lm3 (g5)
- scan_free_name_written.lm3 (g6)
- scan_structure_below_use.lm3 (g6)
- scan_unreached_branch_unknown.lm3 (g6)
- select_autofill_after.lm3 (g6)
- select_group_receiver.lm3 (g6)
- select_named_reverse_effects.lm3 (g6)
- select_opened_one.lm3 (g6)
- select_opened_two.lm3 (g6)
- select_required_default.lm3 (g7)
- selector_call_heads.lm3 (g7)
- selector_component.lm3 (g7)
- selector_lookahead.lm3 (g7)
- send_exit.lm3 (g7)
- send_in_fn.lm3 (g8)
- struct_actual_default_suppressed.lm3 (g8)
- struct_actual_named_data.lm3 (g8)
- struct_launch_literal.lm3 (g8)
- uninit_reference_missing.lm3 (g9)

## D (история)

- trailer_return_fn_body.lm3 (g9)
- trailer_return_fn_empty.lm3 (g9)
- trailer_return_sub.lm3 (g9)
