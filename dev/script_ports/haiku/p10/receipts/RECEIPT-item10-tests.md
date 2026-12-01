# Расписка: программа проверки пункта 10 на LMX (замена python-теста)

Программа: `normalize_lmx_closers_test.lm2` (ядро как у CLI + `test_parts/30_test_driver.lm2` + таблица `test_parts/31_test_cases.lm2`, сборка `app/build_p10_test.ps1`).

- `normalize_lmx_closers_test.lm2`, SHA-256 `d9d1de19bd18b2450f33f6572c2739c5c0457a8c646769cd7474078723430123`
- `normalize_lmx_closers_test.exe`, SHA-256 `28a89fb1347ced460a4bcf621ad5dc7c86bc3a87db9443358074a75ae2109544`
- Данные `tests-publish/cases/`: 176 файлов (44 случая × `.in`, `.out`, `.records`, `.warnings`), дерево SHA-256 `db82563175dbf0b56db6a615504caae72597531c6ac617d328ea7c0730fb9a5e`
- Карта случаев: `tests-publish/cases-map.txt` (суффикса `.md` нет; `.in`, `.out`, `.records`, `.warnings` не входят в список суффиксов нормализатора `.lmx .lm1 .lm2 .lm3 .md`)

Команда (вместо строки 42 `NORMALIZE_LMX_CLOSERS.md`):

    docs/tools/tests/normalize_lmx_closers/test_normalize_lmx_closers.exe docs/tools/tests/normalize_lmx_closers/cases

Коды: 0 и строка `normalize_lmx_closers: 44 cases passed`; 1 и `FAIL <случай>: <причина>` в stderr на первом провале; 2 при неверных аргументах или нечитаемом файле.

## Что проверяется в каждом случае

1. Число удалений равно числу из теста (где тест его утверждает).
2. `projection_equal` истинно (для `.lmx`: статус ядра и флаг проекции; для Markdown: общий флаг по блокам).
3. Список удалённых закрывателей побайтово равен отчёту эталона: строки, закрыватель, причина (`.records`). Для Markdown это записи всех блоков в одном списке.
4. Предупреждения (`preserved_code_unit`) побайтово равны отчёту эталона (`.warnings`).
5. Вывод побайтово равен эталонному (`.out`).
6. Повторный проход `.lmx` ничего не удаляет и не меняет текст (как в `check_case`).

Проверки 25 тестов эталона: 25 методов, 44 вызова `check_case`/`normalize_*` (включая 15 подтестов пробелов). Числа и тексты взяты из эталона: ожидаемые данные получены эталонной функцией; юнит-тесты эталона проходят (25 из 25).

## Соответствие: тест эталона -> случаи программы

| тест эталона | случаи программы |
| --- | --- |
| `test_anonymous_group_marker_stays` | `03_anonymous_group_marker_stays` |
| `test_blank_closes` | `05_blank_closes` |
| `test_canonical_dotted_cut_still_normalizes` | `42_canonical_dotted_cut` |
| `test_cascaded_eof` | `34_cascaded_eof` |
| `test_checked_named_close` | `26_checked_named_close` |
| `test_column_zero_joined_dot_token_is_conservative` | `40_column_zero_joined_dot_token_1`, `41_column_zero_joined_dot_token_2` |
| `test_comment_is_not_blank_boundary` | `37_comment_is_not_blank_boundary` |
| `test_comment_survives` | `33_comment_survives` |
| `test_crlf_preserved` | `38_crlf_preserved` |
| `test_eof_closes` | `04_eof_closes` |
| `test_literals_are_payload` | `28_literals_payload_1`, `29_literals_payload_2`, `30_literals_payload_3` |
| `test_markdown_non_lmx_outer_fence_is_not_reentered` | `44_markdown_non_lmx_outer_fence` |
| `test_markdown_rule_and_other_languages_unchanged` | `43_markdown_rule_and_other_languages` |
| `test_mix_left_to_real_parser` | `39_mix_left_to_real_parser` |
| `test_multilevel_cut_stays` | `02_multilevel_cut_stays` |
| `test_multilevel_named_cut_stays` | `35_multilevel_named_cut_stays` |
| `test_one_level` | `01_one_level` |
| `test_only_spaces_and_tabs_form_a_blank_physical_line` | `06_blank_line_n_t`, `07_blank_line_n_xa0`, `08_blank_line_n_x85`, `09_blank_line_n_u2028`, `10_blank_line_n_x0c`, `11_blank_line_r_t`, `12_blank_line_r_xa0`, `13_blank_line_r_x85`, `14_blank_line_r_u2028`, `15_blank_line_r_x0c`, `16_blank_line_r_n_t`, `17_blank_line_r_n_xa0`, `18_blank_line_r_n_x85`, `19_blank_line_r_n_u2028`, `20_blank_line_r_n_x0c` |
| `test_paired_form_conservatively_preserved` | `36_paired_form_conservatively_preserved` |
| `test_raw_block_and_comment_are_payload` | `31_raw_block_payload`, `32_star_block_payload` |
| `test_root_comment_without_blank_does_not_replace_multilevel_cut` | `25_root_comment_without_blank` |
| `test_root_cutter_before_exactly_one_blank_with_comments` | `23_root_cutter_one_blank_with_comments` |
| `test_root_cutter_with_comments_before_eof` | `24_root_cutter_with_comments_before_eof` |
| `test_unicode_separator_is_payload_in_comments_literals_and_markdown` | `21_unicode_separator_payload`, `22_unicode_separator_markdown` |
| `test_unknown_end_target_stays` | `27_unknown_end_target_stays` |

## Проверки на сломанных копиях (в песочнице)

- Хороший прогон: код 0, строка `normalize_lmx_closers: 44 cases passed`, stderr пуст.
- Два аргумента, без аргументов, отсутствующий каталог: код 2.
- Испорчен `.out` случая 03: код 1, первый провал `03_anonymous_group_marker_stays`, позже ничего.
- Испорчены `.records` случая `checked_named_close`: код 1, первый провал `26_checked_named_close` (записи).
- Испорчены `.warnings` случая `mix_left_to_real_parser`: код 1, первый провал `39_mix_left_to_real_parser` (предупреждения).
- Отсутствует `.in` случая 12: код 2, `FAIL 12_blank_line_r_xa0: input cannot be read`.

Программа и CLI используют одно ядро (части 10–14 и помощники), CLI-исходник `normalize_lmx_closers.lm2` (SHA-256 из расписки пункта 10) не изменён.
