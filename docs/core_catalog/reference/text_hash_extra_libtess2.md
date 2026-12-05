# text_hash_extra:libtess2

[Первичный LMX-каталог](../catalog/text_hash_extra_libtess2.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [geo\tessellation](../bindings/geo.lm2#L6297).

Версия: `1.0.3; pinned upstream commit`.
Записей: **15**; кандидатов вызова: **11**; scalar prototypes: **0**.

Пакеты: `geo\tessellation`.
CMake: `LMX::tess2`.

| Категория | Записи |
|---|---:|
| callback | 3 |
| function | 11 |
| function_macro | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/text_hash_extra_libtess2.lmx) описывают все **15** записи этого компонента. Для **11** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
