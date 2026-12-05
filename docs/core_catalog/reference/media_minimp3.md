# media:minimp3

[Первичный LMX-каталог](../catalog/media_minimp3.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [audio](../bindings/audio.lm2#L59287).

Версия: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`.
Записей: **134**; кандидатов вызова: **23**; scalar prototypes: **0**.

Пакеты: `audio`.
CMake: `LMX::minimp3`.

| Категория | Записи |
|---|---:|
| callback | 4 |
| function | 23 |
| function_macro | 41 |
| static_header_function | 64 |
| static_inline | 2 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_minimp3.lmx) описывают все **134** записи этого компонента. Для **23** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
