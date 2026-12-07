# numeric_extra:cminpack

[Исходные декларации](../bindings/source/catalog/numeric_extra_cminpack.lmx) · [Устройство адаптеров](../CATALOG_FORMAT.ru.md)

Адаптеры: [math\fit](../bindings/math.lm2#L2016).

Версия: `1.3.15 / 49a7ea4e6edf`.
Записей: **33**; кандидатов вызова: **25**; scalar prototypes: **1**.

Пакеты: `math\fit`.
CMake: `LMX::cminpack`.

| Категория | Записи |
|---|---:|
| callback | 5 |
| function | 25 |
| function_macro | 2 |
| template | 1 |

[Справка по методам](../bindings/help/numeric_extra_cminpack.md) содержит аргументы, описание, форму вызова и источники. Методы используют точные нативные типы и непосредственно вызывают `c.*`; исходная опись служит генерации и проверке происхождения. Доступность выбранного C-заголовка, профиля и реализации проверяется при сборке потребителя. Статус полного исполнения LMX: `NOT_RUN`.


## Матричный профиль — проверка 2026-11-28

`qrfac`/`qform` дают путь к rectangular Householder QR; compact column-major result и 1-based ipvt требуют явного adapter. `qrsolv` принимает R,P,Qᵀb,D, а не A,B. Текущий STATIC target: default double, CMINPACK_NO_DLL, без внешнего LAPACK.

[Точные ограничения, альтернативы и существующее подключение](../matrix/README.ru.md#cminpack) · [LMX-профили и ссылки на CODE](../matrix/backend_profiles.lmx) · [Результаты ограниченных native-проб](../matrix/validation_report.json).

Статус `[op]`/LMX runtime остаётся `NOT_RUN`; native host probe и проверка CMake-adapter учитываются отдельно. Полные C-сигнатуры выше сохраняются без переименования.

## Типизированные черновики 2026-11-29

[Планы параметров и результата](../adapter_plans/numeric_extra_cminpack.lmx) описывают все **33** записи этого компонента. Для **25** кандидатов есть конкретный `c.*` переход; сложные вызовы дополнены именованными типизированными DATA-контекстами. Группированный метод строит точный позиционный запрос и использует библиотечную группу `prepared` без дублирования native-тела. Метаданные callback/template не становятся вызываемыми API. [Договор и воспроизведение](../ADAPTER_DRAFTS_2026-11-29.ru.md). Статус исполнения LMX остаётся **NOT_RUN**.
