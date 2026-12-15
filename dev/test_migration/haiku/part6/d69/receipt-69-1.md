# Расписка Haiku: -69, перенос trailer и три uninit_reference (SONNET-HAIKU-TESTMIG-20261129-69)

| строка | база | попытка | значения | класс | маршрут |
| --- | --- | --- | --- | --- | --- |
| trailer_return_fn_data | PASS | PASS (перенос) | seen 8 совпало, но назначение не сохранено | D | история (правило 41): завершающий return старой формы fn с частью данных уходит в конец тела; при переносе теряется; текст убран из batches/g9 (-69) |
| uninit_reference_visibility | PASS | PASS | before_write 1001028, after_set 1001025, after_null 1001025, seen 7: совпали с .expected | A | - |
| uninit_reference_merge | run 5 | run 5 | отказ 5 как в базе; ожидается успех; без строки call отказ 2 | B | call(Mixed; fill_case\Fill) (правило 30) и причина отказа 5 не локализованы |
| uninit_reference_places | run 5 | run 3 | отказ 3, база 5; без строк call отказ 3 | B | не локализовано; строки call(S; ...) не причина (правило 30 для них тоже) |

Классы: A 1 (uninit_reference_visibility), D 1 (trailer_return_fn_data, история), B 2 (uninit_reference_merge, uninit_reference_places).

## Попытки (SHA-256)

- 3c3a7e9afb12b074a03bdc7d24cd22dccbd10bdde76d4e5945a21de4a38d0fa6  part6/attempts/g9/uninit_reference_visibility.lm3
- eb9c18c0c7536ce4ca45760064241864466e6e6b7d8186dc7d3460cf89b64912  part6/attempts/g9/uninit_reference_merge.lm3
- 4e32ad48625e80c6e81a013090c2f4184cf75117c4527a5c3f6ed9c3191a0cbe  part6/attempts/g9/uninit_reference_places.lm3
