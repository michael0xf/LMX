# numeric_extra:libbf

[Первичный LMX-каталог](../catalog/numeric_extra_libbf.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [number\real](../bindings/number.lm2#L21537).

Версия: `2025-06-03`.
Записей: **162**; кандидатов вызова: **151**; scalar prototypes: **5**.

Пакеты: `number\real`.
CMake: `LMX::libbf`, `LMX::real`.

| Категория | Записи |
|---|---:|
| callback | 2 |
| function | 102 |
| function_macro | 9 |
| static_inline | 49 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/numeric_extra_libbf.lmx) описывают все **162** записи этого компонента. Для **151** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
