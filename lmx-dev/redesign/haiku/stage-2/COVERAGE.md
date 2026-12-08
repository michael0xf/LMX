# Этап 2: покрытие приёмки и требований прежнего плана

Задача Опуса: сопоставить пункты «Приёмка» этапа 2 и требования прежнего плана, на которые ссылается текст этапа,
с существующими проверками или с тем, что ещё нужно написать. Источники: [work_plan.md, «Этап 2»](../../../../work_plan.md)
(пункт 2 исправлен в `69ffa6f47`; опечатка табуляции — в `4f51b4171`); шаги P0-SCOPE — [STEPS.md](../../sonnet/parser-port/STEPS.md),
раздел 1; сравнение с набором автора — [author-set](../parser-port/author-set/README.md) (правило Соннета от 7 декабря,
коммит `03ae63a0f`). Решения Опуса от 7 декабря по записям 182, 184 и 3, 4, 9, 10 учтены в `expectations.json`.

Легенда статусов: **есть** — проверка существует и совпадает с ожиданием; **частично** — часть случаев совпадает,
остальные расходятся по записанной причине; **написать** — проверки нет; **открыто** — решение за автором или
владельцем шага.

Ссылки: `rec N` — номер записи в `tests/parser/current/expectations.json` (как в `index.tsv`); `line L` — строка
ключа `"path"` этой записи в том же файле (после правки 7 декабря); исходник — `tests/parser/current/<имя>.lmx`.

## 1. Пункты приёмки

| № | Пункт | Проверки (файл, строки, записи) | Шаг P0-SCOPE | Статус |
|---|---|---|---|---|
| 1 | Набор разбора автора: у каждого случая ожидание выведено из грамматики | `tests/parser/current/expectations.json`, 562 записи. Сравнение: 370 совпало, 107 отказов обоих, 23 расхождения с причиной, 3 V (прежний P0 отказывает там, где ожидание принимает: `blank_16_level_jump_without_blank` rec 157, line 945; `value_return_two_level_drop` rec 182, line 1095; `value_return_two_level_while` rec 184, line 1108), 54 записи не-P0 (PARTS, WAIT, GRAPH, MIX), 5 вне набора. Вывод из грамматики с якорями строк у записей 3, 4, 9, 10: `empty_vertical_comment` rec 3, line 21; `empty_vertical_nested` rec 4, line 27; `compact_no_arguments` rec 9, line 57; `standalone_fence` rec 10, line 63 | 1–6 (набор проверяет все шаги) | **открыто**: 23 расхождения с причиной и запятая (rec 560) — за владельцами; V (3) — шаг 3 прежний P0 не соответствует порядку от 6 декабря |
| 2 | Граф хранит всё написанное по смыслу (каждый Frame и группу); способы записи не оставляют своей записи; `sys\toLmx` печатает стандартное оформление; конечные объявления примитивов — записи `{type value}`, остальное — Structure; имена — в таблицу; построитель проверяет только грамматику | Эталон есть: `lmx-dev/redesign/haiku/parser-port/author-set/reference.txt` (610 деревьев). Проверка построения: `parser_output` написана (`tests/parser_output.lm2`, `ParserOutputCheck\run`, b9d8463ec) — дамп построенного графа против `tests/parser-output-reference.txt`; прогон — в VERIFICATION. Записи форм (`f(a)` и `f: a`, отступы и ограды) — **написать**. Таблица имён: `lmx-dev/kernel-draft/tests/names.lm2:2–4` (NamesCheck) и `tests/graph_tables.lm2:1–3` (GraphTablesCheck) проверяют таблицы и слоты, не построитель | 2 (граф, имена, записи); 6 (печать) | **написана** (b9d8463ec); записи форм — **написать**; прогон — в VERIFICATION |
| 3 | `sys\toLmx` и `sys\fromLmx` согласованы: печать и повторное чтение дают равный граф | Проверки нет: **написать** (круг «печать — чтение — равный граф» на всех принятых входах, STEPS, шаг 6). Есть только пробы: `lmx-dev/redesign/haiku/operators-inventory/probes/26-sys-toLmx.lm2`, `27-sys-fromLmx.lm2`, не проверки | 6 | **написать** |
| 4 | `if/else/return` одного уровня — соседи; `end` — обычные данные; многоуровневый dedent без дополнительных маркеров | Соседи и обычные узлы: 57 записей по именам (`return|end|until|closed_by|closes`): 53 совпало, 3 отказа обоих, 1 расхождение R — `empty_end_other_target` (rec 40, line 243): прежний P0 даёт роль trailer. Многоуровневый спуск, совпало: `parenthesis_end_closes_nested_block` (rec 44, line 267), `parenthesis_end_closes_two_blocks` (rec 45, line 273), `value_return_closes_nested_named` (rec 179, line 1077), `value_return_two_level_drop_with_cutter` (rec 183, line 1102). Без ограничителя: `value_return_two_level_drop` (rec 182, line 1095) и `value_return_two_level_while` (rec 184, line 1108) — приняты по порядку от 6 декабря; прежний P0 их отказывает (V) | 3 (уровни, ответы `end`/`return`) | **частично**: R (rec 40) и V (rec 182, 184) — расхождения прежнего P0 с порядком от 6 декабря |

