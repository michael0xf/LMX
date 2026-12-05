# netsurf_extra:libsvgtiny

[Первичный LMX-каталог](../catalog/netsurf_extra_libsvgtiny.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [image\svg](../bindings/image.lm2#L96747).

Версия: `0.1.8`.
Записей: **7**; кандидатов вызова: **3**; scalar prototypes: **0**.

Пакеты: `image\svg`.
CMake: `LMX::svgtiny`.

| Категория | Записи |
|---|---:|
| function | 3 |
| function_macro | 4 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/netsurf_extra_libsvgtiny.lmx) описывают все **7** записи этого компонента. Для **3** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
