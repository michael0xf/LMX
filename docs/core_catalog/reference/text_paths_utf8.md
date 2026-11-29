# text_paths:utf8

[Первичный LMX-каталог](../catalog/text_paths_utf8.lmx) · [Тела LMX](../bindings/text_paths_utf8.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `pre-ai`.
Записей: **41**; кандидатов вызова: **40**; scalar prototypes: **0**.

Пакеты: `text`.
CMake: `LMX::utf8_headers`.

| Категория | Записи |
|---|---:|
| function | 40 |
| function_macro | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/text_paths_utf8.lmx) описывают все **41** записи этого компонента. Для **40** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
