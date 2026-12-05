# network_extra:mdns

[Первичный LMX-каталог](../catalog/network_extra_mdns.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [net\discovery](../bindings/net.lm2#L5639).

Версия: `snapshot a569c4759bd4`.
Записей: **51**; кандидатов вызова: **44**; scalar prototypes: **0**.

Пакеты: `net\discovery`.
CMake: `LMX::mdns`.

| Категория | Записи |
|---|---:|
| callback | 1 |
| function_macro | 6 |
| static_inline | 44 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/network_extra_mdns.lmx) описывают все **51** записи этого компонента. Для **44** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
