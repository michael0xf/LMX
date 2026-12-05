# bundles_extra:cute_tiled

[Первичный LMX-каталог](../catalog/bundles_extra_cute_tiled.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\map](../bindings/document.lm2#L79591).

Версия: `1.06`.
Записей: **97**; кандидатов вызова: **9**; scalar prototypes: **1**.

Пакеты: `document\map`.
CMake: `LMX::cute_tiled`.

| Категория | Записи |
|---|---:|
| function | 27 |
| function_macro | 31 |
| static_header_function | 35 |
| static_inline | 4 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/bundles_extra_cute_tiled.lmx) описывают все **97** записи этого компонента. Для **9** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
