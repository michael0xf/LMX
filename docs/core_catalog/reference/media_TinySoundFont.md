# media:TinySoundFont

[Первичный LMX-каталог](../catalog/media_TinySoundFont.lmx) · [Тела LMX](../bindings/media_TinySoundFont.lm3) · [Формат и shim по запросу](../CATALOG_FORMAT.ru.md)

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

Имена легко искать в секции `Entries`; первый элемент вложенного `spec` даёт индекс полной C-сигнатуры в `Signatures` (таблицы сгруппированы по 32 записи; формула поиска описана в формате). Все исходные позиции и варианты сохранены. Компонентные таблицы являются DATA, а не аргументами callable. Статус LMX runtime: `NOT_RUN`.

Для одной функции: `python3 tools/build_c_catalog.py --catalog-root . --emit-shim <capi_id> --shim-output /tmp/lmx_one.c` (из `docs/core_catalog`).

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/media_TinySoundFont.lmx) описывают все **109** записи этого компонента. Для **51** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. `C99Typed_<capi_id>\invoke` строит точный позиционный запрос и использует прежний `C99Calls_...` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.

## Подключённый MIDI reader — 30 ноября 2026

Все семь публичных `tml_*` реализованы отдельным C translation unit в общей библиотеке. Потребитель использует `tml.h` из include directories выбранной CMake-цели: generated view задаёт общий именованный C99 payload для библиотеки и клиента. Исходный vendor header сохранён неизменным.

[TML-профиль, владение списком, timing и ограничения](../../../third_party/lmx_c99_compact/extensions/media/TINY_MIDI_PROFILE.ru.md) описывает проверенные native операции. TinySoundFont использует MIT, а TinyMidiLoader — собственное Zlib-уведомление в `tml.h`; оба сохранены. Native-проверки не подтверждают исполнения LMX: `NOT_RUN`.
