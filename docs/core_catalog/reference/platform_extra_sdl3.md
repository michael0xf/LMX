# platform_extra:sdl3

[Первичный LMX-каталог](../catalog/platform_extra_sdl3.lmx) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

Адаптеры: [audio](../bindings/audio.lm2#L68605) · [code\test](../bindings/code.lm2#L2944) · [document\binary](../bindings/document.lm2#L20745) · [fs](../bindings/fs.lm2#L4010) · [hash](../bindings/hash.lm2#L687) · [image](../bindings/image.lm2#L90609) · [image\capture](../bindings/image.lm2#L1790) · [image\gpu](../bindings/image.lm2#L3117) · [io](../bindings/io.lm2#L4874) · [io\device](../bindings/io.lm2#L12) · [io\input](../bindings/io.lm2#L471) · [math](../bindings/math.lm2#L50477) · [os](../bindings/os.lm2#L8278) · [os\memory](../bindings/os.lm2#L6560) · [os\thread](../bindings/os.lm2#L14638) · [os\time](../bindings/os.lm2#L17001) · [random](../bindings/random.lm2#L4964) · [sensor](../bindings/sensor.lm2#L1023) · [seq](../bindings/seq.lm2#L6017) · [text](../bindings/text.lm2#L9185) · [text\unicode](../bindings/text.lm2#L12802) · [ui](../bindings/ui.lm2#L12913) · [ui\window](../bindings/ui.lm2#L17483).

Версия: `3.4.20`.
Записей: **9217**; кандидатов вызова: **4731**; scalar prototypes: **110**.

Пакеты: `audio`, `code\test`, `document\binary`, `fs`, `hash`, `image`, `image\capture`, `image\gpu`, `io`, `io\device`, `io\input`, `math`, `os`, `os\memory`, `os\thread`, `os\time`, `random`, `sensor`, `seq`, `text`, `text\unicode`, `ui`, `ui\window`.
CMake: `LMX::sdl3`, `SDL3::SDL3-static`.

| Категория | Записи |
|---|---:|
| alias | 301 |
| callback | 4004 |
| function | 4723 |
| function_macro | 164 |
| static_inline | 22 |
| template | 3 |

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/platform_extra_sdl3.lmx) описывают все **9217** записи этого компонента. Для **4731** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Условия профиля сборки 2026-11-30

При `LMX_HEADLESS=OFF` действует выбранный нативный video-профиль.
При `LMX_HEADLESS=ON` сохраняются audio, events, threads и CPU surfaces;
подсистемы video, render, GPU, camera, dialog и tray отключены. Операция,
которой нужна отключённая подсистема, в этом профиле недоступна. Один только
экспорт общего C-символа или наличие его объявления не подтверждает
доступность соответствующей операции.

Точные условия и ограничения сохранены в `component.profile_availability`,
`component.selected_profile` и `component.availability_notes` первичного
LMX-каталога, а также в `catalog_summary.json`. Полный census C-заголовков
сохраняется; допуск конкретного вызова требует выбранной подсистемы и backend.
