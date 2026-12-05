# platform_extra:apr

[Первичный LMX-каталог](../catalog/platform_extra_apr.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [document\binary](../bindings/document.lm2#L31) · [fs](../bindings/fs.lm2#L6) · [net](../bindings/net.lm2#L34) · [net\event](../bindings/net.lm2#L11620) · [os](../bindings/os.lm2#L19) · [os\memory](../bindings/os.lm2#L4007) · [os\thread](../bindings/os.lm2#L10259) · [os\time](../bindings/os.lm2#L16656) · [random](../bindings/random.lm2#L11) · [seq](../bindings/seq.lm2#L9) · [text](../bindings/text.lm2#L12).

Версия: `1.7.6`.
Записей: **756**; кандидатов вызова: **558**; scalar prototypes: **0**.

Пакеты: `document\binary`, `fs`, `net`, `net\event`, `os`, `os\memory`, `os\thread`, `os\time`, `random`, `seq`, `text`.
CMake: `LMX::apr`.

| Категория | Записи |
|---|---:|
| alias | 10 |
| callback | 15 |
| function | 559 |
| function_macro | 166 |
| template | 6 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/platform_extra_apr.lmx) описывают все **756** записи этого компонента. Для **558** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
