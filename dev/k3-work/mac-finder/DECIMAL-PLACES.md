# Места ядра, где TYPE `decimal` разобран особо

Каталог по запросу mac-numbers (opus, 24 декабря: следующий системный TYPE — `bigint`). Цель: список мест, через которые должен пройти `bigint` так же, как `decimal`. Только чтение, код и тесты не менялись.

Снимок: HEAD `9cc89e888`, рабочая копия `lmx-dev/kernel-3/`, `tools/`, `seed/linux/`. Метод: поиск по тексту (`grep`) без каталога и без обхода вызовов. Строки-комментарии исключены. Исключены 59 строк про `is_decimal_digit` и `hexadecimal` (это цифры, а не TYPE).

## Что в ядре является «decimal»

Два разных понятия, которые легко спутать:

1. **TYPE `decimal`** — системный TYPE арены: 16 байт, выравнивание 8, непрозрачная ячейка. Корень `roots\decimal_class` (`types.lm2:405`), написание `decimal` (`types.lm2:389`, `435`, `526`), класс числа `decimal_class` (`types.lm2:1503`), проверка «это decimal» — `decimal_cell` (`types.lm2:1015`: класс числа равен `decimal_class`).
2. **Семейство записанного числа `written_decimal`** (`types.lm2:336–338`, `1473`): форма числа, записанного десятичными цифрами, как `{typeDecimal value}` (LMX_blog 2026-11-30). Это литерал, а не TYPE `decimal`; у него своя ячейка того же размера. Поэтому в `numbers.lm2` и `walk.lm2` условия `family = written_decimal` говорят о записи числа, а не о переменной типа `decimal`.

Строка 4 заголовка `numbers.lm2:8–12` связывает их: дробь `0.5` получает TYPE `decimal` как значение (см. также `numbers.lm2:141, 162`). Для `bigint` тот же заголовок в строках 8–9 говорит «выше 2^64 − 1 — bigint (не записывается)»: имя уже зарезервировано для целых сверх 64 бит.

Прочие метки и корни:

- `decimal_written` — 0 до встречи слова `decimal` в исходнике, потом класс (`layout.lm2:98`, `types.lm2:452`, `names.lm2:106`). Walk спрашивает о decimal только после этого (`walk.lm2:6316`, `13995`, `14038`, `14147`, `14164`, `14207`).
- `decimal_class` как корень ядра — `layout.lm2:95`.
- C-имя `LmxDecimal` — `layout.lm2:27` (поле `first`, `second`: `ulonglong`), в C — `seed/linux/lmx.c:289` (`struct LmxDecimal`), имя в печати — `l1_text.lm2:172–173`, `seed/linux/lmx.c:72487`.
- Ячейка 16 байт — `types.lm2:336`, `389`.

Библиотека: модуль `Decimal` в `lmx-dev/libraries/numbers/decimal.lm2` с `include: "<lmx_decquad.c>"`, группы `left_right_to_decimal` (add, compare, signs), `int_to_decimal`, `place_right_to_decimal`, `place_to_decimal`, `text_to_decimal`, `value_to_decimal`. Walk вызывает их через `library(state "Decimal" …)`, при отсутствии пакета — отказ «packages: numbers» (`walk.lm2:3528, 3550, 14012, 14068, 14077, 14153, 14171, 14214`). Пакет `numbers` читается из `recipe` (`tool.lm2:448–452`, `660`).

## Таблица A: места в ядре (146 строк)

Класс: **CELL** — проверка TYPE «decimal» (`decimal_cell`); **CLASS** — класс числа TYPE decimal (`decimal_class`) или его корень; **MARK** — метка `decimal_written`; **LIB** — вызов или отказ библиотеки `Decimal`; **ROW** — строка таблицы общих TYPE; **NAME** — написание `decimal`, C-имя `LmxDecimal`; **HELPER** — метод-помощник, читающий значение decimal; **MSG** — текст отказа или правила (без ветвления); **LIT** — семейство записанного числа `written_decimal` (НЕ TYPE decimal).

