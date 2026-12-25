# catalogue-gz: писатели и читатели семи .json.gz в docs/core_catalog

Статус: ЧАСТИЧНО. Поиск по чтению кода, ничего не запускалось. Не выяснено: кто именно пишет каждый файл для пунктов 1, 3 и 5; история коммитов по скриптам (пункт 5) не просмотрена; пересборка байтов (gzip mtime, уровень сжатия) по большинству скриптов не проверена.

HEAD для поиска: 2992f83c6 (локальная копия Mac).

| файл | что найдено как писатель | читатели (неполно) | коммитов в git по файлу |
| --- | --- | --- | --- |
| bindings/argument_help_sources.json.gz | писатель не найден в tools/ и tools/*.py; путь задаёт build_adapter_drafts.py:45 | build_adapter_drafts.py:45; argument_round2_data_network.py:2555,2561; argument_round2_khronos_graphics.py:463; argument_round2_media_utilities.py:2595; argument_round2_numeric_archive.py:167; test_method_source_links.py:84 | 1 (3ac52c2933, 2026-12-14) |
| bindings/external_reference_indexes.json.gz | external_references.py:22 (INDEX_PATH) — писатель не подтверждён, сверить тело скрипта | — | 1 (3ac52c2933, 2026-12-14) |
| bindings/help/implementations.json.gz | implementation_help.py:20 (INDEX) — писатель не подтверждён | — | 2 (последний db72306bd9, 2026-12-25) |
| bindings/help/index.json.gz | писатель не найден по grep (есть только чтение) | build_method_help.py:61,93,178; argument_*_semantics.py; test_argument_semantics.py:17; source_implementations.py:1053; argument_documentation.py:908; external_references.py:315; reading_metadata.py:22 | 1 (3be54a8dc1, 2026-12-25) |
| bindings/index.json.gz | build_c_catalog.py:716 (grouped_index); build_adapter_drafts.py:1124 (index_path) — возможно два писателя, сверить; build_adapter_drafts.py:955 читает предыдущий | build_signatures.py:493,527,542; build_method_help.py:32; reading_metadata.py:186,276 (пишет отчёт, не файл); refresh_readable_types.py:29; native_bindings.py:542; check_native_bindings.py:103; check_signatures.py:218 | 2 (последний db72306bd9, 2026-12-25) |
| catalog_index.json.gz | build_c_catalog.py:735 (write_bytes, gzip.compress, compresslevel=9, mtime=0); add_nnabla_catalog.py:182 (то же) | build_c_catalog.py:782 (сводка) | 1 (30066a184a, 2026-12-15) |
| reading/reference_context.json.gz | писатель не найден; build_reading_pages.py:31 (CONTEXT = INPUT/...) и комментарий :284 указывают на внешний вход | build_reading_pages.py:31 | 1 (3be54a8dc1, 2026-12-25) |

## Что уже видно (по чтению)

- `catalog_index.json.gz`: единственные два писателя с gzip.compress(..., compresslevel=9, mtime=0), то есть детерминированные байты при том же входе. Вход — словарь `index`, его источник в этой заметке не прослежен.
- `bindings/index.json.gz`: поверх старого содержимого пишет build_adapter_drafts.py:955 (читает предыдущий) и :1124 — проверить, создаёт ли он файл с нуля.
- Вход из git или извне: не проверено по каждому файлу. Внешние источники (скачанные библиотеки, сайты) для `external_reference_indexes` и `argument_help_sources` вероятны, но не подтверждены чтением кода.

## Не сделано

- Пункт 1 полностью для `help/index`, `reading/reference_context`, `argument_help_sources`, `external_reference_indexes`, `implementations`.
- Пункт 2 (входы и их наличие в git).
- Пункт 3 (команда пересборки и байты) — по большинству не проверено.
- Пункт 4 (читатели) — список выше неполный.
- Пункт 5 (история коммитов писателей) — не просмотрена.
