# acoustic:jansson

[Первичный LMX-каталог](../catalog/acoustic_jansson.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\json](../bindings/document.lm2#L69502).

Версия: `2.15.1`.
Записей: **125**; кандидатов вызова: **98**; scalar prototypes: **2**.

Пакеты: `document\json`.
CMake: `LMX::jansson`.

| Категория | Записи |
|---|---:|
| callback | 5 |
| function | 83 |
| function_macro | 22 |
| static_inline | 15 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/acoustic_jansson.lmx) описывают все **125** записи этого компонента. Для **98** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
