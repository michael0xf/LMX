# numeric_extra:pcg-c

[Первичный LMX-каталог](../catalog/numeric_extra_pcg_c.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [random](../bindings/random.lm2#L782).

Версия: `snapshot 83252d9c23df`.
Записей: **324**; кандидатов вызова: **251**; scalar prototypes: **0**.

Пакеты: `random`.
CMake: `LMX::pcg`.

| Категория | Записи |
|---|---:|
| alias | 72 |
| function | 13 |
| function_macro | 1 |
| static_inline | 238 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/numeric_extra_pcg_c.lmx) описывают все **324** записи этого компонента. Для **251** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
