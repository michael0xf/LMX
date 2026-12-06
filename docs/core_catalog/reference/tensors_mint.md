# tensors:mint

[Исходные декларации](../bindings/source/catalog/tensors_mint.lmx) · [Устройство адаптеров](../CATALOG_FORMAT.ru.md)

Адаптеры: [tensor](../bindings/tensor.lm2#L5).

Версия: `pinned upstream snapshot 2025-07-19`.
Записей: **116**; кандидатов вызова: **51**; scalar prototypes: **0**.

Пакеты: `tensor`.
CMake: `LMX::mint`.

| Категория | Записи |
|---|---:|
| callback | 2 |
| function | 40 |
| function_macro | 17 |
| static_header_function | 7 |
| static_inline | 50 |

[Справка по методам](../bindings/help/tensors_mint.md) содержит аргументы, описание, форму вызова и источники. Методы используют точные нативные типы и непосредственно вызывают `c.*`; исходная опись служит генерации и проверке происхождения. Доступность выбранного C-заголовка, профиля и реализации проверяется при сборке потребителя. Статус полного исполнения LMX: `NOT_RUN`.


## Матричный профиль — проверка 2026-11-28

Проверенный public candidate — `mt_matmul` только rank2×rank2 в этом профиле. Target INTERFACE использует generated LMX_MINT_TENSORS_ONLY CPU subset; model API не включён. Native result освобождается mt_tensor_free; rank1 promotion выполняет LMX-план.

[Точные ограничения, альтернативы и существующее подключение](../matrix/README.ru.md#dense-tensors) · [LMX-профили и ссылки на CODE](../matrix/backend_profiles.lmx) · [Результаты ограниченных native-проб](../matrix/validation_report.json).

Статус `[op]`/LMX runtime остаётся `NOT_RUN`; native host probe и проверка CMake-adapter учитываются отдельно. Полные C-сигнатуры выше сохраняются без переименования.

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/tensors_mint.lmx) описывают все **116** записи этого компонента. Для **51** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
