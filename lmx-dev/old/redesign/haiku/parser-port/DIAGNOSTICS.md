# Диагностики замороженного `p0_parser` (таблица для шагов 2–4)

Таблица собрана по замороженному `p0_parser` (`dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2`, sha256 `7a17e118…`, 8913 строк) и по записям `tests/parser/current/expectations.json`. Парсер не менялся. Группа, шаг и метка каждого определения — из [definitions.tsv](definitions.tsv) (коммит `34dccb275`).

Машинные таблицы:

- [diagnostics-calls.tsv](diagnostics-calls.tsv) — 124 строки: 123 вызова `lm_p0_set_diagnostic` и одно копирование (`kind` = `copy`).
- [diagnostics-codes.tsv](diagnostics-codes.tsv) — по коду: вызовов, определений, сообщений, записей, статус.
- [diagnostics-expectations.tsv](diagnostics-expectations.tsv) — 129 записей с полем `diagnostic`.

## Сводка

- Вызовов сеттера 123, копирований 1, определений, задающих диагностику, 64.
- Кодов, которые задаются в исходнике: 25. Кодов, которые ожидает хотя бы одна запись: 13; все 13 задаются в исходнике. Задаются, но ни одной записью не ожидаются, 12 кодов: 1, 8, 10, 11, 12, 20, 21, 27, 29, 30, 31, 34. Ожидаются, но не задаются: нет.
- Записей с полем `diagnostic`: 129. С `exit 1` — 110: обычный прогон, поле `diagnostic` и больше ничего. С `exit 0` — 19: ключ `parts` (значения: `lines` 6, `each:bytes` 5, `chunk` 4, `bytes` 1, три варианта `each:offsets:…`) и поле `stdout_exact`; по кодам 5 (6 записей), 6 (7), 19 (3), 22 (2), 24 (1).
- Путей с двумя и тремя записями: 10, см. «Повторы путей».
- Записей вне `tests/parser/current/` (импорт, `tests/parser/imported/`): 1, из них exit 1: 1, exit 0: 0.

## Как читать

- Сеттер `lm_p0_set_diagnostic` (строки 1077–1087) записывает диагностику, только если кода ещё нет: при `document\diagnostic\code != 0` он выходит. Какой вызов сработает первым, из текста не видно; таблица даёт все места.
- Поле ожидания `diagnostic` имеет вид `КОД@СТРОКА:КОЛОНКА`. Позиция из ожидания не сверена с позицией вызова: прогона нет.
- У записей нет поля имени; имя — имя файла без расширения. Запись идентифицируется номером `record` (позиция в `expectations.json`, с нуля).

## Коды

| код | статус | вызовов | определений | сообщений | записей | из них exit 0 |
|---|---|---|---|---|---|---|
| 1 | задаётся, ни одной записью не ожидается | 50 | 28 | 36 | 0 | 0 |
| 4 | задаётся и ожидается | 4 | 4 | 4 | 3 | 0 |
| 5 | задаётся и ожидается | 3 | 3 | 2 | 14 | 6 |
| 6 | задаётся и ожидается | 17 | 7 | 16 | 61 | 7 |
| 8 | задаётся, ни одной записью не ожидается | 6 | 5 | 2 | 0 | 0 |
| 10 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 11 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 12 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 13 | задаётся и ожидается | 11 | 7 | 8 | 6 | 0 |
| 17 | задаётся и ожидается | 2 | 2 | 1 | 1 | 0 |
| 18 | задаётся и ожидается | 2 | 2 | 2 | 1 | 0 |
| 19 | задаётся и ожидается | 1 | 1 | 1 | 3 | 3 |
| 20 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 21 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 22 | задаётся и ожидается | 1 | 1 | 1 | 2 | 2 |
| 23 | задаётся и ожидается | 4 | 3 | 3 | 2 | 0 |
| 24 | задаётся и ожидается | 1 | 1 | 1 | 1 | 1 |
| 25 | задаётся и ожидается | 1 | 1 | 1 | 1 | 0 |
| 26 | задаётся и ожидается | 1 | 1 | 1 | 1 | 0 |
| 27 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 29 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 30 | задаётся, ни одной записью не ожидается | 2 | 2 | 1 | 0 | 0 |
| 31 | задаётся, ни одной записью не ожидается | 1 | 1 | 1 | 0 | 0 |
| 33 | задаётся и ожидается | 6 | 2 | 3 | 33 | 0 |
| 34 | задаётся, ни одной записью не ожидается | 3 | 2 | 3 | 0 | 0 |

## Записи по кодам

Сообщения даны дословно, как в исходнике; в скобках — вызовы (`D`-номер из `diagnostics-calls.tsv`) и строка.

### Код 1 — задаётся, ни одной записью не ожидается

Сообщения:

