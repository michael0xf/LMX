# text_hash_extra:isocline

[Первичный LMX-каталог](../catalog/text_hash_extra_isocline.lmx) · [Тела LMX](../bindings/text_hash_extra_isocline.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Версия: `1.1.0`.
Записей: **92**; кандидатов вызова: **85**; scalar prototypes: **8**.

Пакеты: `ui\terminal`.
CMake: `LMX::isocline`.

| Категория | Записи |
|---|---:|
| callback | 7 |
| function | 85 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/text_hash_extra_isocline.lmx) описывают все **92** записи этого компонента. Для **85** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
