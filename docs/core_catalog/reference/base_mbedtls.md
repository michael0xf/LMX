# base:mbedtls

[Первичный LMX-каталог](../catalog/base_mbedtls.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [crypto](../bindings/crypto.lm2#L10650) · [crypto\certificate](../bindings/crypto.lm2#L582) · [net](../bindings/net.lm2#L31774) · [net\tls](../bindings/net.lm2#L38517) · [random](../bindings/random.lm2#L672).

Версия: `3.6.7`.
Записей: **1347**; кандидатов вызова: **1051**; scalar prototypes: **40**.

Пакеты: `crypto`, `crypto\certificate`, `net`, `net\tls`, `random`.
CMake: `LMX::mbedtls`.

| Категория | Записи |
|---|---:|
| alias | 28 |
| callback | 75 |
| function | 955 |
| function_macro | 193 |
| static_header_function | 29 |
| static_inline | 67 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/base_mbedtls.lmx) описывают все **1347** записи этого компонента. Для **1051** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
