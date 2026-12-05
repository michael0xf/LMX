# netsurf_extra:libhubbub

[Первичный LMX-каталог](../catalog/netsurf_extra_libhubbub.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\html](../bindings/document.lm2#L66542).

Версия: `0.3.8`.
Записей: **28**; кандидатов вызова: **8**; scalar prototypes: **0**.

Пакеты: `document\html`.
CMake: `LMX::hubbub`.

| Категория | Записи |
|---|---:|
| callback | 20 |
| function | 8 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/netsurf_extra_libhubbub.lmx) описывают все **28** записи этого компонента. Для **8** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
