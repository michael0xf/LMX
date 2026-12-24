# Профиль перевода всего ядра над join193 (helper, 24 декабря 2026)

Инструмент: `/tmp/k3-coder-fast-j193/generations/b/3/lmx.c`, sha256 в `tool-sha.txt`. Дерево: `/tmp/k3-tree-opus-j193/lmx-dev/kernel-3`. Сэмплер глубины 12 (`SAMPLER_DEPTH=12`), 17 226 выборок. Файлы: `profile.txt` (собственное время), `callees.txt` (вызывающие и вызываемые), `inclusive-top.txt` (включающие доли), `address-callers.txt` (вызывающие таблицы адресов по имени), `estimate.txt` (число вызовов и запросов), `times.txt`.

Перевод: 89,6 с по часам, 88,2 с пользовательского времени, 352 МБ максимальной резидентной памяти, выход 0. Всего вызовов: 3 055 112 089; запросов имени по адресу (`Names_arena_address_lookup`): 115 019 047; узлов (связываний имени записи): 1 470 293.

Доля таблицы адресов в собственном времени (все функции с `address` в имени): 31,45 % (в join189 было 28,09 %).

## Три главные собственные затраты

| # | функция | собственная доля | включающая доля | вызывающие (доля её выборок) | вызываемые (доля её выборок) |
| - | --- | ---: | ---: | --- | --- |
| 1 | `Names_name_index_address_find` | 16,99 % | 17,54 % | `Names_arena_address_row_find` 94,47 %; `…row_held` 4,87 %; `Names_arena_address_lookup` 0,50 % | лист (сама) 96,86 %; `Names_address_to_size_t_hash` 3,14 % |
| 2 | `Names_arena_address_lookup` | 7,84 % | 27,93 % | `Names_arena_slot_lookup` 96,03 %; `Operations_list_node_to_int_usage` 1,06 %; `Fold_list_values_slot_operand_to_int_fol…` 0,48 % | `Names_arena_address_row_find` 71,24 %; лист (сама) 28,05 %; `Names_arena_to_ref_name_index_addresses` 0,39 % |
| 3 | внешний код вне бинарника (libc) | 6,24 % | 9,21 % | нет вызывающего (цепочка кончается) 44,86 %; `Printer_arena_name_word_equals` 10,52 %; цепочка полна, глубже не видно 8,51 %; `L1Text_words_equals` 4,54 %; `Records_arena_description_bytes_alignment` 4,03 % | лист (сам) 67,74 %; `main` 32,26 % |

Следующие по собственной доле: `Records_value_type_of` 5,00 % (включающая 5,00 %); `Walk_lmx_text_to_int_among` 4,22 % (включающая 4,41 %); `L1Unit_lmx_text_to_int_declared` 3,23 %; `Printer_arena_place_field` 2,95 % (по `inclusive.txt` из прогона join189 её включающая доля была 6,49 %, здесь не пересчитывалась).

## Что видно из цифр

- Поиск адреса по имени (1) и запросы таблицы (2) вместе дают около 28 % собственного времени и 27,9 % включающего у самого запроса. Почти весь поиск вызывается из `row_find`, а `row_find` — из `lookup`, то есть запросы идут через одну цепочку.
- Вызывающий запрос таблицы — почти всегда `Names_arena_slot_lookup` (96 %): то есть имя слота.
- Внешний код (3) большей частью вызывается из `Printer_arena_name_word_equals` и `L1Text_words_equals` (сравнение слов), а 44,9 % его выборок не имеют вызывающего в глубине 12 — цепочка кончается внутри библиотеки.

Не проверено: вызывающие и вызываемые глубже 12 кадров не видны (цепочка полна у 8,5 % выборок внешнего кода); включающие доли посчитаны только для `Names_arena_address_lookup`, `Records_value_type_of` и `Walk_lmx_text_to_int_among` (`inclusive-top.txt`).