| файл:строка | метод | класс | что делает для decimal |
|---|---|---|---|
| `lmx-dev/kernel-3/kernel/admission.lm2:22` | `arena_type_literal_negate\record` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/admission.lm2:134` | `arena_type_written_number\record` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/admission.lm2:500` | `arena_value\number` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/builder.lm2:857` | `arena_square\extent` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/builder.lm2:914` | `arena_square_refusal\refusal` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/builder.lm2:1122` | `arena_type_written_number\record` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/common_table.lm2:58` | `build\authored` | ROW | a row of the table of common TYPEs: decimal with decimal gives decimal |
| `lmx-dev/kernel-3/kernel/common_table.lm2:59` | `build\authored` | ROW | a row of the table of common TYPEs: decimal with int gives decimal |
| `lmx-dev/kernel-3/kernel/common_table.lm2:60` | `build\authored` | ROW | a row of the table of common TYPEs: int with decimal gives decimal |
| `lmx-dev/kernel-3/kernel/fold.lm2:345` | `list_slot_value_to_int\known` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/fold.lm2:356` | `list_slot_value_to_int\known` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/fold.lm2:512` | `arena_value_to_ref_byte\real` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/graph_put.lm2:162` | `arena_held_index\type` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/graph_put.lm2:185` | `arena_held_index\type` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/graph_tool.lm2:147` | `arena_item\kind` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/graph_tool.lm2:165` | `arena_item\kind` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:61` | `rule\enum_value` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:541` | `L1EmitDecl\decimal_put` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:568` | `enum_value\write` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:584` | `enum_value\write` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:55` | `rule\literal_type` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:649` | `floating_number\write` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:732` | `digits\write` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:781` | `else\else` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/l1_text.lm2:172` | `ctype\of` | NAME | spelling of the TYPE `decimal` (name row, spelled set, or C spelling LmxDecimal) |
| `lmx-dev/kernel-3/kernel/l1_text.lm2:173` | `ctype\of` | NAME | spelling of the TYPE `decimal` (name row, spelled set, or C spelling LmxDecimal) |
| `lmx-dev/kernel-3/kernel/layout.lm2:27` | `layout\LmxDecimal` | NAME | spelling of the TYPE `decimal` (name row, spelled set, or C spelling LmxDecimal) |
| `lmx-dev/kernel-3/kernel/layout.lm2:64` | `layout\KernelRootFields` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/layout.lm2:95` | `layout\KernelRootFields` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/layout.lm2:98` | `layout\KernelRootFields` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/literal.lm2:305` | `arena_literal_text_count\integer` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/literal.lm2:349` | `else\else` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/literal.lm2:362` | `arena_literal_text_count\widest` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/literal.lm2:636` | `arena_to_int\descriptors` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/names.lm2:106` | `arena_bytes_count\intern` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/numbers.lm2:92` | `arena_text_count_to_ref_byte\automatic` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:117` | `automatic\else` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:141` | `arena_negative_magnitude_to_ref_byte\automatic` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:162` | `arena_family_negative_magnitude_exponent_to_ref_byte\exact` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:184` | `arena_record_to_int\exact` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:186` | `arena_record_to_int\exact` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:221` | `arena_record_buffer_count_to_int\name` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/numbers.lm2:248` | `arena_record_buffer_count_to_int\name` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/operations.lm2:204` | `arena_name_kind_use_left_right_answer_to_int\infix` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:207` | `arena_name_kind_use_left_right_answer_to_int\infix` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:208` | `arena_name_kind_use_left_right_answer_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:215` | `arena_name_kind_use_left_right_answer_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:221` | `arena_name_kind_use_left_right_answer_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:226` | `arena_name_kind_use_left_right_answer_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:229` | `arena_name_kind_use_left_right_answer_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:231` | `arena_name_kind_use_left_right_answer_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:232` | `arena_name_kind_use_left_right_answer_to_int\infix` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:306` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:311` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:312` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:315` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:316` | `arena_name_kind_use_left_right_answer_to_int\prefixed` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:352` | `arena_name_kind_use_left_right_answer_to_int\suffixed` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:356` | `arena_name_kind_use_left_right_answer_to_int\suffixed` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:357` | `arena_name_kind_use_left_right_answer_to_int\suffixed` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:373` | `arena_name_kind_use_left_right_answer_to_int\conditional` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/operations.lm2:374` | `arena_name_kind_use_left_right_answer_to_int\conditional` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:376` | `arena_name_kind_use_left_right_answer_to_int\conditional` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/operations.lm2:377` | `arena_name_kind_use_left_right_answer_to_int\conditional` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/printer.lm2:406` | `state_value\literal` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/printer.lm2:772` | `arena_value_name\matches` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:336` | `arena_to_int\system` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:337` | `arena_to_int\system` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:338` | `arena_to_int\system` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:342` | `arena_to_int\system` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:389` | `arena_to_int\system` | NAME | spelling of the TYPE `decimal` (name row, spelled set, or C spelling LmxDecimal) |
| `lmx-dev/kernel-3/kernel/types.lm2:405` | `arena_to_int\system` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/types.lm2:406` | `arena_to_int\system` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/types.lm2:435` | `arena_to_int\system` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/types.lm2:452` | `arena_to_int\system` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/types.lm2:526` | `spelling_at\of` | NAME | spelling of the TYPE `decimal` (name row, spelled set, or C spelling LmxDecimal) |
| `lmx-dev/kernel-3/kernel/types.lm2:1015` | `arena_type_to_int\decimal_cell` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/types.lm2:1018` | `arena_type_to_int\decimal_cell` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/types.lm2:1043` | `arena_record_to_ref_lmx\numeric` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:1085` | `arena_record_to_int\integer` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:1211` | `admitted\else` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:1473` | `arena_to_ref_lmx\written_decimal` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:1475` | `arena_to_ref_lmx\written_decimal` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:1503` | `arena_to_ref_lmx\decimal_class` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/types.lm2:1505` | `arena_to_ref_lmx\decimal_class` | CLASS | the numeric class of the TYPE decimal (`decimal_class`); set once in the roots |
| `lmx-dev/kernel-3/kernel/types.lm2:1539` | `arena_item_to_size_t\held` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/types.lm2:1864` | `canonical\intern` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/walk.lm2:3519` | `state_route_into_to_int\routed_into` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:3520` | `state_route_into_to_int\routed_into` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:3523` | `state_route_into_to_int\routed_into` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:3526` | `state_route_into_to_int\routed_into` | LIB | reads a written number into a decimal place, exactly (34 digits) |
| `lmx-dev/kernel-3/kernel/walk.lm2:3528` | `state_route_into_to_int\routed_into` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:3547` | `state_route_into_to_int\routed_into` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:3548` | `state_route_into_to_int\routed_into` | LIB | converts an int beside a decimal (common-TYPE row decimal with int) |
| `lmx-dev/kernel-3/kernel/walk.lm2:3550` | `state_route_into_to_int\routed_into` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:3554` | `state_route_into_to_int\routed_into` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:3686` | `state_into_value_text_to_int\opening` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:3687` | `state_into_value_text_to_int\opening` | LIB | reads a written number into a decimal place, exactly (34 digits) |
| `lmx-dev/kernel-3/kernel/walk.lm2:3707` | `state_into_value_text_to_int\opening` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:3708` | `state_into_value_text_to_int\opening` | LIB | converts an int beside a decimal (common-TYPE row decimal with int) |
| `lmx-dev/kernel-3/kernel/walk.lm2:4394` | `state_left_right_to_int\decide` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/walk.lm2:4396` | `state_left_right_to_int\decide` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/walk.lm2:5863` | `array_local\else` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:6069` | `state_slot_indent_text_to_int\statement_once` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:6071` | `state_slot_indent_text_to_int\statement_once` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:6316` | `else\else` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/walk.lm2:6333` | `else\else` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:6334` | `else\else` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:8498` | `state_slot_to_int\fold_number` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/walk.lm2:8501` | `state_slot_to_int\fold_number` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/walk.lm2:8511` | `state_slot_to_int\decimal_value` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:8532` | `state_slot_to_int\decimal_value` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:8593` | `state_slot_to_int\decimal_literal` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:8808` | `state_slot_out_to_int\literal` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |
| `lmx-dev/kernel-3/kernel/walk.lm2:9259` | `state_slot_out_to_int\converted` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:9260` | `state_slot_out_to_int\converted` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:9618` | `state_slot_out_to_int\conditional` | CELL | the TYPE is decimal: its numeric class is decimal_class (`Types\arena_type_to_int\decimal_cell`); the sign, conversion and assignment rules branch on it |
| `lmx-dev/kernel-3/kernel/walk.lm2:9620` | `state_slot_out_to_int\conditional` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:10118` | `state_auto_to_ref_lmx\spelling` | NAME | spelling of the TYPE `decimal` (name row, spelled set, or C spelling LmxDecimal) |
| `lmx-dev/kernel-3/kernel/walk.lm2:11868` | `else\else` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:11878` | `else\else` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:13995` | `state_slot_text_to_int\infix` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/walk.lm2:13996` | `state_slot_text_to_int\infix` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:13997` | `state_slot_text_to_int\infix` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:13999` | `state_slot_text_to_int\infix` | MSG | a refusal or rule text naming decimal (the wording only; no branch) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14008` | `state_slot_text_to_int\infix` | LIB | `x op= y` of a decimal place (walk passes the place address) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14009` | `state_slot_text_to_int\infix` | LIB | converts an int beside a decimal (common-TYPE row decimal with int) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14012` | `state_slot_text_to_int\infix` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:14038` | `state_slot_text_to_int\infix` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/walk.lm2:14039` | `state_slot_text_to_int\infix` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14040` | `state_slot_text_to_int\infix` | HELPER | a walk method or emitter that handles the decimal TYPE (helper, not a rule) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14045` | `state_slot_text_to_int\infix` | LIB | group `left_right_to_decimal`, word `add`: the Decimal library method of a binary sign (`library(state "Decimal" group word)`) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14065` | `state_slot_text_to_int\infix` | LIB | refusal: the method is not in the build (packages: numbers absent) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14068` | `state_slot_text_to_int\infix` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:14074` | `state_slot_text_to_int\infix` | LIB | converts an int beside a decimal (common-TYPE row decimal with int) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14077` | `state_slot_text_to_int\infix` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:14147` | `state_slot_text_to_int\prefix` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/walk.lm2:14150` | `state_slot_text_to_int\prefix` | LIB | unary sign of a decimal value (negate) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14153` | `state_slot_text_to_int\prefix` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:14164` | `state_slot_text_to_int\prefix` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/walk.lm2:14168` | `state_slot_text_to_int\prefix` | LIB | `++`/`--` of a decimal place (before and after forms) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14171` | `state_slot_text_to_int\prefix` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/walk.lm2:14207` | `state_slot_text_to_int\suffix` | MARK | `decimal_written` mark: 0 until the word decimal is met in the source, then the class; a walk asks only then |
| `lmx-dev/kernel-3/kernel/walk.lm2:14211` | `state_slot_text_to_int\suffix` | LIB | `++`/`--` of a decimal place (before and after forms) |
| `lmx-dev/kernel-3/kernel/walk.lm2:14214` | `state_slot_text_to_int\suffix` | LIB | refusal when the Decimal library method is not in the build |
| `lmx-dev/kernel-3/kernel/writer.lm2:1681` | `arena_value_name_to_int\digits` | LIT | the family of a WRITTEN number in decimal digits (`written_decimal`, LMX_blog 2026-11-30); a literal, not the TYPE decimal |

