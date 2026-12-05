# scientific_formats:netcdf

[Первичный LMX-каталог](../catalog/scientific_formats_netcdf.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\json](../bindings/document.lm2#L71239) · [document\netcdf](../bindings/document.lm2#L75714) · [seq](../bindings/seq.lm2#L5238).

Версия: `4.10.1`.
Записей: **631**; кандидатов вызова: **514**; scalar prototypes: **0**.

Пакеты: `document\json`, `document\netcdf`, `seq`.
CMake: `LMX::netcdf`.

| Категория | Записи |
|---|---:|
| callback | 85 |
| function | 462 |
| function_macro | 31 |
| static_header_function | 53 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/scientific_formats_netcdf.lmx) описывают все **631** записи этого компонента. Для **514** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Уточнение native-допуска — 30 ноября 2026

В выбранной сборке 3 сохранённых деклараций этого компонента не предоставляют вызываемую реализацию. Они остаются в каталоге с прежними ID и C-сигнатурами; native shim возвращает `LMXC_REVIEW_REQUIRED` и не содержит включаемой ветки вызова недоступной функции.

- `nc_filter_path_query`: `declared_unimplemented`.
- `ncaux_copy_data`: `declared_unimplemented`.
- `ncaux_copy_data_all`: `declared_unimplemented`.

Точные исходные позиции, причины и ссылки на реализацию/выбранный профиль: [реестр допуска](../validation/native_admission_findings_20261130.json). Отсутствие символа в одной библиотеке само по себе не было основанием для этого решения: header-only, macro и платформенные варианты проверялись отдельно. Будущий иной профиль требует собственной проверки. Исполнение LMX остаётся `NOT_RUN`.
