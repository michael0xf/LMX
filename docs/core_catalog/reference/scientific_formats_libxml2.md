# scientific_formats:libxml2

[Первичный LMX-каталог](../catalog/scientific_formats_libxml2.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\html](../bindings/document.lm2#L66699) · [document\schema](../bindings/document.lm2#L103572) · [document\xml](../bindings/document.lm2#L107336) · [document\xpath](../bindings/document.lm2#L125862).

Версия: `2.15.4`.
Записей: **1574**; кандидатов вызова: **1380**; scalar prototypes: **72**.

Пакеты: `document\html`, `document\schema`, `document\xml`, `document\xpath`.
CMake: `LMX::libxml2`.

| Категория | Записи |
|---|---:|
| alias | 9 |
| callback | 90 |
| function | 1406 |
| function_macro | 69 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/scientific_formats_libxml2.lmx) описывают все **1574** записи этого компонента. Для **1380** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