- `out of memory while storing indentation levels` (D001, строка 125)
- `out of memory while creating indentation stack` (D002, строка 151; D057, строка 4473; D058, строка 4529; D059, строка 4580; D060, строка 4669; D061, строка 4725; D062, строка 4890; D063, строка 4940; D070, строка 5254)
- `out of memory while copying indentation levels` (D003, строка 178; D004, строка 191)
- `out of memory while registering parser lazy text edge` (D007, строка 1006)
- `out of memory while allocating parser text` (D008, строка 1017)
- `out of memory while allocating parser structure` (D009, строка 1039)
- `out of memory while allocating parser frame` (D010, строка 1049)
- `out of memory while allocating parser trailer` (D011, строка 1065)
- `out of memory while allocating parser node` (D021, строка 2138)
- `out of memory while allocating parser node span` (D022, строка 2142)
- `out of memory while allocating parser node payload` (D023, строка 2146)
- `out of memory while allocating parser field` (D024, строка 2198; D117, строка 8273)
- `out of memory while promoting the lazy text edges of a nested document` (D026, строка 2413)
- `out of memory while moving the tree of a nested document into the parser arena` (D027, строка 2417)
- `a nested document lies outside the source of its document` (D028, строка 2447)
- `out of memory while creating a nested document` (D029, строка 2452)
- `out of memory while creating the owners of a nested document` (D030, строка 2457)
- `a nested document failed without a diagnostic` (D031, строка 2482)
- `out of memory while reading the marks of a string` (D032, строка 2665; D033, строка 2678)
- `out of memory while creating parser field stack` (D052, строка 4181)
- `out of memory while growing parser field stack` (D053, строка 4200; D054, строка 4226)
- `out of memory while creating block string event` (D055, строка 4364)
- `internal parser field stack continuation error` (D069, строка 5242)
- `out of memory while growing parser stack` (D073, строка 5336; D074, строка 5340; D075, строка 5345)
- `out of memory while storing pending delimiter` (D076, строка 5497)
- `out of memory while storing pending MIX marks` (D077, строка 5550)
- `out of memory while flushing pending MIX event` (D089, строка 6058)
- `out of memory while creating disabled block state` (D098, строка 6512)
- `out of memory while creating disabled block event` (D099, строка 6519)
- `out of memory while creating the stream state` (D100, строка 6649)
- `out of memory while creating the scan records of the stream state` (D101, строка 6657)
- `out of memory while creating pending stream state` (D102, строка 6683)
- `out of memory while creating stream event` (D103, строка 6698)
- `out of memory while creating the measurement of a disabled block` (D104, строка 6791)
- `out of memory while creating leading MIX event` (D108, строка 7092)
- `out of memory while promoting parser lazy text edges` (D116, строка 7811)

Записи, которые ожидают код:

- нет

### Код 4 — задаётся и ожидается

Сообщения:

- `unterminated C character literal` (D034, строка 2821)
- `unterminated C prefixed literal` (D035, строка 2835)
- `unterminated python-like string literal` (D041, строка 3514)
- `unterminated quoted token` (D044, строка 3568)

Записи, которые ожидают код:

- `quotes_unclosed_double_refused` — `tests/parser/current/quotes_unclosed_double_refused.lmx`, exit 1, ожидание `4@1:4`, record 540
- `quotes_unclosed_n80_refused` — `tests/parser/current/quotes_unclosed_n80_refused.lmx`, exit 1, ожидание `4@1:4`, record 542
- `quotes_unclosed_single_refused` — `tests/parser/current/quotes_unclosed_single_refused.lmx`, exit 1, ожидание `4@1:4`, record 541

### Код 5 — задаётся и ожидается

Сообщения:

- `unclosed parenthesized form` (D046, строка 3633; D068, строка 5191)
- `unclosed index bracket form` (D047, строка 3696)

Записи, которые ожидают код:

- `blank_09a_blank_with_open_paren_refused` — `tests/parser/current/blank_09a_blank_with_open_paren_refused.lmx`, exit 1, ожидание `5@2:1`, record 147
- `blank_09b_blank_with_open_bracket_refused` — `tests/parser/current/blank_09b_blank_with_open_bracket_refused.lmx`, exit 1, ожидание `5@2:1`, record 148
- `call_line_comment_swallows_close_refused` — `tests/parser/current/call_line_comment_swallows_close_refused.lmx`, exit 1, ожидание `5@1:5`, record 307
- `call_line_inner_unclosed_bracket_refused` — `tests/parser/current/call_line_inner_unclosed_bracket_refused.lmx`, exit 1, ожидание `5@1:8`, record 325
- `call_line_unclosed_refused` — `tests/parser/current/call_line_unclosed_refused.lmx`, exit 1, ожидание `5@1:5`, record 306
- `depth_line_unclosed_kept` — `tests/parser/current/depth_line_unclosed_kept.lmx`, exit 1, ожидание `5@1:7`, record 424
- `graph_refused_unclosed` — `tests/parser/current/graph_refused_unclosed.lmx`, exit 1, ожидание `5@2:5`, record 556
- `group_line_in_index_unclosed_refused` — `tests/parser/current/group_line_in_index_unclosed_refused.lmx`, exit 1, ожидание `5@1:5`, record 331
- `parts_split_dotted_prefix` — `tests/parser/current/parts_split_dotted_prefix.lmx`, exit 0, ожидание `5@2:1`, record 440
- `parts_split_dotted_prefix` — `tests/parser/current/parts_split_dotted_prefix.lmx`, exit 0, ожидание `5@2:1`, record 441
- `parts_split_dotted_prefix` — `tests/parser/current/parts_split_dotted_prefix.lmx`, exit 0, ожидание `5@2:1`, record 451
- `parts_unclosed_paren` — `tests/parser/current/parts_unclosed_paren.lmx`, exit 0, ожидание `5@2:12`, record 438
- `parts_unclosed_paren` — `tests/parser/current/parts_unclosed_paren.lmx`, exit 0, ожидание `5@2:12`, record 439
- `parts_unclosed_paren` — `tests/parser/current/parts_unclosed_paren.lmx`, exit 0, ожидание `5@2:12`, record 450

### Код 6 — задаётся и ожидается

Статус 8 декабря (Opus): парсер отказывает только там, что не может прочитать грамматика данных (незакрытая скобка или литерал, неверная запись литерала). Смысл знаков после точки, точечных слов, голых дверей `c.`/`py.` и условной формы — семантика времени компиляции; модификатор `.(E)` парсер не отказывает (грамматика 5.6). Записи, переведённые в деревья (exit 0), помечены ниже как «отказ при компиляции». Записи 358–359 (`1.2.foo`, `0x1p2.foo`) — деревья по решению Опуса: число — грамматика данных, точка после него — атом; `0x1p2` печатается как `4.`.

Сообщения:

