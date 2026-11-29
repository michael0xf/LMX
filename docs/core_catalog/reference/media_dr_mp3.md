# media:dr_mp3

[Первичный LMX-каталог](../catalog/media_dr_mp3.lmx) · [Тела LMX](../bindings/media_dr_mp3.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `0.7.5`.
Записей: **180**; кандидатов вызова: **29**; scalar prototypes: **0**.

Пакеты: `audio`.
CMake: `LMX::dr_mp3`.

| Категория | Записи |
|---|---:|
| callback | 7 |
| function | 29 |
| function_macro | 51 |
| static_header_function | 88 |
| static_inline | 5 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_dr_mp3.lmx) описывают все **180** записи этого компонента. Для **29** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
