# numeric_extra:libfixmath

[Первичный LMX-каталог](../catalog/numeric_extra_libfixmath.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [number\fixed](../bindings/number.lm2#L14858).

Версия: `snapshot aa19cbf9142c`.
Записей: **54**; кандидатов вызова: **48**; scalar prototypes: **0**.

Пакеты: `number\fixed`.
CMake: `LMX::fixmath`.

| Категория | Записи |
|---|---:|
| function | 32 |
| function_macro | 5 |
| static_inline | 16 |
| template | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/numeric_extra_libfixmath.lmx) описывают все **54** записи этого компонента. Для **48** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