- `surface head without a name after its prefix` (D036, строка 2882) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит; записи 455–468 (прогон прежнего P0, 8 Dec: пустые формы c./py.; дубликаты 474–480 не были отказами)
- `a third slice separator in an index` (D037, строка 3090) — 8 декабря (Opus): смысл среза (третий разделитель) — семантика времени компиляции; парсер его не выносит (запись 275 переведена в дерево по правилу квадратной скобки)
- `unexpected dot before a designator; write .(expression)op for depth` (D049, строка 3925) — 8 декабря: отказ при компиляции; парсер его не выносит (записи 341–349 переведены в деревья)
- `depth decorator without an operation designator` (D050, строка 3979) — 8 декабря: отказ при компиляции; парсер его не выносит; решение Опуса: отказ при компиляции остаётся (парсер `.(E)` не отказывает, грамматика 5.6)
- `conditional question without its colon before the separator` (D056, строка 4421) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `unexpected character in field list` (D066, строка 5039) — 8 декабря (Opus): грамматика данных не может прочитать символ; отказ парсера остаётся
- `empty conditional else-arm` (D109, строка 7541; D112, строка 7558) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `conditional question without a condition` (D110, строка 7546) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `empty conditional then-arm` (D111, строка 7554) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `empty conditional else-arm before a separator` (D113, строка 7562) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `conditional colon without an else arm` (D114, строка 7574) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `conditional question without its colon` (D115, строка 7578) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `slice separator requires its expression projection` (D121, строка 8511) — 8 декабря (Opus): смысл (проекция среза) — семантика времени компиляции; парсер его не выносит
- `conditional operator requires its expression projection` (D122, строка 8516) — 8 декабря: отказ переходит в семантику времени компиляции; парсер его не выносит
- `bare := requires its Expression projection` (D123, строка 8526) — 8 декабря (Opus): смысл (проекция `:=`) — семантика времени компиляции; парсер его не выносит
- `operand depth requires its expression projection` (D124, строка 8533) — 8 декабря (Opus): смысл (глубина операнда) — семантика времени компиляции; парсер его не выносит, модификатор `.(E)` не отказывается (грамматика 5.6)

Записи, которые ожидают код:

