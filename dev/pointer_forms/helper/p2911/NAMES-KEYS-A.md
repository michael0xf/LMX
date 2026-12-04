# NAMES-KEYS-A — P0 и точный токен: читатель, границы, диапазоны, диагностика (CODER-HELPER-S2-NAMES-KEYS-20261204-S2)

helper, 4 декабря 2026. Только чтение и пробы-прогоны (прогоны не сборки). Пробный инструмент — WINDOWS-бинарный `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`, режимы `T 0 entry 0 -- p0 FILE [nodes]`. Деревья `strings-check/tree-win` и `tree-linux` свежие; все перечисленные действующие копии проверены `shadow_check.py` по ОБОИМ деревьям — везде SAME, если не сказано иное.

## А0. Норма (ожидания, не подгонка к прогонам)

| место | текст (кратко, дословно по сути) |
| --- | --- |
| docs/spec/LMX_grammar.ru.md:123 | Имя идентификатора — ВСЕ байты его токена; у точного обе внешние кавычки и оба байта каждой внутренней пары входят в имя; `x` и `` `x` `` — разные имена |
| docs/spec/LMX_grammar.ru.md:127 | Границы: пробелы, знаки, скобки, пунктуация, ПЕРЕВОДЫ СТРОК, отступы и обратные косые черты внутри сохраняются; повторного разбора нет; незакрытый токен и NUL внутри — ошибка в исходнике; токен из двух кавычек — имя из двух байтов U+0060 |
| docs/spec/LMX_grammar.ru.md:129 | Строковый ключ = длина и байты значения `[]char`; пустая строка, имя из двух кавычек и отсутствие имени различны; NUL на входе имени — отказ |
| docs/spec/reference/field-name-keys.md:7 | Сканер проходит внутреннюю пару как часть токена; в имя попадают ОБА байта пары |
| docs/spec/reference/field-name-keys.md:11-18 | Таблица байтов: `x`→78; `` `x` ``→60 78 60; `` `a+b` ``→60 61 2B 62 60; `` `a``b` ``→60 61 60 60 62 60; `` `` ``→60 60 |
| docs/spec/reference/field-name-keys.md:30 | Минимальный источник: `S: int: x 11 / int: `x` 22`; `S\x` читает 11, `` S\`x` `` читает 22; запись 33 во второе оставляет первое 11 |
| projects/graph-input.md:24 | Проверка 1 (границы P0): примеры таблицы, токен с пробелом, переносом, `#`, точкой, скобками, разделителем пути — один токен и его диапазон; после закрытия следующий токен штатно; незакрытый и NUL — диагностика в исходнике |

