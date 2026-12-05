# bundles_extra:ea_libc

[Первичный LMX-каталог](../catalog/bundles_extra_ea_libc.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [math](../bindings/math.lm2#L1271) · [os\memory](../bindings/os.lm2#L5509) · [random](../bindings/random.lm2#L289) · [seq](../bindings/seq.lm2#L2571) · [text](../bindings/text.lm2#L1535) · [text\unicode](../bindings/text.lm2#L10969).

Версия: `snapshot 6f23cc0848d1`.
Записей: **80**; кандидатов вызова: **80**; scalar prototypes: **22**.

Пакеты: `math`, `os\memory`, `random`, `seq`, `text`, `text\unicode`.
CMake: `LMX::ea_libc`.

| Категория | Записи |
|---|---:|
| function | 80 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/bundles_extra_ea_libc.lmx) описывают все **80** записи этого компонента. Для **80** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