- `assign_colon_space_equal_refused` — `tests/parser/current/assign_colon_space_equal_refused.lmx`, exit 1, ожидание `6@1:9`, record 415
- `conditional_missing_colon` — `tests/parser/current/conditional_missing_colon.lmx`, exit 0, ожидание: дерево, record 270 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `conditional_missing_else` — `tests/parser/current/conditional_missing_else.lmx`, exit 0, ожидание: дерево, record 272 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `conditional_missing_then` — `tests/parser/current/conditional_missing_then.lmx`, exit 0, ожидание: дерево, record 271 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_dotted_head_refused` — `tests/parser/current/depth_dotted_head_refused.lmx`, exit 0, ожидание: дерево, record 364 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_call_head_refused` — `tests/parser/current/depth_joined_call_head_refused.lmx`, exit 0, ожидание: дерево, record 357 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_call_refused` — `tests/parser/current/depth_joined_call_refused.lmx`, exit 0, ожидание: дерево, record 355 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_double_colon_refused` — `tests/parser/current/depth_joined_double_colon_refused.lmx`, exit 0, ожидание: дерево, record 353 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_group_refused` — `tests/parser/current/depth_joined_group_refused.lmx`, exit 0, ожидание: дерево, record 354 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_hex_tail_refused` — `tests/parser/current/depth_joined_hex_tail_refused.lmx`, exit 0, ожидание: дерево, record 359 — 8 декабря: отказ снят (Opus)
- `depth_joined_index_refused` — `tests/parser/current/depth_joined_index_refused.lmx`, exit 0, ожидание: дерево, record 356 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_left_space_refused` — `tests/parser/current/depth_joined_left_space_refused.lmx`, exit 0, ожидание: дерево, record 360 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_lib_path_refused` — `tests/parser/current/depth_joined_lib_path_refused.lmx`, exit 0, ожидание: дерево, record 361 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_name_refused` — `tests/parser/current/depth_joined_name_refused.lmx`, exit 0, ожидание: дерево, record 350 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_joined_number_tail_refused` — `tests/parser/current/depth_joined_number_tail_refused.lmx`, exit 0, ожидание: дерево, record 358 — 8 декабря: отказ снят (Opus)
- `depth_joined_path_refused` — `tests/parser/current/depth_joined_path_refused.lmx`, exit 0, ожидание: дерево, record 351 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_line_bracket_group_kept` — `tests/parser/current/depth_line_bracket_group_kept.lmx`, exit 1, ожидание `6@1:10`, record 425
- `depth_mix_mark_dotted_refused` — `tests/parser/current/depth_mix_mark_dotted_refused.lmx`, exit 0, ожидание: дерево, record 366 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_root_joined_refused` — `tests/parser/current/depth_root_joined_refused.lmx`, exit 0, ожидание: дерево, record 365 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_after_indent_refused` — `tests/parser/current/depth_short_after_indent_refused.lmx`, exit 0, ожидание: дерево, record 363 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_double_colon_refused` — `tests/parser/current/depth_short_double_colon_refused.lmx`, exit 0, ожидание: дерево, record 344 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_equal_glued_refused` — `tests/parser/current/depth_short_equal_glued_refused.lmx`, exit 0, ожидание: дерево, record 348 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_equal_refused` — `tests/parser/current/depth_short_equal_refused.lmx`, exit 0, ожидание: дерево, record 347 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_field_start_refused` — `tests/parser/current/depth_short_field_start_refused.lmx`, exit 0, ожидание: дерево, record 362 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_path_exact_refused` — `tests/parser/current/depth_short_path_exact_refused.lmx`, exit 0, ожидание: дерево, record 346 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_path_refused` — `tests/parser/current/depth_short_path_refused.lmx`, exit 0, ожидание: дерево, record 345 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_plus_refused` — `tests/parser/current/depth_short_plus_refused.lmx`, exit 0, ожидание: дерево, record 341 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_power_assign_refused` — `tests/parser/current/depth_short_power_assign_refused.lmx`, exit 0, ожидание: дерево, record 343 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_power_refused` — `tests/parser/current/depth_short_power_refused.lmx`, exit 0, ожидание: дерево, record 342 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `depth_short_square_group_refused` — `tests/parser/current/depth_short_square_group_refused.lmx`, exit 0, ожидание: дерево, record 349 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `double_colon_three_refused` — `tests/parser/current/double_colon_three_refused.lmx`, exit 1, ожидание `6@1:6`, record 167
- `foreign_ab` — `tests/parser/current/foreign_ab.lmx`, exit 0, ожидание: дерево, record 453 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_eof_c` — `tests/parser/current/foreign_empty_eof_c.lmx`, exit 0, ожидание: дерево, record 455 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_eof_py` — `tests/parser/current/foreign_empty_eof_py.lmx`, exit 0, ожидание: дерево, record 456 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_eof_py` — `tests/parser/current/foreign_empty_eof_py.lmx`, exit 0, ожидание: дерево и строка PARTS, record 474 — 8 декабря: дубликат записи 456; никогда не была отказом, исключена из перенесённых
- `foreign_empty_eof_py` — `tests/parser/current/foreign_empty_eof_py.lmx`, exit 0, ожидание: дерево и строка PARTS, record 475 — 8 декабря: дубликат записи 456; никогда не была отказом, исключена из перенесённых
- `foreign_empty_group_c` — `tests/parser/current/foreign_empty_group_c.lmx`, exit 0, ожидание: дерево, record 457 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_group_py` — `tests/parser/current/foreign_empty_group_py.lmx`, exit 0, ожидание: дерево, record 458 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_group_py` — `tests/parser/current/foreign_empty_group_py.lmx`, exit 0, ожидание: дерево и строка PARTS, record 479 — 8 декабря: дубликат записи 458; никогда не была отказом, исключена из перенесённых
- `foreign_empty_head_c` — `tests/parser/current/foreign_empty_head_c.lmx`, exit 0, ожидание: дерево, record 459 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_head_py` — `tests/parser/current/foreign_empty_head_py.lmx`, exit 0, ожидание: дерево, record 460 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_head_py` — `tests/parser/current/foreign_empty_head_py.lmx`, exit 0, ожидание: дерево и строка PARTS, record 477 — 8 декабря: дубликат записи 460; никогда не была отказом, исключена из перенесённых
- `foreign_empty_index_c` — `tests/parser/current/foreign_empty_index_c.lmx`, exit 0, ожидание: дерево, record 461 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_index_c` — `tests/parser/current/foreign_empty_index_c.lmx`, exit 0, ожидание: дерево и строка PARTS, record 478 — 8 декабря: дубликат записи 461; никогда не была отказом, исключена из перенесённых
- `foreign_empty_index_py` — `tests/parser/current/foreign_empty_index_py.lmx`, exit 0, ожидание: дерево, record 462 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_paren_c` — `tests/parser/current/foreign_empty_paren_c.lmx`, exit 0, ожидание: дерево, record 463 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_paren_py` — `tests/parser/current/foreign_empty_paren_py.lmx`, exit 0, ожидание: дерево, record 464 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_paren_py` — `tests/parser/current/foreign_empty_paren_py.lmx`, exit 0, ожидание: дерево и строка PARTS, record 476 — 8 декабря: дубликат записи 464; никогда не была отказом, исключена из перенесённых
- `foreign_empty_space_c` — `tests/parser/current/foreign_empty_space_c.lmx`, exit 0, ожидание: дерево, record 465 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_space_dot_c` — `tests/parser/current/foreign_empty_space_dot_c.lmx`, exit 0, ожидание: дерево, record 466 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_space_dot_py` — `tests/parser/current/foreign_empty_space_dot_py.lmx`, exit 0, ожидание: дерево, record 467 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_empty_space_dot_py` — `tests/parser/current/foreign_empty_space_dot_py.lmx`, exit 0, ожидание: дерево и строка PARTS, record 480 — 8 декабря: дубликат записи 467; никогда не была отказом, исключена из перенесённых
- `foreign_empty_space_py` — `tests/parser/current/foreign_empty_space_py.lmx`, exit 0, ожидание: дерево, record 468 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `foreign_not_prefix` — `tests/parser/current/foreign_not_prefix.lmx`, exit 0, ожидание: дерево, record 470 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `operand_depth_missing_designator` — `tests/parser/current/operand_depth_missing_designator.lmx`, exit 1, ожидание `6@1:7`, record 268
- `slice_cannot_close_inner_conditional` — `tests/parser/current/slice_cannot_close_inner_conditional.lmx`, exit 0, ожидание: дерево, record 277 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `slice_cannot_close_outer_conditional` — `tests/parser/current/slice_cannot_close_outer_conditional.lmx`, exit 0, ожидание: дерево, record 276 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `slice_cannot_supply_conditional_else` — `tests/parser/current/slice_cannot_supply_conditional_else.lmx`, exit 0, ожидание: дерево, record 278 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `slice_double_separator_cannot_close_conditional` — `tests/parser/current/slice_double_separator_cannot_close_conditional.lmx`, exit 0, ожидание: дерево, record 279 — 8 декабря: отказ при компиляции; запись переписана в дерево
- `slice_too_many_separators` — `tests/parser/current/slice_too_many_separators.lmx`, exit 0, ожидание: дерево, record 275 — 8 декабря: запись заменена правилом парсера (см. историю записи)

### Код 8 — задаётся, ни одной записью не ожидается

Сообщения:

- `source level has no open parent structure` (D078, строка 5660; D082, строка 5826; D085, строка 5914; D088, строка 6009)
- `disabled block source level has no open parent` (D094, строка 6398; D096, строка 6417)

Записи, которые ожидают код:

- нет

### Код 10 — задаётся, ни одной записью не ожидается