## А1. Читатель backquote-токена; дерево P0 хранит ВСЕ байты

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Единственный лексер кавыченного токена — `lm_p0_scan_quoted(document, text, byte_count, @index, quote, ...)`: находит закрывающую кавычку, `index := i+1` — конец ВКЛЮЧАЕТ закрывающий байт | dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:3459-3508 (закрытие 3498-3500) | sonnet/src, SAME tree-win и tree-linux | чтение кода; пробы ниже |
| Внутренняя пара (`` text[i]=96 && text[i+1]=96 ``) пропускается ЦЕЛИКОМ (`i := i+2`) — оба байта остаются внутри токена | p0_parser.lm2:3495-3497 | та же | код; проба na_inner_pair |
| Компакт-кусок делегирует точный идентификатор этому лексеру при `text[start]=96` | p0_parser.lm2:2826-2834 (`lm_p0_compact_piece`, делегирование 2828-2829) | та же | код |
| Шаги пути с кавыченным сегментом — тот же лексер (`lm_p0_depth_designator`) | p0_parser.lm2:3869-3906 (3888-3891; 3896-3900) | та же | код |
| Голова и сегменты указателя — тот же лексер (`lm_p0_scan_head`) + проверка границы после него | p0_parser.lm2:3970-4060 (4005-4006; 4047-4053), граница `lm_p0_require_quoted_token_boundary` 3511-3519 (код 18 «missing separator after quoted token») | та же | код |
| Backquote-атом не строка: `lm_p0_scan_quoted_atom_marks` сразу возвращает 1 для `` text[start]=` `` | p0_parser.lm2:2728-2732 | та же | код |
| Атом хранит СЫРЫЕ байты: `atom\data := text+start; atom\length := end-start` — указатель в исходник (lazy-регистрация 2791), НИЧЕГО не снимается | p0_parser.lm2:2780-2794 (`lm_p0_append_atom_slice`) | та же | код + все пробы na-* (атом печатается с кавычками) |
| Потребительский помощник снимает ТОЛЬКО внешние кавычки (без свёртки пары): `lm_p0_identifier_payload` | dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2:15-24 (условие 20-22) | tree1c — ДЕЙСТВУЮЩАЯ: копия dev/pointer_forms/sonnet/src/l2src/p0_text.lm2 SHADOWED ею (проверено shadow_check на tree-win/tree-linux) | код + shadow_check |

### Пробы P0 (файлы probes/names/cases/na_*.lmx, выводы names-cases/na-p0-*.txt и na-p0nodes-*.txt)

| проба | исходник | атом в дереве P0 | span (`p0 ... nodes`: @смещение+длина) |
| --- | --- | --- | --- |
| na_plain.lmx | `x` | `x` | @0+1 |
| na_exact_x.lmx | `` `x` `` | `` `x` `` — 3 байта, кавычки в дереве | @0+3 1:1 |
| na_a_plus_b.lmx | `` `a+b` `` | `` `a+b` `` — 5 байтов, знак внутри | — |
| na_inner_pair.lmx | `` `a``b` `` | `` `a``b` `` — 6 байтов, ОБА байта пары | @0+6 1:1 |
| na_two_quotes.lmx | `` `` `` | `` `` `` — 2 байта | — |
| na_space.lmx | `` `a b` `` | `` `a b` `` — пробел внутри | — |
| na_hash.lmx | `` `a#b` `` | `` `a#b` `` — `#` не рвёт токен | — |
| na_dot.lmx | `` `a.b` `` | `` `a.b` `` | — |
| na_brackets.lmx | `` `a[b]` `` | `` `a[b]` `` | — |
| na_backslash.lmx | `` `a\b` `` | `` `a\b` `` — разделитель пути внутри | — |
| na_linebreak.lmx | `` `a⏎b` `` | ОДИН атом `` `a⏎b` `` — перенос строки лексируется, токен не рвётся | @0+5 1:1 |
| na_after_close.lmx | `` `x` y `` | атомы `` `x` `` @0+3 1:1 и `y` @4+1 1:5 — после закрытия следующий токен читается штатно | — |

Итог А1: дерево P0 хранит ВСЕ байты токена (внешние кавычки и внутреннюю пару), и диапазон покрывает весь токен — соответствует норме (:123, :127, field-name-keys.md:7, проверка 1).

## А2. Диапазоны (span) токена

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| `LmP0Text { const:@char data; size_t length }` — байты токена | l2src/l1src/p0.h.lm1:79-82 | from base (в деревьях файла нет; близнец l1src/p0.h.lm1 идентичен, `cmp` — IDENTICAL) | чтение кода |
| `LmP0Span { size_t line; size_t column; size_t offset; size_t length }` — ЕСТЬ: смещение и длина в байтах исходника + строка/колонка | l2src/l1src/p0.h.lm1:84-89 | from base (как выше) | чтение кода; пробы `p0 nodes` |
| Заполнение: `span\line/column` через позицию старта, `span\offset := offset+start`, `span\length := end-start` | p0_parser.lm2:2787-2790 (см. также `lm_p0_append_positional_skip` 2797-2809) | sonnet/src, SAME | код; na_exact_x @0+3; na_inner_pair @0+6; na_linebreak @0+5; na_after_close `y` @4+1 1:5 |
| Печатать span умеет сам инструмент: режим `p0 FILE nodes` печатает `## @offset+length строка:колонка` для каждого узла | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:312, 402 | sonnet/s5, SAME | пробы na-p0nodes-* |

