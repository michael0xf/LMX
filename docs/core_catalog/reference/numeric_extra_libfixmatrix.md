# numeric_extra:libfixmatrix

[Исходные декларации](../bindings/source/catalog/numeric_extra_libfixmatrix.lmx) · [Устройство адаптеров](../CATALOG_FORMAT.ru.md)

Адаптеры: [math\linear](../bindings/math.lm2#L33097).

Версия: `snapshot a8d583e4fe1f`.
Записей: **53**; кандидатов вызова: **53**; scalar prototypes: **0**.

Пакеты: `math\linear`.
CMake: `LMX::fixmatrix`.

| Категория | Записи |
|---|---:|
| function | 51 |
| static_inline | 2 |

[Справка по методам](../bindings/help/numeric_extra_libfixmatrix.md) содержит аргументы, описание, форму вызова и источники. Методы используют точные нативные типы и непосредственно вызывают `c.*`; исходная опись служит генерации и проверке происхождения. Доступность выбранного C-заголовка, профиля и реализации проверяется при сборке потребителя. Статус полного исполнения LMX: `NOT_RUN`.


## Матричный профиль — проверка 2026-11-28

`mf16`: Q16.16, padded row-major, build max default8. `void` методы диагностируются по errors; QR/solve full-column-rank, solve принимает Q,R,B. C host probe подтвердил overflow flag.

[Точные ограничения, альтернативы и существующее подключение](../matrix/README.ru.md#fixed) · [LMX-профили и ссылки на CODE](../matrix/backend_profiles.lmx) · [Результаты ограниченных native-проб](../matrix/validation_report.json).

Статус `[op]`/LMX runtime остаётся `NOT_RUN`; native host probe и проверка CMake-adapter учитываются отдельно. Полные C-сигнатуры выше сохраняются без переименования.

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/numeric_extra_libfixmatrix.lmx) описывают все **53** записи этого компонента. Для **53** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
