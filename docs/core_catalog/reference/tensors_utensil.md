# tensors:utensil

[Исходные декларации](../bindings/source/catalog/tensors_utensil.lmx) · [Устройство адаптеров](../CATALOG_FORMAT.ru.md)

Адаптеры: [tensor](../bindings/tensor.lm2#L1001).

Версия: `pinned upstream snapshot 2026-07-13`.
Записей: **137**; кандидатов вызова: **103**; scalar prototypes: **0**.

Пакеты: `tensor`.
CMake: `LMX::utensil`.

| Категория | Записи |
|---|---:|
| function | 87 |
| function_macro | 1 |
| static_header_function | 38 |
| static_inline | 11 |

[Справка по методам](../bindings/help/tensors_utensil.md) содержит аргументы, описание, форму вызова и источники. Методы используют точные нативные типы и непосредственно вызывают `c.*`; исходная опись служит генерации и проверке происхождения. Доступность выбранного C-заголовка, профиля и реализации проверяется при сборке потребителя. Статус полного исполнения LMX: `NOT_RUN`.


## Матричный профиль — проверка 2026-11-28

`ut_matmul`: dense float rank2 либо rank3 equal batch, без общего batch broadcasting. Реальный target INTERFACE принудительно CPU-only и требует одного TU для header definitions. Native owner/refcount и ut_free не заменяются обычным free.

[Точные ограничения, альтернативы и существующее подключение](../matrix/README.ru.md#dense-tensors) · [LMX-профили и ссылки на CODE](../matrix/backend_profiles.lmx) · [Результаты ограниченных native-проб](../matrix/validation_report.json).

Статус `[op]`/LMX runtime остаётся `NOT_RUN`; native host probe и проверка CMake-adapter учитываются отдельно. Полные C-сигнатуры выше сохраняются без переименования.

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/tensors_utensil.lmx) описывают все **137** записи этого компонента. Для **103** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
