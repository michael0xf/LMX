# postgresql:postgresql-libpq

[Первичный LMX-каталог](../catalog/postgresql_postgresql_libpq.lmx) · [Тела LMX](../bindings/postgresql_postgresql_libpq.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `18.7`.
Записей: **203**; кандидатов вызова: **193**; scalar prototypes: **6**.

Пакеты: `db\sql`.
CMake: `LMX::pq`, `LMX::libpq`.

| Категория | Записи |
|---|---:|
| callback | 8 |
| function | 193 |
| function_macro | 2 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/postgresql_postgresql_libpq.lmx) описывают все **203** записи этого компонента. Для **193** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
