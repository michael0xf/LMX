# channel_codes:libcorrect

[Первичный LMX-каталог](../catalog/channel_codes_libcorrect.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [code\channel](../bindings/code.lm2#L9).

Версия: `pinned snapshot 2026-02-04; upstream has no release/tag`.
Записей: **42**; кандидатов вызова: **42**; scalar prototypes: **1**.

Пакеты: `code\channel`.
CMake: `LMX::correct`, `LMX::correct_fec`.

| Категория | Записи |
|---|---:|
| function | 41 |
| static_inline | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/channel_codes_libcorrect.lmx) описывают все **42** записи этого компонента. Для **42** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
