# media:jo_mpeg

[Первичный LMX-каталог](../catalog/media_jo_mpeg.lmx) · [Тела LMX](../bindings/media_jo_mpeg.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `1.03 (2024-08-15)`.
Записей: **4**; кандидатов вызова: **1**; scalar prototypes: **0**.

Пакеты: `video`.
CMake: `LMX::jo_mpeg`.

| Категория | Записи |
|---|---:|
| function | 1 |
| static_header_function | 3 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_jo_mpeg.lmx) описывают все **4** записи этого компонента. Для **1** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
