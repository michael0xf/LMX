# documents:cgltf

[Первичный LMX-каталог](../catalog/documents_cgltf.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [image\scene](../bindings/image.lm2#L80689).

Версия: `v1.15`.
Записей: **206**; кандидатов вызова: **39**; scalar prototypes: **0**.

Пакеты: `image\scene`.
CMake: `LMX::cgltf`.

| Категория | Записи |
|---|---:|
| callback | 4 |
| function | 39 |
| function_macro | 20 |
| static_header_function | 143 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/documents_cgltf.lmx) описывают все **206** записи этого компонента. Для **39** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
