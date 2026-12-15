# Расписка Haiku: -56 (SONNET-HAIKU-TESTMIG-20261129-56)

(1) Ожидаемый код — третье число pin из graph-full-*.tsv.
- physical_reference_int_refused (g3): pin 4, ответ перевода 4, дамп = .expected (before 1, after 0, calls 0). Класс B: контроль не найден. Варианты Bad с @int: p 99 дают 3, с @int: q @Bad\p дают 4; удаление @A: s не меняет 4; удаление @int: p в Types даёт 3. Контроль (C) не построен.
- physical_reference_structure_refused (g3): pin 4, ответ перевода 3, дамп = .expected (before 1, after 0, touches 1, p_checked 1, s 99). Класс B.

(2) Перегрузка по сигнатуре под одним именем снята (правило 29). Тесты, назначение которых выбор между такими объявлениями, — история (класс D). Черновики удалены, рабочие варианты оставлены в d55 и d54:
- select_required_hidden (g7): D. Прежний тест: f(5) выбирает первое из двух f; в f2_case выбора нет.
- select_named_whole (g6): D.
- select_nested_carried (g6): D.
- select_nested_inner_ambiguous (g6): D.
- select_opened_value_field (g6): D.
- select_w_e_two_decls (g7): D.

Итоговые числа по партиям, которые изменились: g3 A 2, B 17, C 1; g6 A 8, B 3, C 5 (D 4); g7 A 5, B 11, C 2 (D 2). Расписки g3, g6, g7 пересобраны.
