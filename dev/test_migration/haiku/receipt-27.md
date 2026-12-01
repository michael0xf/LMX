# Расписка Haiku: пересмотр правила 41 по docs/spec (SONNET-HAIKU-TESTMIG-20261129-27)

Расписка -26 заменяется: вердикты L для ссылочных результатов были неверны. По docs/spec контракт есть:
`return: @` даёт ссылку (LMX_semantics.ru.md:1202; L2_spec_ru.md:1179); TYPE `@int` — адрес int
(LMX_semantics.ru.md:693, общее правило для любого нативного типа); глубина — один механизм (693;
CORE_SEQUENCES_REGEX.ru.md:280; `@@int:` в CORE_SEQUENCES_REGEX.en.md:290). Префиксная форма `@int: left`
утверждена (LMX_semantics.ru.md:628, 1206).

Итог по 20 контролям: R 15, R+L 1, L 4. Для R и R+L записана замена в DATA (например `return: @int`); для L —
места поиска, где контракта не нашлось.

## Места контрактов

- `@int:` как префикс: LMX_semantics.ru.md:628, 1206–1208; в docs/spec — 101 объявление (scan_contracts.py).
- TYPE `@int` = адрес int; правило для любого нативного типа: LMX_semantics.ru.md:693 (абзац explicit-copy).
- `return: @` даёт ссылку: LMX_semantics.ru.md:1202; L2_spec_ru.md:1179. Типизированный результат `return: @Тип`:
  60 мест (LMX_semantics.en.md:1284); примера `return: @int` нет, запись идёт по общему механизму TYPE `@int`.
- Глубина: CORE_SEQUENCES_REGEX.ru.md:280 (n префиксов = n уровней); `@@int:` — CORE_SEQUENCES_REGEX.en.md:290,
  23 вхождения в docs/spec.
- void-указатель (`@: ptr`): LMX_semantics.ru.md:693.
- `cast: (@)`: docs/spec/tools/register_expression_slices_examples.lm2:1070, 1094; verify_manifest.lm2:212.
- `const` как принимающее выражение: LMX_semantics.ru.md:1566; `const: (int: x 10)` объявляет x:
  implementation-notes.ru.md:612.
- `@: ptr` без значения и `@Model: ptr` (требование): LMX_semantics.ru.md:693.

## Поиск без результата (L)

- Тип-путь в позиции TYPE `@Name\x`: 0 объявлений в docs/spec (scan_contracts.py); `return: @Name\`: 0;
  `(@D\field)` — только VALUE-адрес (L2_spec_ru.md:235). Места поиска: все .md, .lm2, .lm3, .lmx в docs/spec.
- `return: const:`: 0 мест; `const: @` — 38 объявлений, не результат.
- `sizeof(@`: 0; `cast: (const: @`: 0.
- `const: \(`: 4 места (LMX_semantics.ru.md:1566, implementation-notes.ru.md:612 и :665); `const:` с отступом 8:
  17, все в блоках DATA примеров; `const:` внутри тела метода в docs/spec не найден.

## Строки по контролям

| контроль | проверяемая операция | вердикт | запись (замена в DATA или места поиска) |
| --- | --- | --- | --- |
| t236_a09_in_function | локальная ссылка q на формал p | R | `@int: q p`; формал `@int: p` |
| t236_b01_const_formal | const-ссылка на char | R | `const: (@char: text)` как формал области |
| t236_b02_formals | три формала | R | `const: (@char: text)`; `size_t: n`; `@size_t: out` |
| t236_b03_result | результат-ссылка int@ | R | `return: @int` |
| t236_b04_result_depth2 | результат глубины 2 | R | `return: @@int` |
| t236_b05_result_void | void-указатель | R | `return: @` (void-указатель) |
| t236_b06_const_result | const-результат | L | места поиска: return: const: (0); const: @ (38, объявления); LMX_semantics.ru.md:1566 |
| t236_b07_sub | sub с формалами-ссылками | R | область без return: `@int: p`; `@@int: pp` (правило 2) |
| t236_b08_result_c_type | результат C-типа | R | `return: @c.LmP0Node` (693 и правило 33; приёмкой не проверено, в docs примера нет) |
| t236_b09_two_functions | два результата-ссылки | R | `return: @int` (f); `return: @@char` (g) |
| t236_b10_c_formal_and_result | C-формалы и C-результат | R | `@c.LmP0Node: n`; `@@c.FILE: out`; `return: @c.LmP0Text` |
| t236_d01_internal_form | кандидат после @ и глубина 2 | R | `@int: p cell`; `@@int: pp p` (уточнить запись кандидата `@ cell`) |
| t236_g06_path_base_formal | формал с типом-путём | L | места поиска: TYPE `@Name\x` (0); `return: @Name\` (0) |
| t236_h02_result_path | результат с типом-путём | L | места поиска: как t236_g06 |
| t236_i01_result_bare | формал без кандидата и голый @ | R | `@int: p`; `return: @` |
| t236_i02_result_bare_depth2 | голый результат глубины 2 | R | `return: @@` |
| t236_i05_all_places | @ в sizeof, cast и результате | R+L | R: `@int: p`; `return: @`; `(cast: (@) p)`. L: sizeof(@ (0); cast: (const: @ (0) |
| t236_i06_qualifier_group | const-группа места в CODE | L | места поиска: `const: \(` (4); отступ 8 (17, DATA примеров); return: const: (0) |
| t236_i08_formals_not_result | формалы без кандидата | R | `@int: a`; `@int: b`; `return: int` |
| t237_a12_flags_lowered_cast_result | формал, голый @ и cast | R | `@int: p`; `return: @`; `return: (cast: (@) p)` |

Изменённые файлы: part2/rule41-lowering.tsv (таблица), part2/build_rule41.py, part2/build_part2_cards.py,
part2/cards-part2.tsv, part2/scan_contracts.py (поиск), open-questions.md (O-6: R 15, R+L 1, L 4). SHA-256 — ниже.
Расписка -26 (receipt-26.md) заменяется этой. Коммитов нет, вне haiku ничего не менял.

## SHA-256 (receipt-27.md исключён из списка, его хэш — в сообщении)

- bc9b5cc3db1752da2da9e8268a896950a5c47677a9c664342f20c2ebc3898a2f  open-questions.md
- 6819915733377e00aa3c393ee6867ecb369605c4b9efc8ba0b019340547ee227  part2/rule41-lowering.tsv
- 822457d3f6980ff1d0d2c2ce7edc5944a43d0c61bc999541dbe4e90bdecf9454  part2/build_rule41.py
- b224d9a0e69cac3e22be285cb4037b791fcb83055ffd273e2482bac657163b5f  part2/build_part2_cards.py
- b910ae911130c3dd14bde63b946c9f02ba73969ee48ef0835c63374388b98dd6  part2/cards-part2.tsv
- ae6ebd25942706cf312d355de866a52a5563a32bb1b8481543c63ba8b1f36dbb  part2/scan_contracts.py
