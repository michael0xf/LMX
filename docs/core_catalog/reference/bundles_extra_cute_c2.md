# bundles_extra:cute_c2

[Первичный LMX-каталог](../catalog/bundles_extra_cute_c2.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [geo\collision](../bindings/geo.lm2#L4).

Версия: `1.10`.
Записей: **116**; кандидатов вызова: **81**; scalar prototypes: **0**.

Пакеты: `geo\collision`.
CMake: `LMX::cute_c2`.

| Категория | Записи |
|---|---:|
| function | 37 |
| function_macro | 12 |
| static_header_function | 7 |
| static_inline | 60 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/bundles_extra_cute_c2.lmx) описывают все **116** записи этого компонента. Для **81** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
