# base:wavelib

[Первичный LMX-каталог](../catalog/base_wavelib.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [math\transform](../bindings/math.lm2#L54210).

Версия: `snapshot 2025-12-12`.
Записей: **69**; кандидатов вызова: **69**; scalar prototypes: **1**.

Пакеты: `math\transform`.
CMake: `LMX::wavelib`.

| Категория | Записи |
|---|---:|
| function | 69 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/base_wavelib.lmx) описывают все **69** записи этого компонента. Для **69** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Уточнение native-допуска — 30 ноября 2026

В выбранной сборке 12 сохранённых деклараций этого компонента не предоставляют вызываемую реализацию. Они остаются в каталоге с прежними ID и C-сигнатурами; native shim возвращает `LMXC_REVIEW_REQUIRED` и не содержит включаемой ветки вызова недоступной функции.

- `denoise`: `declared_unimplemented`.
- `denoise_free`: `declared_unimplemented`.
- `denoise_init`: `declared_unimplemented`.
- `getDWTRecCoeff`: `declared_unimplemented`.
- `mad`: `declared_unimplemented`.
- `modwtshrink`: `declared_unimplemented`.
- `setDenoiseMethod`: `declared_unimplemented`.
- `setDenoiseParameters`: `declared_unimplemented`.
- `setDenoiseWTExtension`: `declared_unimplemented`.
- `setDenoiseWTMethod`: `declared_unimplemented`.
- `sureshrink`: `declared_unimplemented`.
- `visushrink`: `declared_unimplemented`.

Точные исходные позиции, причины и ссылки на реализацию/выбранный профиль: [реестр допуска](../validation/native_admission_findings_20261130.json). Отсутствие символа в одной библиотеке само по себе не было основанием для этого решения: header-only, macro и платформенные варианты проверялись отдельно. Будущий иной профиль требует собственной проверки. Исполнение LMX остаётся `NOT_RUN`.
