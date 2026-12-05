# graphics:nanojpeg

[Первичный LMX-каталог](../catalog/graphics_nanojpeg.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [image](../bindings/image.lm2#L79912).

Версия: `1.3.6 (2026-11-03), SVN r21`.
Записей: **40**; кандидатов вызова: **8**; scalar prototypes: **0**.

Пакеты: `image`.
CMake: `LMX::nanojpeg`.

| Категория | Записи |
|---|---:|
| function | 13 |
| function_macro | 5 |
| static_header_function | 4 |
| static_inline | 18 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/graphics_nanojpeg.lmx) описывают все **40** записи этого компонента. Для **8** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
