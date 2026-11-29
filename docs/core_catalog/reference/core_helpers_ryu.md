# core_helpers:ryu

[Первичный LMX-каталог](../catalog/core_helpers_ryu.lmx) · [Тела LMX](../bindings/core_helpers_ryu.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `pinned snapshot 2026-02-09 (upstream CMake version 2.0)`.
Записей: **12**; кандидатов вызова: **12**; scalar prototypes: **0**.

Пакеты: `text`.
CMake: `LMX::ryu`.

| Категория | Записи |
|---|---:|
| function | 12 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/core_helpers_ryu.lmx) описывают все **12** записи этого компонента. Для **12** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
