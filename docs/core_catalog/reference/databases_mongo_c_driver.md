# databases:mongo_c_driver

[Первичный LMX-каталог](../catalog/databases_mongo_c_driver.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [db\document](../bindings/db.lm2#L1008) · [document\bson](../bindings/document.lm2#L23631).

Версия: `2.5.9`.
Записей: **2466**; кандидатов вызова: **1258**; scalar prototypes: **2**.

Пакеты: `db\document`, `document\bson`.
CMake: `LMX::bson`, `LMX::mongoc`.

| Категория | Записи |
|---|---:|
| alias | 1 |
| callback | 94 |
| function | 1991 |
| function_macro | 247 |
| static_inline | 123 |
| template | 10 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/databases_mongo_c_driver.lmx) описывают все **2466** записи этого компонента. Для **1258** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