Сообщения:

- `this parser node cannot receive a trailer` (D079, строка 5696)

Записи, которые ожидают код:

- нет

### Код 11 — задаётся, ни одной записью не ожидается

Сообщения:

- `parser node already has a trailer` (D080, строка 5699)

Записи, которые ожидают код:

- нет

### Код 12 — задаётся, ни одной записью не ожидается

Сообщения:

- `trailer spelling is empty` (D081, строка 5759)

Записи, которые ожидают код:

- нет

### Код 13 — задаётся и ожидается

Сообщения:

- `bounded form continuation must stay inside the form` (D039, строка 3486; D071, строка 5287; D072, строка 5310)
- `tail-cutter target is not valid for this receiver` (D083, строка 5880)
- `source level jumps too deep` (D084, строка 5905; D087, строка 6000)
- `unexpected stream item event kind` (D086, строка 5951)
- `disabled block source level jumps too deep` (D093, строка 6384)
- `disabled block source level decrease must be one step unless a tail cutter is used` (D095, строка 6408)
- `source level increase must be one step` (D106, строка 7080)
- `source level decrease must be one step unless a tail cutter is used` (D107, строка 7083)

Записи, которые ожидают код:

- `group_bracket_two_level_drop_refused` — `tests/parser/current/group_bracket_two_level_drop_refused.lmx`, exit 1, ожидание `13@5:5`, record 55
- `group_shallow_line_refused` — `tests/parser/current/group_shallow_line_refused.lmx`, exit 1, ожидание `13@3:5`, record 66
- `group_two_level_drop_refused` — `tests/parser/current/group_two_level_drop_refused.lmx`, exit 1, ожидание `13@5:5`, record 54
- `value_return_two_level_drop` — `tests/parser/current/value_return_two_level_drop.lmx`, exit 1, ожидание `13@6:5`, record 182
- `value_return_two_level_while` — `tests/parser/current/value_return_two_level_while.lmx`, exit 1, ожидание `13@6:5`, record 184
- `test3` — `tests/parser/imported/01-old-worked/tests/test3.lmx`, exit 1, ожидание `13@26:3`, record 130

### Код 17 — задаётся и ожидается

Сообщения:

- `unindent does not match any outer indentation level` (D012, строка 1178; D038, строка 3418)

Записи, которые ожидают код:

- `02-lingvamyxa__tests__l1__expr_str_fence` — `tests/parser/current/imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_fence.lmx`, exit 1, ожидание `17@91:5`, record 557

### Код 18 — задаётся и ожидается

Сообщения:

- `missing separator after quoted token` (D045, строка 3579)
- `missing separator before quoted token` (D051, строка 4122)

Записи, которые ожидают код:

- `t236_q09_string_postfix` — `tests/parser/current/t236_q09_string_postfix.lmx`, exit 1, ожидание `18@1:9`, record 256
- `depth_joined_operator_refused` — `tests/parser/current/depth_joined_operator_refused.lmx`, exit 1, ожидание `18@1:6`, record 352 — NS-19 (8 декабря): отказ сохранён до решения автора

### Код 19 — задаётся и ожидается

Сообщения:

- `unescaped newline in string literal` (D042, строка 3548)

Записи, которые ожидают код:

- `parts_newline_in_string` — `tests/parser/current/parts_newline_in_string.lmx`, exit 0, ожидание `19@2:8`, record 442
- `parts_newline_in_string` — `tests/parser/current/parts_newline_in_string.lmx`, exit 0, ожидание `19@2:8`, record 443
- `parts_newline_in_string` — `tests/parser/current/parts_newline_in_string.lmx`, exit 0, ожидание `19@2:8`, record 452

### Код 20 — задаётся, ни одной записью не ожидается

Сообщения:

- `unterminated block string literal` (D020, строка 2092)

Записи, которые ожидают код:

- нет

### Код 21 — задаётся, ни одной записью не ожидается

Сообщения:

- `disabled marker must be followed by a source item` (D105, строка 7051)

Записи, которые ожидают код:

- нет

### Код 22 — задаётся и ожидается

Сообщения:

- `unterminated disabled block` (D097, строка 6458)

Записи, которые ожидают код:

- `parts_unterminated_disabled` — `tests/parser/current/parts_unterminated_disabled.lmx`, exit 0, ожидание `22@2:3`, record 445
- `parts_unterminated_disabled` — `tests/parser/current/parts_unterminated_disabled.lmx`, exit 0, ожидание `22@2:3`, record 446

### Код 23 — задаётся и ожидается

Сообщения:

- `raw quote fence length exceeds 80 characters` (D013, строка 1544; D040, строка 3508)
- `raw comment fence length exceeds 80 characters` (D015, строка 2000)
- `block string fence length exceeds 80 characters` (D016, строка 2002)

Записи, которые ожидают код:

- `quotes_81_double_refused` — `tests/parser/current/quotes_81_double_refused.lmx`, exit 1, ожидание `23@1:4`, record 538
- `quotes_81_single_refused` — `tests/parser/current/quotes_81_single_refused.lmx`, exit 1, ожидание `23@1:4`, record 539

### Код 24 — задаётся и ожидается

Сообщения:

- `unterminated raw comment block` (D019, строка 2090)

Записи, которые ожидают код:

- `parts_unterminated_fence` — `tests/parser/current/parts_unterminated_fence.lmx`, exit 0, ожидание `24@2:1`, record 444

### Код 25 — задаётся и ожидается

Сообщения:

- `dash delimiter fence length exceeds 80 characters` (D005, строка 918)

Записи, которые ожидают код:

- `quotes_dash_81_refused` — `tests/parser/current/quotes_dash_81_refused.lmx`, exit 1, ожидание `25@2:1`, record 555

### Код 26 — задаётся и ожидается

Сообщения:

- `dash delimiter line must contain only the dash fence, whitespace, or a line comment` (D006, строка 921)

