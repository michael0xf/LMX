# text_hash_extra:inih

[Первичный LMX-каталог](../catalog/text_hash_extra_inih.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\config](../bindings/document.lm2#L27232).

Версия: `63 in upstream Meson; pinned upstream commit`.
Записей: **7**; кандидатов вызова: **5**; scalar prototypes: **0**.

Пакеты: `document\config`.
CMake: `LMX::inih`.

| Категория | Записи |
|---|---:|
| callback | 2 |
| function | 5 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/text_hash_extra_inih.lmx) описывают все **7** записи этого компонента. Для **5** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
