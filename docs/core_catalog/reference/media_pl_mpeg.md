# media:pl_mpeg

[Первичный LMX-каталог](../catalog/media_pl_mpeg.lmx) · [Тела LMX](../bindings/media_pl_mpeg.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `c871f2be022ece7ef4f64230b4fb8e1fb9eb6023`.
Записей: **149**; кандидатов вызова: **88**; scalar prototypes: **0**.

Пакеты: `video`.
CMake: `LMX::pl_mpeg`.

| Категория | Записи |
|---|---:|
| callback | 5 |
| function | 134 |
| function_macro | 9 |
| static_inline | 1 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_pl_mpeg.lmx) описывают все **149** записи этого компонента. Для **88** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
