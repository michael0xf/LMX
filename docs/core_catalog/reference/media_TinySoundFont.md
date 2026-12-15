# media:TinySoundFont

[Исходные декларации](../bindings/source/catalog/media_TinySoundFont.lmx) · [Устройство адаптеров](../CATALOG_FORMAT.ru.md)

Адаптеры: [audio](../bindings/audio.lm2#L14).

Версия: `header v0.9; pinned commit`.
Записей: **109**; кандидатов вызова: **51**; scalar prototypes: **0**.

Пакеты: `audio`.
CMake: `LMX::tinysoundfont`, `LMX::tsf`, `LMX::tml`.

| Категория | Записи |
|---|---:|
| callback | 4 |
| function | 51 |
| function_macro | 6 |
| static_header_function | 47 |
| template | 1 |

[Справка по методам](../bindings/help/media_TinySoundFont.md) содержит аргументы, описание, форму вызова и источники. Методы используют точные нативные типы и непосредственно вызывают `c.*`; исходная опись служит генерации и проверке происхождения. Доступность выбранного C-заголовка, профиля и реализации проверяется при сборке потребителя. Статус полного исполнения LMX: `NOT_RUN`.


## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_TinySoundFont.lmx) описывают все **109** записи этого компонента. Для **51** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Подключённый MIDI reader — 30 ноября 2026

Все семь публичных `tml_*` реализованы отдельным C translation unit в общей библиотеке. Потребитель использует `tml.h` из include directories выбранной CMake-цели: generated view задаёт общий именованный C99 payload для библиотеки и клиента. Исходный vendor header сохранён неизменным.

[TML-профиль, владение списком, timing и ограничения](../../../third_party/lmx_c99_compact/extensions/media/TINY_MIDI_PROFILE.ru.md) описывает проверенные native операции. TinySoundFont использует MIT, а TinyMidiLoader — собственное Zlib-уведомление в `tml.h`; оба сохранены. Native-проверки не подтверждают исполнения LMX: `NOT_RUN`.
