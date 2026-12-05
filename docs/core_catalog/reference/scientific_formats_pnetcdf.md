# scientific_formats:pnetcdf

[Первичный LMX-каталог](../catalog/scientific_formats_pnetcdf.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\netcdf](../bindings/document.lm2#L93103).

Версия: `1.15.1`.
Записей: **925**; кандидатов вызова: **924**; scalar prototypes: **0**.

Пакеты: `document\netcdf`.
CMake: `LMX::pnetcdf`.

| Категория | Записи |
|---|---:|
| function | 924 |
| function_macro | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/scientific_formats_pnetcdf.lmx) описывают все **925** записи этого компонента. Для **924** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
