# Конфигурационные форматы

Конфигурационные форматы — библиотеки gb, inih, LibYAML и tomlc99.

[Все группы операторов](../operators.ru.md)

Группа: `document\config`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| LibYAML | [Справка](../../docs/core_catalog/bindings/documents_libyaml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_libyaml.lm3) | [Каталог](../../docs/core_catalog/catalog/documents_libyaml.lmx) |
| tomlc99 | [Справка](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_tomlc99.lm3) | [Каталог](../../docs/core_catalog/catalog/documents_tomlc99.lmx) |
| inih | [Справка](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3) | [Каталог](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx) |

## Содержание

- [Разбор и чтение конфигурации](#purpose-parsing)
- [Поиск и преобразование значений](#purpose-lookup)
- [Изменение и запись](#purpose-update)
- [Объекты, массивы и ресурсы](#purpose-structure)

<a id="purpose-parsing"></a>
## Разбор и чтение конфигурации

- [`document\config\gb_ini_error_string`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L508)
- [`document\config\gb_ini_parse`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L509)
- [`document\config\gb_ini_parse_file`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L510)
- [`document\config\ini_parse`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L43)
- [`document\config\ini_parse_file`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L44)
- [`document\config\ini_parse_stream`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L45)
- [`document\config\ini_parse_string`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L46)
- [`document\config\ini_parse_string_length`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L47)
- [`document\config\toml_parse`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L57)
- [`document\config\toml_parse_file`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L58)
- [`document\config\yaml_parser_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L79)
- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L80)
- [`document\config\yaml_parser_load`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L81) — Разобрать следующий документ YAML из входного потока.
- [`document\config\yaml_parser_parse`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L82) — Разобрать входной поток до следующего события парсера.
- [`document\config\yaml_parser_scan`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L83) — Прочитать следующий токен из входного потока.
- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L84) — Задать кодировку исходного текста.
- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L85) — Задать обработчик ввода.
- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L86) — Задать файл для чтения.
- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L87) — Задать входную строку.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx)

<a id="purpose-lookup"></a>
## Поиск и преобразование значений

- [`document\config\toml_array_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L42)
- [`document\config\toml_array_type`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L47)
- [`document\config\toml_bool_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L48)
- [`document\config\toml_double_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L50)
- [`document\config\toml_int_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L53)
- [`document\config\toml_key_exists`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L55)
- [`document\config\toml_raw_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L59)
- [`document\config\toml_string_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L68)
- [`document\config\toml_table_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L70)
- [`document\config\toml_timestamp_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L76)
- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L45) — Создать событие `ALIAS`.
- [`document\config\yaml_document_get_node`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L53) — Получить узел документа YAML.
- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L54) — Получить корневой узел документа YAML.
- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L74) — Получить максимальную глубину вложенности.
- [`document\config\yaml_get_version`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L75) — Получить числа версии библиотеки.
- [`document\config\yaml_get_version_string`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L76) — Получить версию библиотеки строкой.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/documents_libyaml.help.lmx)

<a id="purpose-update"></a>
## Изменение и запись

- [`document\config\toml_set_memutil`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L67)
- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L46) — Создать узел `MAPPING` и присоединить его к документу.
- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L47) — Создать узел `SCALAR` и присоединить его к документу.
- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L48) — Создать узел `SEQUENCE` и присоединить его к документу.
- [`document\config\yaml_document_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L51) — Удалить документ YAML и все его узлы.
- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L58)
- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L59) — Вывести документ YAML.
- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L64) — Задать предпочтительный вид перевода строки.
- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L65) — Включить или отключить канонический формат вывода по спецификации YAML.
- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L66) — Задать кодировку вывода.
- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L67) — Задать шаг отступа.
- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L68) — Задать обработчик вывода.
- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L69) — Задать файл для записи.
- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L70) — Задать строковый буфер для вывода.
- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L71) — Разрешить или запретить неэкранированные символы за пределами ASCII.
- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L72) — Задать предпочтительную ширину строки; −1 снимает ограничение.
- [`document\config\yaml_event_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L73) — Освободить память объекта события.
- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L92) — Задать максимальную глубину вложенности.
- [`document\config\yaml_token_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L95) — Освободить память объекта токена.

<a id="purpose-structure"></a>
## Объекты, массивы и ресурсы

- [`document\config\toml_array_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L43)
- [`document\config\toml_array_key`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L44)
- [`document\config\toml_array_kind`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L45)
- [`document\config\toml_array_nelem`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L46)
- [`document\config\toml_bool_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L49)
- [`document\config\toml_double_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L51)
- [`document\config\toml_free`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L52)
- [`document\config\toml_int_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L54)
- [`document\config\toml_key_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L56)
- [`document\config\toml_raw_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L60)
- [`document\config\toml_rtob`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L61)
- [`document\config\toml_rtod`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L62)
- [`document\config\toml_rtod_ex`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L63)
- [`document\config\toml_rtoi`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L64)
- [`document\config\toml_rtos`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L65)
- [`document\config\toml_rtots`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L66)
- [`document\config\toml_string_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L69)
- [`document\config\toml_table_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L71)
- [`document\config\toml_table_key`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L72)
- [`document\config\toml_table_narr`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L73)
- [`document\config\toml_table_nkval`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L74)
- [`document\config\toml_table_ntab`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L75)
- [`document\config\toml_timestamp_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L77)
- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L78)
- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L79)
- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L49) — Добавить пару ключ–значение в узел `MAPPING`.
- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L50) — Добавить элемент в узел `SEQUENCE`.
- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L52) — Создать событие `DOCUMENT-END`.
- [`document\config\yaml_document_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L55) — Создать документ YAML.
- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L56) — Создать событие `DOCUMENT-START`.
- [`document\config\yaml_emitter_close`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L57) — Завершить поток YAML.
- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L60)
- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L61) — Вывести накопленные символы.
- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L62)
- [`document\config\yaml_emitter_open`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L63) — Начать поток YAML.
- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L77) — Создать событие `MAPPING-END`.
- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L78) — Создать событие `MAPPING-START`.
- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L89) — Создать событие `SCALAR`.
- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L90) — Создать событие `SEQUENCE-END`.
- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L91) — Создать событие `SEQUENCE-START`.
- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L93) — Создать событие `STREAM-END`.
- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L94) — Создать событие `STREAM-START`.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx)

[Все группы операторов](../operators.ru.md)
