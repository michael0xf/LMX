# text_hash_extra:libccd

[Первичный LMX-каталог](../catalog/text_hash_extra_libccd.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [geo\collision](../bindings/geo.lm2#L1353).

Версия: `2.0 in upstream CMake; pinned upstream commit`.
Записей: **51**; кандидатов вызова: **38**; scalar prototypes: **0**.

Пакеты: `geo\collision`.
CMake: `LMX::ccd`.

| Категория | Записи |
|---|---:|
| callback | 3 |
| function | 8 |
| function_macro | 9 |
| static_inline | 30 |
| template | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/text_hash_extra_libccd.lmx) описывают все **51** записи этого компонента. Для **38** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
