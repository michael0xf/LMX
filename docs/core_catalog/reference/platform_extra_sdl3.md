# platform_extra:sdl3

[Исходные декларации](../bindings/source/catalog/platform_extra_sdl3.lmx) · [Устройство адаптеров](../CATALOG_FORMAT.ru.md)

Адаптеры: [audio](../bindings/audio.lm2#L51449) · [code\test](../bindings/code.lm2#L2325) · [document\binary](../bindings/document.lm2#L14374) · [fs](../bindings/fs.lm2#L2685) · [hash](../bindings/hash.lm2#L524) · [image](../bindings/image.lm2#L66063) · [image\capture](../bindings/image.lm2#L1328) · [image\gpu](../bindings/image.lm2#L2277) · [io](../bindings/io.lm2#L3681) · [io\device](../bindings/io.lm2#L5) · [io\input](../bindings/io.lm2#L370) · [math](../bindings/math.lm2#L35011) · [os](../bindings/os.lm2#L5428) · [os\memory](../bindings/os.lm2#L4280) · [os\thread](../bindings/os.lm2#L9600) · [os\time](../bindings/os.lm2#L11355) · [random](../bindings/random.lm2#L2802) · [sensor](../bindings/sensor.lm2#L745) · [seq](../bindings/seq.lm2#L4269) · [text](../bindings/text.lm2#L7179) · [text\unicode](../bindings/text.lm2#L9757) · [ui](../bindings/ui.lm2#L9059) · [ui\window](../bindings/ui.lm2#L12196).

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

[Справка по методам](../bindings/help/platform_extra_sdl3.md) содержит аргументы, описание, форму вызова и источники. Методы используют точные нативные типы и непосредственно вызывают `c.*`; исходная опись служит генерации и проверке происхождения. Доступность выбранного C-заголовка, профиля и реализации проверяется при сборке потребителя. Статус полного исполнения LMX: `NOT_RUN`.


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
