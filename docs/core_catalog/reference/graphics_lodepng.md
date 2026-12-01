# graphics:lodepng

[Первичный LMX-каталог](../catalog/graphics_lodepng.lmx) · [Тела LMX](../bindings/graphics_lodepng.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `7b2893e35891`.
Записей: **79**; кандидатов вызова: **76**; scalar prototypes: **0**.

Пакеты: `image`.
CMake: `LMX::lodepng`.

| Категория | Записи |
|---|---:|
| callback | 3 |
| function | 76 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/graphics_lodepng.lmx) описывают все **79** записи этого компонента. Для **76** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
