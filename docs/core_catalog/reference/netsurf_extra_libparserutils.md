# netsurf_extra:libparserutils

[Первичный LMX-каталог](../catalog/netsurf_extra_libparserutils.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [text\unicode](../bindings/text.lm2#L11393).

Версия: `0.2.5`.
Записей: **57**; кандидатов вызова: **55**; scalar prototypes: **0**.

Пакеты: `text\unicode`.
CMake: `LMX::parserutils`.

| Категория | Записи |
|---|---:|
| callback | 1 |
| function | 53 |
| function_macro | 1 |
| static_inline | 2 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/netsurf_extra_libparserutils.lmx) описывают все **57** записи этого компонента. Для **55** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