Записи, которые ожидают код:

- `parenthesis_fence_trailing_text_refused` — `tests/parser/current/parenthesis_fence_trailing_text_refused.lmx`, exit 1, ожидание `26@4:5`, record 51

### Код 27 — задаётся, ни одной записью не ожидается

Сообщения:

- `raw comment fence line must contain only the star fence and whitespace` (D017, строка 2017)

Записи, которые ожидают код:

- нет

### Код 29 — задаётся, ни одной записью не ожидается

Сообщения:

- `block string fence line must contain only the equals fence and whitespace` (D018, строка 2019)

Записи, которые ожидают код:

- нет

### Код 30 — задаётся, ни одной записью не ожидается

Сообщения:

- `NUL byte in exact quoted identifier` (D043, строка 3555; D048, строка 3747)

Записи, которые ожидают код:

- нет

### Код 31 — задаётся, ни одной записью не ожидается

Сообщения:

- `unterminated brace mark` (D014, строка 1841)

Записи, которые ожидают код:

- нет

### Код 33 — задаётся и ожидается

Сообщения:

- `unmatched closing bracket` (D064, строка 5031; D091, строка 6158)
- `unmatched closing brace` (D065, строка 5037; D092, строка 6168)
- `unmatched closing parenthesis` (D067, строка 5085; D090, строка 6148)

Записи, которые ожидают код:

- `call_line_bracket_inside_refused` — `tests/parser/current/call_line_bracket_inside_refused.lmx`, exit 1, ожидание `33@1:8`, record 304
- `call_line_bracket_no_close_refused` — `tests/parser/current/call_line_bracket_no_close_refused.lmx`, exit 1, ожидание `33@1:8`, record 322
- `call_line_bracket_only_refused` — `tests/parser/current/call_line_bracket_only_refused.lmx`, exit 1, ожидание `33@1:6`, record 319
- `call_line_group_bad_paren_refused` — `tests/parser/current/call_line_group_bad_paren_refused.lmx`, exit 1, ожидание `33@1:9`, record 323
- `call_line_inner_bad_bracket_refused` — `tests/parser/current/call_line_inner_bad_bracket_refused.lmx`, exit 1, ожидание `33@1:9`, record 324
- `call_line_nested_bracket_refused` — `tests/parser/current/call_line_nested_bracket_refused.lmx`, exit 1, ожидание `33@1:10`, record 318
- `depth_line_bracket_then_close_refused` — `tests/parser/current/depth_line_bracket_then_close_refused.lmx`, exit 1, ожидание `33@1:8`, record 423
- `depth_line_bracket_unclosed_refused` — `tests/parser/current/depth_line_bracket_unclosed_refused.lmx`, exit 1, ожидание `33@1:8`, record 422
- `disabled_lost_brace` — `tests/parser/current/disabled_lost_brace.lmx`, exit 1, ожидание `33@1:8`, record 104
- `disabled_lost_bracket` — `tests/parser/current/disabled_lost_bracket.lmx`, exit 1, ожидание `33@1:8`, record 85
- `disabled_lost_bracket_in_call` — `tests/parser/current/disabled_lost_bracket_in_call.lmx`, exit 1, ожидание `33@1:10`, record 86
- `disabled_lost_paren` — `tests/parser/current/disabled_lost_paren.lmx`, exit 1, ожидание `33@1:8`, record 84
- `disabled_lost_paren_in_bracket_form` — `tests/parser/current/disabled_lost_paren_in_bracket_form.lmx`, exit 1, ожидание `33@1:9`, record 87
- `group_lost_paren_after` — `tests/parser/current/group_lost_paren_after.lmx`, exit 1, ожидание `33@3:1`, record 70
- `lost_brace_after_mark` — `tests/parser/current/lost_brace_after_mark.lmx`, exit 1, ожидание `33@1:8`, record 101
- `lost_brace_alone` — `tests/parser/current/lost_brace_alone.lmx`, exit 1, ожидание `33@1:1`, record 98
- `lost_brace_in_c_surface` — `tests/parser/current/lost_brace_in_c_surface.lmx`, exit 1, ожидание `33@1:10`, record 102
- `lost_brace_in_call` — `tests/parser/current/lost_brace_in_call.lmx`, exit 1, ожидание `33@1:5`, record 99
- `lost_brace_in_group` — `tests/parser/current/lost_brace_in_group.lmx`, exit 1, ожидание `33@2:7`, record 103
- `lost_brace_in_index` — `tests/parser/current/lost_brace_in_index.lmx`, exit 1, ожидание `33@1:8`, record 100
- `lost_brace_in_item` — `tests/parser/current/lost_brace_in_item.lmx`, exit 1, ожидание `33@1:6`, record 96
- `lost_brace_in_word` — `tests/parser/current/lost_brace_in_word.lmx`, exit 1, ожидание `33@1:5`, record 97
- `lost_bracket_in_call` — `tests/parser/current/lost_bracket_in_call.lmx`, exit 1, ожидание `33@1:8`, record 80
- `lost_bracket_in_item` — `tests/parser/current/lost_bracket_in_item.lmx`, exit 1, ожидание `33@1:6`, record 79
- `lost_bracket_in_mark` — `tests/parser/current/lost_bracket_in_mark.lmx`, exit 1, ожидание `33@1:7`, record 83
- `lost_paren_after_group` — `tests/parser/current/lost_paren_after_group.lmx`, exit 1, ожидание `33@1:8`, record 75
- `lost_paren_alone` — `tests/parser/current/lost_paren_alone.lmx`, exit 1, ожидание `33@1:1`, record 74
- `lost_paren_in_bracket_form` — `tests/parser/current/lost_paren_in_bracket_form.lmx`, exit 1, ожидание `33@1:7`, record 77
- `lost_paren_in_index` — `tests/parser/current/lost_paren_in_index.lmx`, exit 1, ожидание `33@1:8`, record 78
- `lost_paren_in_item` — `tests/parser/current/lost_paren_in_item.lmx`, exit 1, ожидание `33@1:6`, record 73
- `lost_paren_in_mark` — `tests/parser/current/lost_paren_in_mark.lmx`, exit 1, ожидание `33@1:7`, record 81
- `lost_paren_in_mark_in_call` — `tests/parser/current/lost_paren_in_mark_in_call.lmx`, exit 1, ожидание `33@1:9`, record 82
- `lost_paren_in_plain_end` — `tests/parser/current/lost_paren_in_plain_end.lmx`, exit 1, ожидание `33@1:8`, record 76

