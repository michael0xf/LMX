# platform_extra:apr_util

[Первичный LMX-каталог](../catalog/platform_extra_apr_util.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [crypto](../bindings/crypto.lm2#L105) · [db](../bindings/db.lm2#L11) · [db\redis](../bindings/db.lm2#L20104) · [db\sql](../bindings/db.lm2#L26258) · [document\binary](../bindings/document.lm2#L417) · [document\xml](../bindings/document.lm2#L118823) · [hash](../bindings/hash.lm2#L6) · [net](../bindings/net.lm2#L1046) · [os](../bindings/os.lm2#L1862) · [os\memory](../bindings/os.lm2#L5274) · [os\thread](../bindings/os.lm2#L12489) · [os\time](../bindings/os.lm2#L16911) · [random](../bindings/random.lm2#L218) · [seq](../bindings/seq.lm2#L956) · [text\search](../bindings/text.lm2#L10136) · [text\unicode](../bindings/text.lm2#L10824).

Версия: `1.6.6`.
Записей: **405**; кандидатов вызова: **315**; scalar prototypes: **0**.

Пакеты: `crypto`, `db`, `db\redis`, `db\sql`, `document\binary`, `document\xml`, `hash`, `net`, `os`, `os\memory`, `os\thread`, `os\time`, `random`, `seq`, `text\search`, `text\unicode`.
CMake: `LMX::apr_util`.

| Категория | Записи |
|---|---:|
| callback | 16 |
| function | 315 |
| function_macro | 66 |
| template | 8 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/platform_extra_apr_util.lmx) описывают все **405** записи этого компонента. Для **315** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