## 2. Требования прежнего плана, на которые ссылается этап

Группировка записей по исходникам (`index.tsv` и имена случаев). Шаги — по STEPS.md, раздел 1.

| Требование (ссылка этапа) | Случаи в наборе (rec, line) | Статус | Шаг |
|---|---|---|---|
| Строки и ограничители ([triple-quotes-parser-first-20261204](../../../../work_plan.md#triple-quotes-parser-first-20261204)) | `quotes_*` и `string_mark_*`: 59 записей по именам — 47 совпало (например `quotes_n3` rec 532 line 3428, `quotes_raw_n80` rec 553 line 3554, `quotes_block_n80` rec 550 line 3536, `string_mark_triple` rec 114 line 687), 7 отказов обоих (`quotes_81_double_refused` rec 538 line 3464, `quotes_unclosed_n80_refused` rec 542 line 3488, `quotes_dash_81_refused` rec 555 line 3566 и др.), 3 не P0, 2 вне набора. Лексер: `lmx-dev/kernel-draft/tests/lexer.lm2:7–9` (LexerCheck) | 1, 3 | **есть** |
| Одна форма `cast` ([cast-form-bugfix-20261204](../../../../work_plan.md#cast-form-bugfix-20261204)) | `t236_*`: 15 записей — 11 совпало (`t236_q01_c_call` rec 250 line 1509, `t236_d04_primitive_head` rec 248 line 1495 и др.); 3 расхождения B — голый `@`: `t236_c04_cast_bare` (rec 247, line 1488), `t236_i03_sizeof_bare` (rec 259, line 1565), `t236_i04_const_bare` (rec 260, line 1572); 1 отказ обоих — `t236_q09_string_postfix` (rec 256, line 1545) | 4 (головы) | **частично**; 3 записи открыты |
| Префиксные типы ([prefix-types-20261126](../../../../work_plan.md#prefix-types-20261126)) | `prefix_type_*`: 13 записей — 9 совпало (`prefix_type_exact_heads` rec 284 line 1730, `prefix_type_reference_arrays` rec 293 line 1795 и др.); 2 понижения P — `prefix_type_pointer_lowering` (rec 286, line 1744), `prefix_type_literal_count_lowering` (rec 294, line 1802); 1 B+P — `prefix_type_pointer_cast` (rec 289, line 1766); 1 A — `prefix_type_and_index_roles` (rec 295, line 1810) | 4 (+ вопрос `lower_types`) | **частично**: 3 записи зависят от `lower_types` (STEPS §3, вопрос 4, открыт у Опуса), 1 — `:=` |
| Байты имени ([identifier-bytes-priority-20261128](../../../../work_plan.md#identifier-bytes-priority-20261128)) | Исходники с обратными кавычками: 23 записи — 19 совпало (например `foreign_alone`, где голова `` `py.abs` `` сохранена), 2 отказа обоих, 2 вне набора. Внутренние пары: `parts_tokens.lmx`, `d: `a``b``, записи rec 429 и 430 — совпало | 1 (токены), 4 (головы) | **есть** |
| Квадратный подпарсер ([square-bracket-receiver-20261128](../../../../work_plan.md#square-bracket-receiver-20261128)) | Записи с `square|bracket|group` в имени: 105 — 66 совпало (например `t237_a07_flags_square_group`), 29 отказов обоих, 8 не P0, 2 расхождения `:=` в группах: `assign_kept_in_group` (rec 406, line 2551), `assign_kept_index_group_assign` (rec 414, line 2607). Сам подпарсер (владельцы `]`) — кодовый признак, отдельной записи в наборе нет | 4 | **есть** для форм; **написать** проверку структуры подпарсера |
| Документ Mix, M12 ([m12](../../../../work_plan.md#m12)) | Записи Mix (23): 14 совпало (например `depth_kept_mix_plain` rec 391, line 2446, `blank_10_mix_two_blocks` rec 149, line 897), 1 отказ обоих, 7 не P0 (режим MIX и GRAPH — отдельные выходы), 1 вне набора. Координата: символ вне BMP считается одним символом; в наборе не-BMP есть только в `string_mark_non_bmp_character.lmx` (rec 125, line 753) — марка в строке, не якорь Mix. Дерево рядом с документом и его ссылки в P0-режиме не проверяются | 5 | **частично**; координата Mix — **написать** |
| P0 не раскрывает единственную Structure, M8 ([m8](../../../../work_plan.md#m8)) | 8 записей: 6 совпало (`empty_parenthesized_argument` rec 1 line 9, `paren_sole_unwraps` rec 24 line 147, `mark_sole_structure_read_once` rec 95 line 573, `blank_05_single_newline_continues` rec 137 line 825 и др.), 2 отказа обоих. Семантика `length(Code)` = 1 без запуска `touch` — этап 4, не разбор | 4 | **есть** на уровне разбора |
| Применяемое уточнение о parser и семантическом завершении ([parser-semantic-closure-20261206](../../../../work_plan.md#parser-semantic-closure-20261206)) | Те же случаи, что в пункте 4 приёмки; расхождения: R (rec 40), V (rec 157, 182, 184) | 3 | **есть**; четыре расхождения с причиной (одно R, три V) |

## 3. Вопросы и несоответствия

1. **Опечатка в тексте приёмки, пункт 2** (`sys	oLmx`, табуляция вместо `\t`). Исправлено Опусом: `work_plan.md`
   (`4f51b4171`) и журнал правок (`be73464bd`).
2. **Двухуровневый спуск без ограничителя.** Решено Опусом по порядку автора от 6 декабря (`AGENTS.md`, строка 9;
   [work_plan](../../../../work_plan.md#parser-semantic-closure-20261206), строка 208): «Indentation completes any number
   of levels in DATA and CODE; explicit closing markers are optional everywhere.» Записи 182 и 184 приняты. Ожидание 182 —
   дерево записи 183, её ограда поля не даёт; ожидание 184 — дерево прежнего P0 того же источника с оградой перед
   `return: 1`. Старое ожидание (exit 1, диагностика `13@6:5`, правило варианта D, пример 087) сохранено в `history`
   тех же записей. Прежний P0 эти две записи отказывает (V), поэтому они стоят в списке расхождений и ждут шага 3.
3. **Записи без `authority`** (rec 3, 4, 9, 10). Решено Опусом: вывод из грамматики, деревья не менялись. Якоря
   `html/LMX_grammar.en.md`: строка 317 (#empty-colon, раздел 2.2) — пустой `f:` и пустое вертикальное тело — тот же
   пустой Frame, что `f()`; строка 310 (раздел 2.2) — `f()` | No fields; строка 533 (раздел 2.7) — комментарии остаются в
   сохранённом графе для печати исходника; поле `#` существует в графе и принадлежит телу, где стоит (`PORT.md`,
   строки 92–95 и 122–124; решение Опуса от 7 декабря), сравнение дампа поля `#` пропускает (STEP2-PLAN §5, строка 78);
   строка 441 (раздел 2.6) — ограда `---` завершает открытый хвост;
   строка 450 (раздел 2.6.1) — маркер уровня открывает анонимную Structure только при детях на K + 1; строка 452 —
   ограда может сопровождаться комментарием `#`; строка 1445 (раздел 8.2) — `SourceFile ::= RootBlock`.
4. **Известные расхождения** (решения за владельцами): `:=` (15 записей, ожидание автора действует по ответу
   Соннета), голый `@` (4), `lower_types` (3), роль trailer (R, rec 40), V (rec 157, 182, 184; прежний P0 отказывает
   там, где порядок от 6 декабря принимает), запятая (rec 560, за автором).

## 4. Что написать (шаг, владелец, готовые данные)

- `parser_output` (шаг 2): написана в b9d8463ec (`tests/parser_output.lm2`), дамп против `tests/parser-output-reference.txt`; прогон — в VERIFICATION.
- `parser_stream` (шаг 3): написана в ecd52b297 (`tests/parser_stream.lm2`), эталон `tests/parser-stream-reference.txt`, образцы пишет `lmx-dev/redesign/sonnet/parser-port/parser_stream_samples.py`; прогон — в VERIFICATION. Длинный вход — `tests/parser-stream-long.txt`.
- Правило записи (admission, `0fcc88cb3`): строка для указателя и литерал массива — записи, литерал — запись только как точное значение своего TYPE; прогон — в VERIFICATION.
- Запись форм: равенство графа для `f(a)` и `f: a`, отступов и ограды (шаг 2 и 6).
- Круг `sys\toLmx` — `sys\fromLmx` на принятых входах (шаг 6): проверки нет, пробы есть только в инвентаре.
- Координата Mix по символам с не-BMP (шаг 5): проверки нет.
- Структура подпарсера квадратных форм (шаг 4): записи есть, проверки владельцев `]` нет.
- Шаг 3: dedent без ограничителя (rec 182, 184): прежний P0 отказывает; новый разбор должен принять по порядку от 6 декабря.
- Не в этапе 2: семантика M8 (`length(Code)` = 1, без запуска `touch`) — этап 4.
