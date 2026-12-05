# storage_extra:tinycbor

[Первичный LMX-каталог](../catalog/storage_extra_tinycbor.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\binary](../bindings/document.lm2#L18650).

Версия: `CMake project 7.2, library VERSION 0.7.2; pinned snapshot`.
Записей: **105**; кандидатов вызова: **90**; scalar prototypes: **0**.

Пакеты: `document\binary`.
CMake: `LMX::tinycbor`.

| Категория | Записи |
|---|---:|
| callback | 6 |
| function | 43 |
| static_inline | 56 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/storage_extra_tinycbor.lmx) описывают все **105** записи этого компонента. Для **90** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
