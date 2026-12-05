# Конфигурационные форматы

Конфигурационные форматы — библиотеки gb, inih, LibYAML и tomlc99.

[Все группы операторов](../operators.ru.md)

Группа: `document\config`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| LibYAML | [Справка](../../docs/core_catalog/bindings/documents_libyaml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_libyaml.lm3) | Сканирование, разбор и вывод YAML с явным временем жизни парсера, средства вывода и событий. |
| tomlc99 | [Справка](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_tomlc99.lm3) | Разбор конфигурационных таблиц TOML и чтение типизированных значений. |
| inih | [Справка](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3) | Разбор INI с синхронным обработчиком записей и указанием первой некорректной строки. |

## Содержание

- [Разбор и чтение конфигурации](#purpose-parsing)
- [Поиск и преобразование значений](#purpose-lookup)
- [Изменение и запись](#purpose-update)
- [Объекты, массивы и ресурсы](#purpose-structure)

<a id="purpose-parsing"></a>
## Разбор и чтение конфигурации

INI передаёт найденные пары обработчику. TOML возвращает дерево таблиц, а YAML допускает работу с токенами, событиями или целым документом; способ разбора выбирают до чтения данных.

- `document\config\gb_ini_error_string`
- `document\config\gb_ini_parse`
- `document\config\gb_ini_parse_file`
- `document\config\ini_parse`
- `document\config\ini_parse_file`
- `document\config\ini_parse_stream`
- `document\config\ini_parse_string`
- `document\config\ini_parse_string_length`
- `document\config\toml_parse`
- `document\config\toml_parse_file`
- `document\config\yaml_parser_delete`
- `document\config\yaml_parser_initialize`
- `document\config\yaml_parser_load` — Разобрать следующий документ YAML из входного потока.
- `document\config\yaml_parser_parse` — Разобрать входной поток до следующего события парсера.
- `document\config\yaml_parser_scan` — Прочитать следующий токен из входного потока.
- `document\config\yaml_parser_set_encoding` — Задать кодировку исходного текста.
- `document\config\yaml_parser_set_input` — Задать обработчик ввода.
- `document\config\yaml_parser_set_input_file` — Задать файл для чтения.
- `document\config\yaml_parser_set_input_string` — Задать входную строку.

<a id="example-capi_1117ef09b39579e4"></a>
### Пример: `document\config\ini_parse_string`

Разбор [app] и следующего незакрытого заголовка [broken с проверкой номера ошибочной строки 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_inih\capi_1117ef09b39579e4(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_string` | Вход с завершающим NUL и точными байтами: `[app]`, перевод строки, `[broken`, перевод строки. |
| `arg_handler` | Допустимый синхронный `ini_handler`, совместимый с выбранным профилем `INI_HANDLER_LINENO`. Для каждого корректного обращения callback немедленно возвращает успех. |
| `arg_user` | Корректный контекст callback, принадлежащий примеру, либо допустимый нулевой указатель, если обработчик игнорирует `user`. |

Условия примера:

- В некорректной второй строке отсутствует `]`; ожидаемый результат не зависит от того, допускаются ли имена ключей без значений.
- Callback вызывается нативной функцией и завершается синхронно, без ожидания асинхронного результата Message.
- Вход и контекст callback заимствуются на время разбора. Строки, которые обработчик сохраняет после возврата, нужно скопировать.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx#L69)

<a id="purpose-lookup"></a>
## Поиск и преобразование значений

TOML различает поиск по ключу таблицы и по индексу массива. Типизированные запросы проверяют представление значения; наличие ключа и успешное преобразование проверяются отдельно.

- `document\config\toml_array_at`
- `document\config\toml_array_type`
- `document\config\toml_bool_at`
- `document\config\toml_double_at`
- `document\config\toml_int_at`
- `document\config\toml_key_exists`
- `document\config\toml_raw_at`
- `document\config\toml_string_at`
- `document\config\toml_table_at`
- `document\config\toml_timestamp_at`
- `document\config\yaml_alias_event_initialize` — Создать событие `ALIAS`.
- `document\config\yaml_document_get_node` — Получить узел документа YAML.
- `document\config\yaml_document_get_root_node` — Получить корневой узел документа YAML.
- `document\config\yaml_get_max_nest_level` — Получить максимальную глубину вложенности.
- `document\config\yaml_get_version` — Получить числа версии библиотеки.
- `document\config\yaml_get_version_string` — Получить версию библиотеки строкой.

<a id="example-capi_1a91736824a0826b"></a>
### Пример: `document\config\yaml_get_max_nest_level`

Чтение стандартного предела вложенности parser.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_libyaml\capi_1a91736824a0826b(request := activeRequest)
```

Условия примера:

- Выполните пример в новом контексте библиотеки до первого вызова `yaml_set_max_nest_level`.
- Перед извлечением примитивного результата требуется точный ABI знакового `int`, возвращаемого `YAML_DECLARE(int)`.

В проверке примера ожидается: `1000`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_libyaml.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/documents_libyaml.help.lmx#L70)

<a id="purpose-update"></a>
## Изменение и запись

YAML-документ строят из scalar, sequence и mapping, затем передают средству вывода. Его параметры задают ширину, отступы и форму записи; завершение освобождает связанные объекты.

- `document\config\toml_set_memutil`
- `document\config\yaml_document_add_mapping` — Создать узел `MAPPING` и присоединить его к документу.
- `document\config\yaml_document_add_scalar` — Создать узел `SCALAR` и присоединить его к документу.
- `document\config\yaml_document_add_sequence` — Создать узел `SEQUENCE` и присоединить его к документу.
- `document\config\yaml_document_delete` — Удалить документ YAML и все его узлы.
- `document\config\yaml_emitter_delete`
- `document\config\yaml_emitter_dump` — Вывести документ YAML.
- `document\config\yaml_emitter_set_break` — Задать предпочтительный вид перевода строки.
- `document\config\yaml_emitter_set_canonical` — Включить или отключить канонический формат вывода по спецификации YAML.
- `document\config\yaml_emitter_set_encoding` — Задать кодировку вывода.
- `document\config\yaml_emitter_set_indent` — Задать шаг отступа.
- `document\config\yaml_emitter_set_output` — Задать обработчик вывода.
- `document\config\yaml_emitter_set_output_file` — Задать файл для записи.
- `document\config\yaml_emitter_set_output_string` — Задать строковый буфер для вывода.
- `document\config\yaml_emitter_set_unicode` — Разрешить или запретить неэкранированные символы за пределами ASCII.
- `document\config\yaml_emitter_set_width` — Задать предпочтительную ширину строки; −1 снимает ограничение.
- `document\config\yaml_event_delete` — Освободить память объекта события.
- `document\config\yaml_set_max_nest_level` — Задать максимальную глубину вложенности.
- `document\config\yaml_token_delete` — Освободить память объекта токена.

<a id="purpose-structure"></a>
## Объекты, массивы и ресурсы

Таблицы и массивы TOML обходят в пределах разобранного документа. В YAML связи между узлами задают элементы sequence и пары mapping; удаление документа освобождает его узлы.

- `document\config\toml_array_in`
- `document\config\toml_array_key`
- `document\config\toml_array_kind`
- `document\config\toml_array_nelem`
- `document\config\toml_bool_in`
- `document\config\toml_double_in`
- `document\config\toml_free`
- `document\config\toml_int_in`
- `document\config\toml_key_in`
- `document\config\toml_raw_in`
- `document\config\toml_rtob`
- `document\config\toml_rtod`
- `document\config\toml_rtod_ex`
- `document\config\toml_rtoi`
- `document\config\toml_rtos`
- `document\config\toml_rtots`
- `document\config\toml_string_in`
- `document\config\toml_table_in`
- `document\config\toml_table_key`
- `document\config\toml_table_narr`
- `document\config\toml_table_nkval`
- `document\config\toml_table_ntab`
- `document\config\toml_timestamp_in`
- `document\config\toml_ucs_to_utf8`
- `document\config\toml_utf8_to_ucs`
- `document\config\yaml_document_append_mapping_pair` — Добавить пару ключ–значение в узел `MAPPING`.
- `document\config\yaml_document_append_sequence_item` — Добавить элемент в узел `SEQUENCE`.
- `document\config\yaml_document_end_event_initialize` — Создать событие `DOCUMENT-END`.
- `document\config\yaml_document_initialize` — Создать документ YAML.
- `document\config\yaml_document_start_event_initialize` — Создать событие `DOCUMENT-START`.
- `document\config\yaml_emitter_close` — Завершить поток YAML.
- `document\config\yaml_emitter_emit`
- `document\config\yaml_emitter_flush` — Вывести накопленные символы.
- `document\config\yaml_emitter_initialize`
- `document\config\yaml_emitter_open` — Начать поток YAML.
- `document\config\yaml_mapping_end_event_initialize` — Создать событие `MAPPING-END`.
- `document\config\yaml_mapping_start_event_initialize` — Создать событие `MAPPING-START`.
- `document\config\yaml_scalar_event_initialize` — Создать событие `SCALAR`.
- `document\config\yaml_sequence_end_event_initialize` — Создать событие `SEQUENCE-END`.
- `document\config\yaml_sequence_start_event_initialize` — Создать событие `SEQUENCE-START`.
- `document\config\yaml_stream_end_event_initialize` — Создать событие `STREAM-END`.
- `document\config\yaml_stream_start_event_initialize` — Создать событие `STREAM-START`.

<a id="example-capi_f17a05b71ce615c8"></a>
### Пример: `document\config\toml_array_nelem`

Подсчёт трёх элементов в values = [1, 2, 3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_tomlc99\capi_f17a05b71ce615c8(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arr` | Ненулевой `toml_array_t`, полученный через `toml_array_in(root, "values")` после успешного разбора `values = [1, 2, 3]`. |

Условия примера:

- Разобранный корень должен жить до завершения вызова. Освободите его через `toml_free`, когда все заимствованные массивы перестанут использоваться.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx#L61)

[Все группы операторов](../operators.ru.md)
