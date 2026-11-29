# control_extra:lwip

[Первичный LMX-каталог](../catalog/control_extra_lwip.lmx) · [Тела LMX](../bindings/control_extra_lwip.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `2.2.2 development snapshot (header 2.2.2, exact commit below)`.
Записей: **1256**; кандидатов вызова: **505**; scalar prototypes: **24**.

Пакеты: `net`.
CMake: `LMX::lwip`.

| Категория | Записи |
|---|---:|
| alias | 20 |
| callback | 35 |
| function | 505 |
| function_macro | 692 |
| template | 4 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/control_extra_lwip.lmx) описывают все **1256** записи этого компонента. Для **505** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
