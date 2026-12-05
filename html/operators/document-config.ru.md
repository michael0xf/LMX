# Конфигурационные форматы

Конфигурационные форматы — библиотеки gb, inih, LibYAML и tomlc99.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\config`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L30149) | Память, строки, контейнеры, файлы и системные службы. |
| LibYAML | [Справка](../../docs/core_catalog/bindings/documents_libyaml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L30348) | Сканирование, разбор и вывод YAML с явным временем жизни парсера, средства вывода и событий. |
| tomlc99 | [Справка](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L31405) | Разбор конфигурационных таблиц TOML и чтение типизированных значений. |
| inih | [Справка](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L30223) | Разбор INI с синхронным обработчиком записей и указанием первой некорректной строки. |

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

- [`document\config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L32082)
- [`document\config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L32083)
- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L32084)
- [`document\config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L30343)
- [`document\config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L30344)
- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L32085)
- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L32086)
- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L32087)
- [`document\config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L32103)
- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L32104)
- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L32160)
- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L32161)
- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L32162) — Разобрать следующий документ YAML из входного потока.
- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L32163) — Разобрать входной поток до следующего события парсера.
- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L32164) — Прочитать следующий токен из входного потока.
- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L32165) — Задать кодировку исходного текста.
- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L32166) — Задать обработчик ввода.
- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L32167) — Задать файл для чтения.
- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L32168) — Задать входную строку.

<a id="example-capi_1117ef09b39579e4"></a>
### Пример: `document\config\ini_parse_string`

Разбор [app] и следующего незакрытого заголовка [broken с проверкой номера ошибочной строки 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\config\inih\prepared\ini_parse_string(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx#L70)

<a id="purpose-lookup"></a>
## Поиск и преобразование значений

TOML различает поиск по ключу таблицы и по индексу массива. Типизированные запросы проверяют представление значения; наличие ключа и успешное преобразование проверяются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `document`, `event`, `tab` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `idx`, `key`, `index`, `anchor` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L32088)
- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L32093)
- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L32094)
- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L32096)
- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L32099)
- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L32101)
- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L32105)
- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L32114)
- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L32116)
- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L32122)
- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32126) — Создать событие `ALIAS`.
- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L32134) — Получить узел документа YAML.
- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L32135) — Получить корневой узел документа YAML.
- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L32155) — Получить максимальную глубину вложенности.
- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L32156) — Получить числа версии библиотеки.
- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L32157) — Получить версию библиотеки строкой.

<a id="example-capi_1a91736824a0826b"></a>
### Пример: `document\config\yaml_get_max_nest_level`

Чтение стандартного предела вложенности parser.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\config\libyaml\prepared\yaml_get_max_nest_level(request := activeRequest)
```

Условия примера:

- Выполните пример в новом контексте библиотеки до первого вызова `yaml_set_max_nest_level`.
- Перед извлечением примитивного результата требуется точный ABI знакового `int`, возвращаемого `YAML_DECLARE(int)`.

В проверке примера ожидается: `1000`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_libyaml.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/documents_libyaml.help.lmx#L71)

<a id="purpose-update"></a>
## Изменение и запись

YAML-документ строят из scalar, sequence и mapping, затем передают средству вывода. Его параметры задают ширину, отступы и форму записи; завершение освобождает связанные объекты.

| Аргументы | Назначение и использование |
| --- | --- |
| `emitter`, `document`, `event`, `token` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L32113)
- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L32127) — Создать узел `MAPPING` и присоединить его к документу.
- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L32128) — Создать узел `SCALAR` и присоединить его к документу.
- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L32129) — Создать узел `SEQUENCE` и присоединить его к документу.
- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L32132) — Удалить документ YAML и все его узлы.
- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L32139)
- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L32140) — Вывести документ YAML.
- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L32145) — Задать предпочтительный вид перевода строки.
- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L32146) — Включить или отключить канонический формат вывода по спецификации YAML.
- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L32147) — Задать кодировку вывода.
- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L32148) — Задать шаг отступа.
- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L32149) — Задать обработчик вывода.
- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L32150) — Задать файл для записи.
- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L32151) — Задать строковый буфер для вывода.
- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L32152) — Разрешить или запретить неэкранированные символы за пределами ASCII.
- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L32153) — Задать предпочтительную ширину строки; −1 снимает ограничение.
- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L32154) — Освободить память объекта события.
- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L32172) — Задать максимальную глубину вложенности.
- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L32175) — Освободить память объекта токена.

<a id="purpose-structure"></a>
## Объекты, массивы и ресурсы

Таблицы и массивы TOML обходят в пределах разобранного документа. В YAML связи между узлами задают элементы sequence и пары mapping; удаление документа освобождает его узлы.

| Аргументы | Назначение и использование |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | Парсер, emitter, документ или узел конфигурации. TOML arr/tab принадлежат разобранному документу; события и токены YAML имеют собственные операции освобождения. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | Имя ключа, индекс массива или идентификатор узла YAML. Mapping связывает ключ и значение, sequence получает очередной item; anchor/tag задают метаданные YAML. |
| `value`, `length` | Scalar-значение с длиной и назначение вывода. Для вывода в память output/size задают буфер, size_written получает число записанных байтов. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | Стиль YAML, отступы, ширина, переводы строк и признаки неявных тегов/границ. Эти параметры меняют запись документа, сохраняя заданные значения узлов. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L32089)
- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L32090)
- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L32091)
- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L32092)
- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L32095)
- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L32097)
- [`document\config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L32098)
- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L32100)
- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L32102)
- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L32106)
- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L32107)
- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L32108)
- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L32109)
- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L32110)
- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L32111)
- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L32112)
- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L32115)
- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L32117)
- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L32118)
- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L32119)
- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L32120)
- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L32121)
- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L32123)
- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L32124)
- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L32125)
- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L32130) — Добавить пару ключ–значение в узел `MAPPING`.
- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L32131) — Добавить элемент в узел `SEQUENCE`.
- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32133) — Создать событие `DOCUMENT-END`.
- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L32136) — Создать документ YAML.
- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32137) — Создать событие `DOCUMENT-START`.
- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L32138) — Завершить поток YAML.
- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L32141)
- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L32142) — Вывести накопленные символы.
- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L32143)
- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L32144) — Начать поток YAML.
- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32158) — Создать событие `MAPPING-END`.
- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32159) — Создать событие `MAPPING-START`.
- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32169) — Создать событие `SCALAR`.
- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32170) — Создать событие `SEQUENCE-END`.
- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32171) — Создать событие `SEQUENCE-START`.
- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32173) — Создать событие `STREAM-END`.
- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L32174) — Создать событие `STREAM-START`.

<a id="example-capi_f17a05b71ce615c8"></a>
### Пример: `document\config\toml_array_nelem`

Подсчёт трёх элементов в values = [1, 2, 3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\config\tomlc99\prepared\toml_array_nelem(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arr` | Ненулевой `toml_array_t`, полученный через `toml_array_in(root, "values")` после успешного разбора `values = [1, 2, 3]`. |

Условия примера:

- Разобранный корень должен жить до завершения вызова. Освободите его через `toml_free`, когда все заимствованные массивы перестанут использоваться.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx#L62)

[Все группы операторов](../operators.ru.md)
