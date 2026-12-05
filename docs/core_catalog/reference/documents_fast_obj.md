# documents:fast_obj

[Первичный LMX-каталог](../catalog/documents_fast_obj.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [image\scene](../bindings/image.lm2#L81375).

Версия: `v1.3`.
Записей: **63**; кандидатов вызова: **3**; scalar prototypes: **0**.

Пакеты: `image\scene`.
CMake: `LMX::fast_obj`.

| Категория | Записи |
|---|---:|
| callback | 4 |
| function | 3 |
| function_macro | 11 |
| static_header_function | 45 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/documents_fast_obj.lmx) описывают все **63** записи этого компонента. Для **3** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
