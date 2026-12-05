# graphics:sokol

[Первичный LMX-каталог](../catalog/graphics_sokol.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [image\gpu](../bindings/image.lm2#L62738).

Версия: `09558a100857`.
Записей: **2293**; кандидатов вызова: **448**; scalar prototypes: **4**.

Пакеты: `image\gpu`.
CMake: `LMX::sokol`.

| Категория | Записи |
|---|---:|
| callback | 134 |
| function | 1689 |
| function_macro | 64 |
| static_header_function | 244 |
| static_inline | 126 |
| template | 36 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/graphics_sokol.lmx) описывают все **2293** записи этого компонента. Для **448** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Условия профиля сборки 2026-11-30

При `LMX_HEADLESS=OFF` renderer API требует выбранного backend и его SDK.
При `LMX_HEADLESS=ON` цели `LMX::sokol`, `LMX::sokol_glcore`,
`LMX::sokol_gles3`, `LMX::sokol_vulkan` отсутствуют. Остаётся
`LMX::sokol_headers`; наличие заголовков не предоставляет реализации renderer.
Черновик вызова renderer допускается только при наличии соответствующей
нативной цели в выбранном профиле.

Точные условия сохранены в `component.profile_availability` первичного
LMX-каталога и в `catalog_summary.json`. Индекс сохраняет описания исходного
API, а не обещание доступности каждой операции в любом профиле.