Итог А2: P0 хранит диапазоны каждого токена; span точного токена покрывает ВСЕ его байты (включая кавычки и пару).

## А3. Диагностики: незакрытый токен и NUL внутри

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Незакрытый токен: код 4, текст «unterminated quoted token», позиция — ОТКРЫВАЮЩАЯ кавычка (`index[0]` на входе цикла) | p0_parser.lm2:3503-3507 | sonnet/src, SAME | код + проба |
| NUL внутри backquote-токена: код 30, текст «NUL byte in exact quoted identifier», позиция — сам NUL-байт | p0_parser.lm2:3489-3494 | та же | код + проба |
| Перевод строки внутри backquote-токена НЕ диагностика: проверка переноса стоит только в ветке `quote='"'` (там код 19 «unescaped newline in string literal») | p0_parser.lm2:3465-3488 | та же | код + проба na_linebreak (лексируется, 42 checks ok) |
| Позиция диагностик: `lm_p0_position_in_slice(text, length, index, base_line, base_column, @line, @column)` — делегирует машинному C-методу `c.l2_physical_m7` | l2src/physical_line_abi.lm1:50-54 | from base (в деревьях файла нет; shadow_check: UNMAPPED — файл корневого расклада стейджа) | код + позиции в пробах |
| Хранитель диагностики `lm_p0_set_diagnostic` (объявление; тело в машинном C) | l2src/l1src/parser.lm1:67 | from base (shadow_check: from base) | код |
| Запись диагностики `LmP0Diagnostic { int code; size_t line; size_t column; []: char message 256 }` | l2src/l1src/p0.h.lm1:91-96 | from base | код |

### Пробы диагностик

| проба | исходник (od -c) | наблюдение |
| --- | --- | --- |
| na_unterminated.lmx | `` `unterminated⏎ `` (закрывающей нет) | `P0 parse error 4 at 1:1: unterminated quoted token`; драйвер FAIL exit 2 |
| na_nul.lmx | `` `a\0b`⏎ `` (NUL в колонке 3) | `P0 parse error 30 at 1:3: NUL byte in exact quoted identifier`; драйвер FAIL exit 2 |

Итог А3: обе диагностики нормы (:127) присутствуют и позиционированы; вывод пробы — «P0 parse error КОД строка:колонка: текст».

Файлы с байтом NUL (`na_nul.lmx`, `nh_01_nul.lm3`) в git не хранятся (coder, 4 декабря): git читает файл с NUL как
бинарный, а `tools/check_docs.py` не принимает отслеживаемый файл без атрибута `-text`. Оба пишет по байтам
`dev/pointer_forms/coder/p2911/make_nul_probes.py`.

## А4. Несводимое / границы проверки

- Позиция NUL-диагностики проверена на одном NUL; смещение считается по байтам среза (колонка 3 совпала с ожиданием).
- `p0 bounds`/`boundaries` печатают сводку ограниченных форм, не span-ы атомов — span-ы наблюдались через `nodes`.
- Заголовки `p0.h.lm1`, `physical_line_abi.lm1`, `parser.lm1` — from base: сравнение с деревом shadow_check невозможен, факты описывают стейдж, из которого собран пробный бинарник.
- Черновые пробы первого контура (build2/opus-lw/nk-b1…nk-b8: `S:` в корне или в коде) невалидны по форме — корневой `Имя:` вызов, а не объявление; их выводы не использовать. Итоговый набор — probes/names/cases/nb_* и логи names-cases/nb-*.log (см. NAMES-KEYS-B.md).