### Код 34 — задаётся, ни одной записью не ожидается

Сообщения:

- `the base of the typed head has no fields` (D118, строка 8323)
- `the array type in a head waits for the answer of the author` (D119, строка 8371)
- `the typed head has no name` (D120, строка 8380)

Записи, которые ожидают код:

- нет

## Определения, задающие диагностику

Каждое определение с вызовом или копированием: строка в исходнике, шаг и метка из [definitions.tsv](definitions.tsv).

| определение | строка | группа | шаг | метка | вызовов | коды |
|---|---|---|---|---|---|---|
| `lm_p0_indent_stack_push` | 113 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 1 |
| `lm_p0_indent_stack_new` | 147 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 1 |
| `lm_p0_indent_stack_copy` | 165 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 1 |
| `lm_p0_indent_stack_clone` | 187 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 1 |
| `lm_p0_validate_dash_fence_line` | 914 | 3.2. Строчные и блочные формы | 3 | carried | 2 | 25, 26 |
| `lm_p0_document_register_lazy_text` | 998 | 3.6. Имена и записи | - | deleted | 1 | 1 |
| `lm_p0_new_text` | 1013 | 3.6. Имена и записи | 2 | rewritten | 1 | 1 |
| `lm_p0_new_structure` | 1035 | 3.6. Имена и записи | 2 | rewritten | 1 | 1 |
| `lm_p0_new_frame` | 1045 | 3.6. Имена и записи | 2 | rewritten | 1 | 1 |
| `lm_p0_new_trailer` | 1061 | 3.8. Trailer'ы | - | deleted | 1 | 1 |
| `lm_p0_indent_level_from_column` | 1163 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 17 |
| `lm_p0_layout_scan_run` | 1312 | 3.3. Скобки | 3 | rewritten | 1 | 23 |
| `lm_p0_skip_brace_mark_ex` | 1828 | 3.5. Комментарии, `%` и Mix | 5 | carried | 1 | 31 |
| `lm_p0_fence_scan_run` | 1980 | 3.5. Комментарии, `%` и Mix | 3 | rewritten | 6 | 20, 23, 24, 27, 29 |
| `lm_p0_new_node` | 2134 | 3.6. Имена и записи | 2 | rewritten | 3 | 1 |
| `lm_p0_append_field` | 2182 | 3.6. Имена и записи | 2 | rewritten | 1 | 1 |
| `lm_p0_copy_payload_diagnostic` | 2332 | 3.9. Вход, поток и диагностика | 2 | carried | 1 | payload |
| `lm_p0_nested_chain` | 2402 | 3.3. Скобки | 5 | rewritten | 2 | 1 |
| `lm_p0_parse_nested` | 2439 | 3.3. Скобки | 5 | rewritten | 4 | 1 |
| `lm_p0_scan_string_marks` | 2646 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 2 | 1 |
| `lm_p0_scan_c_char` | 2814 | 3.1. Лексер | 4 | carried | 1 | 4 |
| `lm_p0_scan_c_prefixed_quote` | 2828 | 3.1. Лексер | 4 | carried | 1 | 4 |
| `lm_p0_surface_tail_refused` | 2878 | 3.1. Лексер | 4 | carried | 1 | 6 |
| `lm_p0_index_content` | 3016 | 3.4. Квадратные мини-подпарсеры | 4 | rewritten | 1 | 6 |
| `lm_p0_relaxed_level_from_column` | 3377 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 17 |
| `lm_p0_skip_field_space` | 3462 | 3.2. Строчные и блочные формы | 3 | rewritten | 1 | 13 |
| `lm_p0_scan_python_string` | 3500 | 3.1. Лексер | 4 | carried | 2 | 4, 23 |
| `lm_p0_scan_quoted` | 3521 | 3.1. Лексер | 4 | carried | 3 | 4, 19, 30 |
| `lm_p0_require_quoted_token_boundary` | 3573 | 3.1. Лексер | 4 | carried | 1 | 18 |
| `lm_p0_find_matching_paren` | 3584 | 3.3. Скобки | 4 | carried | 1 | 5 |
| `lm_p0_find_matching_bracket` | 3638 | 3.3. Скобки | 4 | carried | 1 | 5 |
| `lm_p0_find_colon` | 3701 | 3.2. Строчные и блочные формы | 4 | carried | 1 | 30 |
| `lm_p0_joined_dot_refused` | 3917 | 3.1. Лексер | 4 | carried | 1 | 6 |
| `lm_p0_depth_designator` | 3931 | 3.1. Лексер | 4 | carried | 1 | 6 |
| `lm_p0_scan_head` | 4032 | 3.2. Строчные и блочные формы | 4 | carried | 1 | 18 |
| `lm_p0_field_parse_loop_stack_new` | 4177 | 3.2. Строчные и блочные формы | 4 | carried | 1 | 1 |
| `lm_p0_field_parse_loop_push` | 4196 | 3.2. Строчные и блочные формы | 4 | carried | 2 | 1 |
| `lm_p0_parse_fields_until_with_layout` | 4268 | 3.2. Строчные и блочные формы | 4 | rewritten | 15 | 1, 5, 6, 33 |
| `lm_p0_parse_fields_until` | 5249 | 3.2. Строчные и блочные формы | 4 | carried | 1 | 1 |
| `lm_p0_stream_dot_level` | 5282 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 13 |
| `lm_p0_stream_indent_level` | 5297 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 13 |
| `lm_p0_stack_ensure` | 5316 | 3.2. Строчные и блочные формы | 3 | rewritten | 3 | 1 |
| `lm_p0_pending_delimiter_set` | 5479 | 3.2. Строчные и блочные формы | 3 | carried | 1 | 1 |
| `lm_p0_pending_mix_push` | 5537 | 3.5. Комментарии, `%` и Mix | 5 | carried | 1 | 1 |
| `lm_p0_stack_open_implicit_anonymous` | 5655 | 3.2. Строчные и блочные формы | 3 | rewritten | 1 | 8 |
| `lm_p0_attach_trailer` | 5691 | 3.8. Trailer'ы | - | deleted | 2 | 10, 11 |
| `lm_p0_parse_trailer_item` | 5710 | 3.8. Trailer'ы | - | deleted | 1 | 12 |
| `lm_p0_stream_resolve_pending_delimiter` | 5774 | 3.2. Строчные и блочные формы | 3 | rewritten | 1 | 8 |
| `lm_p0_stream_apply_item_event` | 5852 | 3.2. Строчные и блочные формы | 3 | rewritten | 4 | 8, 13 |
| `lm_p0_stream_apply_mix_event` | 5983 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 2 | 8, 13 |
| `lm_p0_pending_mix_flush` | 6047 | 3.5. Комментарии, `%` и Mix | 5 | carried | 1 | 1 |
| `lm_p0_validate_disabled_item_text` | 6090 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 3 | 33 |
| `lm_p0_disabled_state_accept_event` | 6362 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 4 | 8, 13 |
| `lm_p0_disabled_scan_run` | 6432 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 1 | 22 |
| `lm_p0_disabled_scan_open` | 6487 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 2 | 1 |
| `lm_p0_stream_state_new` | 6633 | 3.9. Вход, поток и диагностика | 3 | carried | 4 | 1 |
| `lm_p0_stream_disabled_open` | 6784 | 3.5. Комментарии, `%` и Mix | 5 | rewritten | 1 | 1 |
| `lm_p0_parse_stream_step` | 6840 | 3.9. Вход, поток и диагностика | 3 | rewritten | 4 | 1, 13, 21 |
| `lm_p0_check_conditionals_structure` | 7520 | 3.2. Строчные и блочные формы | 4 | rewritten | 7 | 6 |
| `lm_p0_parse_end` | 7796 | 3.9. Вход, поток и диагностика | 3 | rewritten | 1 | 1 |
| `lm_p0_lower_types_insert` | 8265 | 3.11. Понижение типов | - | deleted | 1 | 1 |
| `lm_p0_lower_types_base` | 8306 | 3.11. Понижение типов | - | deleted | 1 | 34 |
| `lm_p0_lower_types_frame` | 8335 | 3.11. Понижение типов | - | deleted | 2 | 34 |
| `lm_p0_lower_types_node` | 8495 | 3.11. Понижение типов | - | deleted | 4 | 6 |

