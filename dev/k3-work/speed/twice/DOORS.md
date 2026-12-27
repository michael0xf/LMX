# Входы из Interpreter в обходчик переводчика, которых не было в 225 (speed, по чтению interpreter.lm2 кандидата 226)

| строка | метод Interpreter | зовёт Walk | что нужно от состояния обхода | чья доля |
| --- | --- | --- | --- | --- |
| 1194, 1250 | state_callee_actuals_labels handed | data_group_to_ref_lmx written | только arena | mac-numbers/groupval, mac-sonnet/satisfies |
| 3469 | state_type_to_int_entry aimed | arena_type_to_int pointer | ничего: берёт arena | — (метод графа уже сейчас) |
| 5277 | state_slot_to_int computed | name_to_int_signature only | wanted | mac-numbers 2ed720d96 |
| 5278-5294 | то же | signature_value of, satisfied | arena, callee, top; satisfied: arena | mac-numbers 2ed720d96 |
| 5288, 6089 | computed, typed_of | type_to_ref_lmx_signature shape | arena | mac-numbers 2ed720d96 |
| 5291, 6094 | computed, typed_of | signature_canonical written | arena и рабочие поля разбора | mac-numbers 2ed720d96 |
| 5325 | то же | arrow_to_int keyed | arena, callee, wanted | mac-numbers 2ed720d96 |
| 5624 | state_slot_to_int called | holder_to_ref_lmx_checks built | arena, named | mac-sonnet/satisfies |
| 5707, 5715 | то же | data_group written, members | arena | mac-numbers/groupval |
| 7178 | state_slot_to_int assigned | model_to_ref_lmx of_type (×2) | arena | texts 760fb47cd |
| 7703 | state_named_block_to_ref_ref expression | node_to_ref_char_unfit words | arena, wanted | mac-numbers 0766eea7e |

По чтению: ни одному не нужен сам обход программы, кроме рабочих полей у `signature_canonical written` и `callee`/`top` у `value of` и `keyed`
(они зовут ещё 21-25 методов Walk). Лечить сначала группу сигнатур (mac-numbers 2ed720d96): в ней большая часть входов и самые тяжёлые методы.
Какой вход сколько из 584 методов тянет, не считал.

Уточнение mac-numbers по чтению (27 декабря): `canonical written` берёт кроме arena только `state\want_*` и `stepped` (аргументы одного перечисления
входов `state_container_cell_size_to_int\before`; дать перечислению свою запись, тогда остаются arena, `classify`, `formal declared`, а эти два из
обходчика); `shape`, `said`, `satisfied` берут только arena (`satisfied` отказывает через `state_rule_to_int`); настоящий контекст обхода нужен только
`value of`/`emitted`/`keyed` (`callee`, `top`) и `name_to_int_signature only` (`wanted`).
