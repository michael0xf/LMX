# databases:hiredis

[Первичный LMX-каталог](../catalog/databases_hiredis.lmx) · [Тела LMX](../bindings/databases_hiredis.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `v1.5.1`.
Записей: **488**; кандидатов вызова: **283**; scalar prototypes: **2**.

Пакеты: `db\redis`.
CMake: `LMX::hiredis`.

| Категория | Записи |
|---|---:|
| alias | 4 |
| callback | 34 |
| function | 164 |
| function_macro | 54 |
| static_header_function | 105 |
| static_inline | 124 |
| template | 3 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/databases_hiredis.lmx) описывают все **488** записи этого компонента. Для **283** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Очистка состава 2026-11-30

Пять записей адаптера Qt на C++ исключены вместе с его исходным заголовком. Сохранившиеся C API, их сигнатуры, идентификаторы и типизированные планы не изменены. Текущий состав и точные проверки приведены в [отчёте очистки](../validation/vendor_pruning_catalog_20261130.json).