## Повторы путей

Один путь входит в файл ожиданий дважды или трижды:

- `tests/parser/current/foreign_empty_eof_py.lmx` — record 456: exit 0, дерево; record 474: exit 0, дерево и строка PARTS, `parts`; record 475: exit 0, дерево и строка PARTS, `parts`
- `tests/parser/current/foreign_empty_group_py.lmx` — record 458: exit 0, дерево; record 479: exit 0, дерево и строка PARTS, `parts`
- `tests/parser/current/foreign_empty_head_py.lmx` — record 460: exit 0, дерево; record 477: exit 0, дерево и строка PARTS, `parts`
- `tests/parser/current/foreign_empty_index_c.lmx` — record 461: exit 0, дерево; record 478: exit 0, дерево и строка PARTS, `parts`
- `tests/parser/current/foreign_empty_paren_py.lmx` — record 464: exit 0, дерево; record 476: exit 0, дерево и строка PARTS, `parts`
- `tests/parser/current/foreign_empty_space_dot_py.lmx` — record 467: exit 0, дерево; record 480: exit 0, дерево и строка PARTS, `parts`
- `tests/parser/current/parts_newline_in_string.lmx` — record 442: exit 0, `19@2:8`, `parts`; record 443: exit 0, `19@2:8`, `parts`; record 452: exit 0, `19@2:8`, `parts`
- `tests/parser/current/parts_split_dotted_prefix.lmx` — record 440: exit 0, `5@2:1`, `parts`; record 441: exit 0, `5@2:1`, `parts`; record 451: exit 0, `5@2:1`, `parts`
- `tests/parser/current/parts_unclosed_paren.lmx` — record 438: exit 0, `5@2:12`, `parts`; record 439: exit 0, `5@2:12`, `parts`; record 450: exit 0, `5@2:12`, `parts`
- `tests/parser/current/parts_unterminated_disabled.lmx` — record 445: exit 0, `22@2:3`, `parts`; record 446: exit 0, `22@2:3`, `parts`

У `foreign_empty_*` одна запись без `parts` (`exit 1`) и одна или две записи с `parts` (`exit 0`), у всех с той же диагностикой. У `parts_*` все записи с `exit 0`, диагностика и обоснование совпадают.

## Ограничения

- Таблица показывает места, где код задаётся, а не то, какой из них срабатывает: сеттер не перезаписывает первую диагностику.
- Позиции в ожиданиях не сверены с местами вызовов: парсер не запускался.
- Копирование из вложенного документа (`lm_p0_copy_payload_diagnostic`) не вызывает сеттер; оно учтено как строка `copy` с кодом `payload`.
- Скрипт извлечения не закоммичен (новые инструменты пишутся на L2). Таблица воспроизводится по описанию выше и проверяется по хэшу исходника `7a17e118…` и по коммиту `definitions.tsv`.
