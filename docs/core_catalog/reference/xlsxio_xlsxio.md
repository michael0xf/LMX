# xlsxio:xlsxio

[Первичный LMX-каталог](../catalog/xlsxio_xlsxio.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\sheet](../bindings/document.lm2#L117544).

Версия: `0.2.37`.
Записей: **40**; кандидатов вызова: **35**; scalar prototypes: **0**.

Пакеты: `document\sheet`.
CMake: `LMX::xlsxio_read`, `LMX::xlsxio_write`.

| Категория | Записи |
|---|---:|
| callback | 3 |
| function | 35 |
| function_macro | 2 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/xlsxio_xlsxio.lmx) описывают все **40** записи этого компонента. Для **35** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