## Таблица B: вне ядра

| место | что там | что делает для decimal |
|---|---|---|
| `seed/linux/lmx.c:289` | `struct LmxDecimal` | C-структура ячейки, печатается из `layout.lm2:27` |
| `seed/linux/lmx.c:72487` | `return "LmxDecimal"` | имя в C для написания `decimal` |
| `lmx-dev/kernel-3/tests/` | 16 файлов `decimal_*.lm2` и `local_decimal.lm2` | проверки сложения, знаков, мест, отказов (`decimal_places`, `decimal_place_refused`, `decimal_written_refused`, `decimal_from_double_refused` и др.) |
| `tools/lmx_dev/acceptance_cases.tsv:384–388, 489–492, 498, 512, 535, 541–542` | приёмочные случаи | `decimal_local`, `decimal_input`, `decimal_result`, `decimal_add`, `decimal_sum`, `decimal_signs`, `decimal_ops`, `decimal_values`, `decimal_compare`, `decimal_beside_int`, `local_decimal`, `decimal_places`, `decimal_place_refused` |
| `lmx-dev/libraries/numbers/tests/` | `decimal_ops.lm2`, `decimal_values.lm2`, `decimal_compare.lm2` | проверки библиотеки |
| `tools/lmx_dev/acceptance_by_tool_wsl.sh:97` | `-I$LMX_LIBRARIES/decnumber` | путь заголовков decNumber для сборки |
| `tools/lmx_dev/target_row.sh:24–32` | `sources:` строк библиотек | подключение `decnumber/decQuad.c` |
| `tools/k3_work.sh:27` | `third_party/lmx_c99_compact/vendor/decnumber` | каталог decNumber в рабочем наборе |
| `lmx-dev/kernel-3/kernel/common_table.lm2:58–60` | три строки общих TYPE | decimal с decimal, decimal с int, int с decimal — все дают decimal |
| `lmx-dev/kernel-3/kernel/conversion_table.lm2:3` | комментарий | строки с decimal не записываются в таблице преобразований; decimal проходит через общую таблицу |

