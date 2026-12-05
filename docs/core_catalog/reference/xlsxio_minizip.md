# xlsxio:minizip

[Первичный LMX-каталог](../catalog/xlsxio_minizip.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [archive](../bindings/archive.lm2#L10933).

Версия: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`.
Записей: **77**; кандидатов вызова: **60**; scalar prototypes: **0**.

Пакеты: `archive`.
CMake: `LMX::minizip`.

| Категория | Записи |
|---|---:|
| callback | 10 |
| function | 60 |
| function_macro | 7 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/xlsxio_minizip.lmx) описывают все **77** записи этого компонента. Для **60** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
