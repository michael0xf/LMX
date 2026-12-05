# netsurf_extra:libcss

[Первичный LMX-каталог](../catalog/netsurf_extra_libcss.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\css](../bindings/document.lm2#L29000).

Версия: `0.9.2`.
Записей: **215**; кандидатов вызова: **162**; scalar prototypes: **0**.

Пакеты: `document\css`.
CMake: `LMX::css`.

| Категория | Записи |
|---|---:|
| callback | 41 |
| function | 153 |
| function_macro | 12 |
| static_inline | 9 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/netsurf_extra_libcss.lmx) описывают все **215** записи этого компонента. Для **162** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
