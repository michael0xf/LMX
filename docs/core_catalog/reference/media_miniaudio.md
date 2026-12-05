# media:miniaudio

[Первичный LMX-каталог](../catalog/media_miniaudio.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [audio](../bindings/audio.lm2#L43170).

Версия: `0.11.26`.
Записей: **3775**; кандидатов вызова: **934**; scalar prototypes: **0**.

Пакеты: `audio`.
CMake: `LMX::miniaudio`.

| Категория | Записи |
|---|---:|
| alias | 9 |
| callback | 402 |
| function | 1297 |
| function_macro | 332 |
| static_header_function | 1052 |
| static_inline | 663 |
| template | 20 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_miniaudio.lmx) описывают все **3775** записи этого компонента. Для **934** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
