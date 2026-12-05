# bundles_extra:gb

[Первичный LMX-каталог](../catalog/bundles_extra_gb.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\config](../bindings/document.lm2#L30149) · [fs](../bindings/fs.lm2#L2496) · [hash](../bindings/hash.lm2#L500) · [os](../bindings/os.lm2#L2366) · [os\memory](../bindings/os.lm2#L5686) · [os\path](../bindings/os.lm2#L7912) · [os\thread](../bindings/os.lm2#L13691) · [os\time](../bindings/os.lm2#L16975) · [random](../bindings/random.lm2#L334) · [seq](../bindings/seq.lm2#L2683) · [text](../bindings/text.lm2#L3684) · [text\unicode](../bindings/text.lm2#L11236).

Версия: `gb.h 0.33 + gb_ini.h 0.93`.
Записей: **585**; кандидатов вызова: **294**; scalar prototypes: **0**.

Пакеты: `document\config`, `fs`, `hash`, `os`, `os\memory`, `os\path`, `os\thread`, `os\time`, `random`, `seq`, `text`, `text\unicode`.
CMake: `LMX::gb`.

| Категория | Записи |
|---|---:|
| callback | 35 |
| function | 422 |
| function_macro | 102 |
| static_inline | 11 |
| template | 15 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/bundles_extra_gb.lmx) описывают все **585** записи этого компонента. Для **294** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
