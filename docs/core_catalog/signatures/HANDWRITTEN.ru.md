# Сигнатуры отдельных проектов LMX-адаптеров

Этот документ описывает сохранённые проекты управляемого bridge, матричного
порта и SQLite. Прямые адаптеры C из `bindings/*.lm2` используют нативные
аргументы и `c.*`; их сигнатуры описаны в [README](README.ru.md).

Кроме каталога C-функций, именованные `::` полезны у общих LMX-методов:
подготовки запроса, преобразования целых, матричного порта и сохранения графа
в SQLite. Здесь добавлено **113 описаний**: 18 в трёх небольших файлах,
90 непосредственно рядом с преобразователями целых, два у конструкторов
callback storage и три у общего callback/frame-адаптера.

| Файл | Описания | Фактические методы |
| --- | ---: | --- |
| [handwritten.lmx](handwritten.lmx) | 3 | `BridgeDraftRequest\make`, `BridgeAbiIntegerText\valid`, `BridgeAbiIntegerMake\make` |
| [matrix.lmx](matrix.lmx) | 2 | `MatrixBackendCall\run` и пять методов с общим DATA `MatrixNativePrepared` |
| [sqlite_catalog.lmx](sqlite_catalog.lmx) | 13 | Сбор фактов, capture, связывание портов, проекция фактов и шесть native-операций |
| [types/native_adapters](../types/native_adapters/README.md) | 90 | 45 пар read/write; сигнатуры лежат в тех же 45 L2-единицах |
| [bridge/signature_adapters.lm2](../bridge/signature_adapters.lm2) | 3 | Общие callback builders и договор FrameTarget |
| [bridge/callback_slots.lm2](../bridge/callback_slots.lm2) | 2 | Конструкторы дескрипторов ячейки и массива function pointers |

## Одна декларация DATA

Сигнатура использует существующее DATA метода:

```lmx
C99HandwrittenSignatures:
    MakeRequest :: BridgeDraftRequest
```

Это сохраняет входы `context`, `arguments`, `expectedArity` и результат
`@BridgeData\CallRequest` из настоящего `parent(BridgeDraftRequest\make)`.
Второго списка аргументов для сопровождения нет. Поля методов внутри DATA
не становятся дополнительными входами. Описание не вызывает `make`, не
исполняет инициализаторы и не переносит их значения в другой callable.

У методов `MatrixNativePrepared` один parent и один договор
`request → CallResult`, поэтому им хватает общей сигнатуры `Prepared`.
Выбор `liquidFloatMul` либо другого метода остаётся явным выбором CODE.
Имена аргументов сигнатуры становятся публичными метками при вызове через
типизированную ссылку; порядок и тип результата берутся из того же DATA.

Основание: [именованные сигнатуры](../../spec/LMX_semantics.en.md#fn-satisfies),
[публичные метки](../../spec/LMX_semantics.en.md#fn-public-labels) и
[L2, объявления сигнатур](../../spec/L2_spec_en.md).

## Загрузка и платформенные типы

`handwritten.lmx` читается после `types/common_models.lmx`,
`types/abi_types.lmx` и `bridge/typed_request.lm2`.
`matrix.lmx` — после `matrix/ports.lmx` и `matrix/calls.lm2`.
`sqlite_catalog.lmx` — после `sqlite_catalog/src/models.lmx`, `native.lm2`,
`catalogue.lm2` и указанных там зависимостей `runtime_server`.

Каждая пара `BridgeAbi…ReadSignature` / `BridgeAbi…WriteSignature` находится
в том же файле `.lm2`, что и её DATA. Например,
`BridgeAbiIntReadSignature :: BridgeAbiIntRead` не требует поиска одноимённого
поля в другом файле `.lm2`. Генератор
[build_abi_types.py](../types/build_abi_types.py) воспроизводит эти объявления.
Сигнатура не расширяет набор доступных C-типов: единицы `intN_t`, `intptr_t`
и их unsigned-пар загружаются только при наличии соответствующего типа
в допущенном target-профиле. Общего безусловного импорта всех 45 единиц нет.

## Примеры ссылок на CODE

Текущий [usage.lm2](examples/usage.lm2) показывает прямые нативные вызовы:
целочисленный Sobol, `sqrt`/`atan` SDL через общий DATA и линейную активацию
Genann с точным `const genann *` и результатом `double`. Для каждого
подключается соответствующий нативный профиль и файл сигнатур. Внешний
пример использует тип `@ml\genann\const_genann`: описание `const_genann`
лежит рядом с адаптерами Genann, а `@` сохраняет уровень нативного указателя.
Общие типы, например `double`, берутся из [таблицы типов](../types/type_table.lmx)
без библиотечного префикса.

[Пример ячеек Jansson](examples/callback_cells.lm2) передаёт getter два
адреса типов `@document\json\jansson\json_malloc_t` и
`@document\json\jansson\json_free_t`. Полученные значения лежат в нативных
ячейках соответствующих библиотечных типов; C-результат getter — `void`.
[Разбор типов и срока жизни](CALLBACK_STORAGE.ru.md).

Сохранённые callback builders из `signature_adapters/` требуют реализации
преобразования LMX-метода в C trampoline. Присваивание типизированной ссылки
само по себе не регистрирует C callback и не создаёт машинный указатель.

## Сигнатура и реальный допуск

Совпадение ordered input/result types не доказывает алгоритм, допустимость
пропущенного аргумента, правила владения, `throws` или существование native
реализации. Готовые контракты `BridgeLowerRequirements`, `MatrixBackendPort`,
`SqlCatalogSqlPort`, `SqlCatalogFactsPort` и `SqlCatalogLowerPort` сохраняются.
Для конкретного provider проверяются и они, и его операционный договор.

В SQLite-черновиках также убрана устаревшая обёртка `private`: теперь binders
записывают `lower/source/project` непосредственно в соответствующий lexical
owner. Обычные поля без `dynamic` сохраняют лексическое разрешение; ссылки
на копированные методы сохраняют реальных родителей. Подробности находятся
в [договоре native-порта](../sqlite_catalog/NATIVE_PORT.ru.md).

В текущих конструкторах эти поля сервисного объекта уже инициализированы
до записи в граф. Поля копируемых портов также имеют `0` прямо в прежних
объявлениях; формалы вызовов сохраняют отсутствие значения.
Native/capture/drain сохраняют нужные provider-ссылки и cleanup-identity
в собственных CODE locals перед возможным повторным входом.

**Проверка:** source-проверка и воспроизводимость генерации могут подтвердить
состав описаний и соответствие исходным DATA. Parser, translator и исполнение
LMX для этих новых `::` остаются **NOT_RUN**; штатная native C-проверка
преобразователей не подменяет такой запуск.
