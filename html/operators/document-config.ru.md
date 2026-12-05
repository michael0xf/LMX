# Конфигурационные форматы

Конфигурационные форматы — библиотеки gb, inih, LibYAML и tomlc99.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `parser`, `document`, `event`, `token` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `handler`, `user`, `data`, `file`, `string`, `filename`, `handler_func`, `input` | Источник текста с длиной, файл или callback чтения. INI handler получает section/key/value и переданное user-состояние. |
| `errbuf`, `errbufsz`, `err`, `encoding` | Буфер диагностического текста и его ёмкость либо объект ошибки; encoding выбирает кодировку YAML-входа. |

- [`document\config\gb_ini_error_string`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4242)
- [`document\config\gb_ini_parse`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4254)
- [`document\config\gb_ini_parse_file`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4268)
- [`document\config\ini_parse`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L54)
- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L68)
- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L82)
- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L97)
- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L111)
- [`document\config\toml_parse`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L541)
- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L555)
- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L910)
- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L922)
- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L934) — Разобрать следующий документ YAML из входного потока.
- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L947) — Разобрать входной поток до следующего события парсера.
- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L960) — Прочитать следующий токен из входного потока.
- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L973) — Задать кодировку исходного текста.
- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L986) — Задать обработчик ввода.
- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1000) — Задать файл для чтения.
- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1013) — Задать входную строку.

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

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `document`, `event`, `tab` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `idx`, `key`, `index`, `anchor` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L351)
- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L413)
- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L425)
- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L451)
- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L489)
- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L515)
- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L569)
- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L688)
- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L714)
- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L788)
- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L459) — Создать событие `ALIAS`.
- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L570) — Получить узел документа YAML.
- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L583) — Получить корневой узел документа YAML.
- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L846) — Получить максимальную глубину вложенности.
- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L857) — Получить числа версии библиотеки.
- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L871) — Получить версию библиотеки строкой.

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

| Аргументы | Назначение и использование |
| --- | --- |
| `emitter`, `document`, `event`, `token` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L675)
- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L472) — Создать узел `MAPPING` и присоединить его к документу.
- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L486) — Создать узел `SCALAR` и присоединить его к документу.
- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L502) — Создать узел `SEQUENCE` и присоединить его к документу.
- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L545) — Удалить документ YAML и все его узлы.
- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L640)
- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L652) — Вывести документ YAML.
- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L714) — Задать предпочтительный вид перевода строки.
- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L727) — Включить или отключить канонический формат вывода по спецификации YAML.
- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L740) — Задать кодировку вывода.
- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L753) — Задать шаг отступа.
- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L766) — Задать обработчик вывода.
- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L780) — Задать файл для записи.
- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L793) — Задать строковый буфер для вывода.
- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L808) — Разрешить или запретить неэкранированные символы за пределами ASCII.
- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L821) — Задать предпочтительную ширину строки; −1 снимает ограничение.
- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L834) — Освободить память объекта события.
- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1074) — Задать максимальную глубину вложенности.
- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1111) — Освободить память объекта токена.

<a id="purpose-structure"></a>
## Объекты, массивы и ресурсы

Таблицы и массивы TOML обходят в пределах разобранного документа. В YAML связи между узлами задают элементы sequence и пары mapping; удаление документа освобождает его узлы.

| Аргументы | Назначение и использование |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |
| `value`, `length` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L364)
- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L377)
- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L389)
- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L401)
- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L438)
- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L464)
- [`document\config\toml_free`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L477)
- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L502)
- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L528)
- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L582)
- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L595)
- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L608)
- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L621)
- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L636)
- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L649)
- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L662)
- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L701)
- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L727)
- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L740)
- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L752)
- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L764)
- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L776)
- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L801)
- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L814)
- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L827)
- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L516) — Добавить пару ключ–значение в узел `MAPPING`.
- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L531) — Добавить элемент в узел `SEQUENCE`.
- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L557) — Создать событие `DOCUMENT-END`.
- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L595) — Создать документ YAML.
- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L612) — Создать событие `DOCUMENT-START`.
- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L628) — Завершить поток YAML.
- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L665)
- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L678) — Вывести накопленные символы.
- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L690)
- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L702) — Начать поток YAML.
- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L882) — Создать событие `MAPPING-END`.
- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L894) — Создать событие `MAPPING-START`.
- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1027) — Создать событие `SCALAR`.
- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1046) — Создать событие `SEQUENCE-END`.
- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1058) — Создать событие `SEQUENCE-START`.
- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1086) — Создать событие `STREAM-END`.
- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1098) — Создать событие `STREAM-START`.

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