## Для bigint: что уже названо

- `walk.lm2:10118` — список слов `decimal`, `real`, `bigint`: группа с таким именем TYPE не берётся как метод группы (`return: 0`). Bigint там уже стоит.
- `walk.lm2:11876` — комментарий «decimal, real and bigint have a name and no C TYPE».
- `numbers.lm2:8–9` — bigint как «не записывается» для целых сверх 2^64 − 1.
- `conversion_table.lm2:3` — bigint не записан в таблице, пара записывается один раз.
- `tests/numbers_pairs.lm2` и `tests/fold_random_gen.lm2` упоминают bigint.

Что в таблице A придётся повторить для bigint (предложение, не проверено на коде): проверку рядом с `decimal_cell`, класс рядом с `decimal_class`, метку рядом с `decimal_written` (в тексте ядра её сейчас нет), вызовы библиотеки `Bigint` и отказ при отсутствии пакета. Записанное целое сверх 64 бит сейчас не записывается (`numbers.lm2:8–9`); как его записывать, решает `numbers.lm2`, отдельно от TYPE.

## Ограничения

- Поиск текстовый: он находит имена, но не разбирает вызовы. Вызов через относительный путь внутри группы (например `text\add`) этим поиском не виден.
- Метод указан по ближайшему заголовку с отступом; для вложенных групп берётся последние два уровня.
- Описание «что делает» — по строке и методу; тела условий не разбирались целиком.
- Тест `tests/refused_eq.lm2` и весь `lmx-dev/libraries/numbers/` не разбирались построчно, кроме `decimal.lm2`.
