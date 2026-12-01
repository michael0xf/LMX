# Расписка Haiku: прогон классов A и сужение root_path_read_unit (SONNET-HAIKU-TESTMIG-20261129-20)

Разбор: `check_texts.py` по batches/01, 02, 06, p3, r1 — parsed 58 of 58 (журнал build2/test_migration/check-18/check.tsv).

## Прогон классов A (run_texts.py, интерпретатор)

- Прошли (-20): os_twins/sub_call_unit, os_twins/hidden_input_unit, os_twins/recursion_unit, suite/entry_large (1011),
  suite/entry_negative (-12).
- Разбор да, исполнение не подтверждено: остальные 14 текстов класса A. Ответы интерпретатора: root_path_read_unit 5,
  bit_values 4, прочие 3 или 4. Прежние тексты тоже дают 3, 5, 8, поэтому причину для os:, C-дверей и битовых операций
  этим не отделить; native не проверен.

## Сужение root_path_read_unit (ожидание 7)

Файлы: dev/test_migration/haiku/rework/run/ (префиксы rpr, va, vb, vc, vd, vs, t).

| вариант | результат | ожидание |
| --- | --- | --- |
| текст как есть (`State: state`) | 5 | 7 |
| то же с `@State: state` (rpr_at_state) | 5 | 7 |
| `int: s State\last` без вызова (va_init) | 0 | 0 |
| `State\last := 6`, чтение (vd_direct) | 6 | 6 |
| `os_mix(3)` с одним формалом, возврат a (vb1) | 3 | 3 |
| то же, возврат a * 2 (vb2); локаль `last := a * 2` (vb5) | 6 | 6 |
| `os_mix(3, 4)`, формалы int (t1) | 7 | 7 |
| `os_mix(3, State\last)`, формал int (t3) | 3 | 3 |
| `os_mix(3, State)`, возврат a (vs1) | 5 | 3 |
| `os_mix(3, State)`, формал `@State: state`, возврат a + 4 (t4) | 5 | 7 |
| `os_mix(3, State)`, формал `State: state`, возврат a + 4 (t5) | 5 | 7 |

Причина 5: голое имя Structure `State`, переданное аргументом. Поле `State\last` и числа передаются, сама Structure — нет.
Тело метода, запись `state\last := last` и локаль не участвуют. Журнал прогона диагностики не содержит (код выхода 5).

Карточка root_path_read_unit: класс A, разбор да, исполнение не подтверждено (причина 5: имя Structure как actual).
Вопрос Соннету: какой формой передавать экземпляр Structure аргументом (объявленной ссылкой или записью), либо класс B.
