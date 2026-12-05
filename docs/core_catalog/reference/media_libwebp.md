# media:libwebp

[Первичный LMX-каталог](../catalog/media_libwebp.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [image](../bindings/image.lm2#L75638).

Версия: `1.6.0`.
Записей: **153**; кандидатов вызова: **148**; scalar prototypes: **5**.

Пакеты: `image`.
CMake: `LMX::webp`, `LMX::webpmux`, `LMX::webpdemux`.

| Категория | Записи |
|---|---:|
| callback | 2 |
| function | 126 |
| function_macro | 3 |
| static_inline | 22 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_libwebp.lmx) описывают все **153** записи этого компонента. Для **148** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
