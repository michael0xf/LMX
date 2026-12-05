# scientific_formats:hdf5

[Первичный LMX-каталог](../catalog/scientific_formats_hdf5.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\hdf5](../bindings/document.lm2#L50922) · [document\table](../bindings/document.lm2#L118303) · [image\hdf5](../bindings/image.lm2#L81933).

Версия: `2.3.0`.
Записей: **1525**; кандидатов вызова: **1047**; scalar prototypes: **0**.

Пакеты: `document\hdf5`, `document\table`, `image\hdf5`.
CMake: `LMX::hdf5`, `LMX::hdf5_hl`, `LMX::scientific_hdf5`.

| Категория | Записи |
|---|---:|
| alias | 39 |
| callback | 122 |
| function | 1047 |
| function_macro | 317 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/scientific_formats_hdf5.lmx) описывают все **1525** записи этого компонента. Для **1047** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
