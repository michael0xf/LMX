# numeric_extra:imath

[Первичный LMX-каталог](../catalog/numeric_extra_imath.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [number\bigint](../bindings/number.lm2#L9).

Версия: `snapshot b7271d046214`.
Записей: **118**; кандидатов вызова: **118**; scalar prototypes: **0**.

Пакеты: `number\bigint`.
CMake: `LMX::imath`.

| Категория | Записи |
|---|---:|
| function | 108 |
| static_inline | 10 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/numeric_extra_imath.lmx) описывают все **118** записи этого компонента. Для **118** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
