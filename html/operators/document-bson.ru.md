# Документы BSON

Документы BSON — библиотека libbson.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\bson`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение, обход и проверка BSON, включая Decimal128, OID и векторные значения. |

## Содержание

- [Построение документов](#purpose-building)
- [Значения и преобразования](#purpose-values)
- [Обход и поиск полей](#purpose-iteration)
- [Проверка и сравнение](#purpose-validation)
- [Чтение и запись](#purpose-io)
- [Память и контексты](#purpose-resources)

<a id="purpose-building"></a>
## Построение документов

Документ BSON состоит из именованных типизированных полей. Вложенные массивы и документы можно добавить готовыми либо построить между парными begin/end; array builder сам задаёт последовательные ключи массива.

### Последовательное построение массива

Array builder добавляет элементы в порядке вызовов и формирует числовые ключи BSON-массива.

| Аргументы | Назначение и использование |
| --- | --- |
| `bab`, `builder`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `value`, `child`, `iter`, `array`, `scope` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12515)
- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12528)
- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12541)
- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12554)
- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12567)
- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12582)
- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12597)
- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12610)
- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12623)
- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12637)
- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12650)
- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12664)
- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12677)
- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12690)
- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12703)
- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12716)
- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12729)
- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12742)
- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12755)
- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12768)
- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12780)
- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12792)
- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12804)
- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12816)
- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12829)
- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12843)
- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12858)
- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12872)
- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12885)
- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12899)
- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12912)
- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12924)
- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12938)
- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12951)
- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12964)
- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12977)
- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12990)
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13003) — Инициализировать out и переместить в него BSON. Построитель bab можно использовать повторно: новый массив начинается с индекса «0».
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13016)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13028) — Создать построитель массива BSON верхнего уровня.

### Плотные векторные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `view_out`, `view`, `element_count` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `binary_data`, `binary_data_len` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11839) — Если iter указывает на поддерживаемый тип вектора, преобразовать его в массив BSON и добавить в bson.
- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11854)
- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11869)
- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11884)
- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12354)
- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12370)
- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12386)
- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12402)
- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12418)
- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12434)
- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15359)
- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15425)
- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15506)
- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15584)
- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15677)
- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15782)

### Вложенные документы и массивы

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `child`, `value`, `array` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11768) — Добавить массив BSON в `bson`.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11783)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11798)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11813)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11826) — Завершить добавление массива в `bson`; после вызова `child` считается освобождённым и больше не используется.
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11899)
- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12040) — Добавить поле `BSON_TYPE_DOCUMENT` в `bson`.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12055) — Добавить в `bson` новое поле с именем `key`.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12070) — Завершить добавление документа в `bson`; после вызова `child` считается освобождённым и больше не используется.

### Скалярные поля

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `value`, `scope`, `iter` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11914) — Добавить двоичный буфер в документ BSON.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11931)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11948) — Добавить поле `BSON_TYPE_BOOL` в `bson`.
- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11963) — Добавить поле `BSON_TYPE_CODE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11978) — Добавить поле `BSON_TYPE_CODEWSCOPE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11994) — Добавить поле `BSON_TYPE_DATE_TIME` в `bson`.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12009)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12025) — Добавить поле `BSON_TYPE_DECIMAL128` в `bson`.
- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12083) — Добавить поле `BSON_TYPE_DOUBLE` в `bson`.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12098) — Добавить поле `BSON_TYPE_INT32` в `bson`.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12113) — Добавить поле `BSON_TYPE_INT64` в `bson`.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12128) — Добавить в `bson` поле, эквивалентное полю, на которое указывает `iter`.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12143) — Добавить поле `BSON_TYPE_MAXKEY` в `bson`.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12157) — Добавить поле `BSON_TYPE_MINKEY` в `bson`.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12171) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` с текущим временем UTC.
- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12185) — Добавить в `bson` поле со значением `NULL`.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12199) — Добавить в `bson` поле `BSON_TYPE_OID` из содержимого `oid`.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12214) — Добавить поле `BSON_TYPE_REGEX` в `bson`; `regex` содержит регулярное выражение, `options` — его параметры.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12230)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12247)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12263) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из `time_t value` — числа секунд от эпохи UNIX в UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12278) — Добавить поле `BSON_TYPE_TIMESTAMP` в `bson`.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12294) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из заданной структуры `timeval`.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12309)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12323) — Добавить в `bson` поле с ключом `key` и значением `value` в UTF-8.
- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12339)

### Создание и копирование документа

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter`, `b`, `context` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `first_exclude` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13155)
- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13191) — Инициализировать контекст с указанными флагами.
- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13203) — Скопировать `bson` в новую структуру `bson_t`.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13215) — Инициализировать dst и скопировать в него содержимое src.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13228) — Копирование в `dst` без вызова `bson_init()`.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13243)
- [`document\bson\bson_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13465) — Инициализировать bson_t.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13477)
- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13492) — Инициализировать bson_t по буферу data и его длине length.
- [`document\bson\bson_iter_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13843)
- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13856)
- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13870)
- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13884)
- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13899)
- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13913)
- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14386)
- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14411)
- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14449)
- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14465)
- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14478)
- [`document\bson\bson_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14552) — Выделить новую структуру `bson_t`.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14563) — Создать `bson_t` из заданных данных; `buf` содержит документ BSON либо равен нулевому указателю для выделения нового буфера.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14578) — Создать `bson_t`, скопировав данные из `data`, который должен содержать не менее `length` байтов.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14591)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14631)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14644) — Скопировать содержимое `src` в `dst`.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14731)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14744)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14757)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14770) — Преобразовать строку из 24 шестнадцатеричных символов в bson_oid_t без проверки входных данных.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14833)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14846)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14859)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14872)
- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14976) — Повторно инициализировать bson_t, как последовательность bson_destroy() и bson_init().
- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15017) — Создать bson_t с буфером не меньше size байтов; size должен быть меньше INT_MAX.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15297)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15968)

<a id="purpose-values"></a>
## Значения и преобразования

OID, Decimal128, строки и векторы имеют отдельные представления. Extended JSON переводит BSON в текст с выбранной степенью сохранения информации о типах.

### JSON-представление и чтение документов

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `data`, `len` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `opts`, `error` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12476)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12489)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12502)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13039) — Создать строку с `bson` в формате Canonical Extended JSON по спецификации MongoDB.
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13052) — Создать строку с `bson` в выбранном формате JSON по спецификации MongoDB Extended JSON.
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13066) — Создать строку с `bson` в формате Legacy JSON библиотеки libbson.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13079) — Создать строку с `bson` в формате Relaxed Extended JSON по спецификации MongoDB.
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14372)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14399)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14424)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14437)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14491)
- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14911)
- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14924)
- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15189)

### ObjectId и Decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | ObjectId или Decimal128 и их текстовое представление. ObjectId записывается 24 шестнадцатеричными символами; функции сравнения получают два OID. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13270)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13283)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13297)
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14605)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14618) — Сравнить oid1 и oid2 по соглашению qsort().
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14657)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14670) — Проверить равенство `oid1` и `oid2`.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14683)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14695) — Получить время создания `oid`.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14707)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14719) — Вычислить хеш DJB по байтам oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14783)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14796) — Преобразовать шестнадцатеричный символ 0–9, a–f или A–F в целое число.
- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14808)

### UTF-8

| Аргументы | Назначение и использование |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 с длиной в байтах либо одна кодовая точка Unicode. allow_null разрешает байт NUL внутри проверяемого диапазона. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15202)
- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15216)
- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15228)
- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15240)

### Представления, память и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | Значение/представление BSON, ключ поиска либо таблица аллокаторов. Domain/code и format формируют диагностическую ошибку. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13180) — Получить указатель на bson_context_t, используемый приложением по умолчанию.
- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13373) — Получить буфер данных `bson` длиной `bson->len` байтов.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13385)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13396)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13407)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13418)
- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13429)
- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13452) — Проверить наличие поля `key` в `bson`.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13506)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14540)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11323) — Найти ближайшую большую степень двойки для `v` за постоянное число операций.
- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15001)
- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15310)
- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15322)
- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15400)
- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15559)
- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15757)

<a id="example-capi_198a741c0cd2d423"></a>
#### Пример: `document\bson\bson_get_major_version`

Чтение старшей части версии библиотеки BSON.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_databases_mongo_c_driver\capi_198a741c0cd2d423(request := activeRequest)
```

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L58)

<a id="purpose-iteration"></a>
## Обход и поиск полей

Итератор указывает на одно поле документа. Его сначала инициализируют и перемещают к нужному полю, затем проверяют тип и читают значение; рекурсивный обход входит во вложенный документ или массив.

### Переход, поиск и посещение полей

| Аргументы | Назначение и использование |
| --- | --- |
| `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `dotkey` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `descendant`, `child`, `visitor`, `data` | Descendant/child получают итератор найденного или вложенного поля. Visitor задаёт обработчики типов, data передаётся им как пользовательский контекст. |

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13789)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13802)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13815)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13829)
- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13977)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13989)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14001) — Получить ключ, как bson_iter_key(), без проверки целостности.
- [`document\bson\bson_iter_next`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14013)
- [`document\bson\bson_iter_offset`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14025)
- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14061)
- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14076)
- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14089)
- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14102)
- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14115)
- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14128)
- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14141)
- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14154)
- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14167)
- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14181)
- [`document\bson\bson_iter_type`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14284)
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14296) — Получить тип, как bson_iter_type(), без проверки целостности.
- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14358)

### Чтение типизированного значения

| Аргументы | Назначение и использование |
| --- | --- |
| `iter`, `writer`, `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Места для прочитанного значения и его длины. Диапазоны массива, документа, binary и scope ссылаются на данные BSON; их время жизни связано с документом. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | Представление вектора, Decimal128, время или части специального значения; iter_a/iter_b задают два binary-значения для проверки равенства. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13530)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13544)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13556)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13568)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13580)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13595)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13608)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13620)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13632) — Получить логическое значение, как bson_iter_bool(), без проверки целостности.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13644)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13657) — Получить код, как bson_iter_code(), без проверки целостности.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13670)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13685)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13697)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13712)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13725) — Получить decimal128, как bson_iter_decimal128(), без проверки целостности.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13738)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13752)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13764) — Получить double, как bson_iter_double(), без проверки целостности.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13776)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13929)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13941) — Получить int32, как bson_iter_int32(), без проверки целостности.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13953)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13965) — Получить int64, как bson_iter_int64(), без проверки целостности.
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14037)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14049) — Получить OID, как bson_iter_oid(), без проверки целостности.
- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14194)
- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14207)
- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14220)
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14232) — Получить время, как bson_iter_time_t(), без проверки целостности.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14244)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14258)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14271) — Получить время, как bson_iter_timeval(), без проверки целостности.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14308)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14321) — Получить длину строки, на которую указывает iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14333) — Получить строку UTF-8, как bson_iter_utf8(), без проверки целостности.
- [`document\bson\bson_iter_value`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14346)
- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15346)
- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15412)
- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15493)
- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15571)
- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15664)
- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15769)
- [`document\bson\bson_writer_begin`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15919)
- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15932)
- [`document\bson\bson_writer_end`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15944)
- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15956)
- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15984)

<a id="purpose-validation"></a>
## Проверка и сравнение

Проверка BSON выявляет нарушения формата и может вернуть позицию ошибки. Сравнение документов и подсчёт ключей выполняют отдельные задачи и не заменяют валидацию.

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | Флаги проверки BSON и место ошибки/байтового смещения. Other задаёт второй документ для сравнения, тройка required_* — минимальную проверяемую версию. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13128)
- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13142) — Сравнить `bson` и `other` по правилам `qsort()`.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13258) — Подсчитать элементы в `bson`.
- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13336) — Проверить равенство `bson` и `other`.
- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15254) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15268) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15282) — Проверить документ BSON, обходя поля и проверяя их содержимое.

<a id="purpose-io"></a>
## Чтение и запись

Reader последовательно читает документы BSON из источника. Векторные представления отдельно читают и записывают элементы упакованных массивов; их доступный диапазон задаётся самим представлением.

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |
| `reader`, `reached_eof` | Reader хранит позицию чтения последовательности BSON; reached_eof получает признак достижения конца источника. |

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14821)
- [`document\bson\bson_reader_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14886)
- [`document\bson\bson_reader_reset`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14899)
- [`document\bson\bson_reader_tell`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14937)
- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15385)
- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15451)
- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15466)
- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15544)
- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15622)
- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15637)
- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15727)
- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15847)
- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15877)

<a id="purpose-resources"></a>
## Память и контексты

Создание, копирование и уничтожение определяют владение документом и его памятью. Представление над внешним буфером сохраняет зависимость от этого буфера; выделенные строки и документы освобождаются своими функциями.

### Документы и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `context`, `ctx` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13106)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13117)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13168) — Освободить `bson_context_t`, созданный через `bson_context_new()`.
- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13310) — Освободить ресурсы `bson`.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13322) — Удалить `bson`, как `bson_destroy()`; если `steal` ненулевой, вернуть буфер и передать владение им вызывающему коду.
- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14949)
- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14962)
- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14988)
- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15044)

### Представления векторных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_1` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15334)
- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15373)
- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15439)
- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15481)
- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15520)
- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15532)
- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15598)
- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15610)
- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15652)
- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15691)
- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15703)
- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15715)
- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15742)
- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15796)
- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15808)
- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15820)
- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15835)
- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15862)
- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15892)

### Память и строки

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Выравнивание/число/размер элементов для памяти, формат и значения для строки либо основание разбора числа. Endptr указывает на первый непрочитанный символ. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11742)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L11755)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12450)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L12463)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13092)
- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13349) — Сбросить bson_error_t в состояние без ошибки.
- [`document\bson\bson_free`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13361)
- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13440)
- [`document\bson\bson_isspace`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L13518)
- [`document\bson\bson_malloc`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14505)
- [`document\bson\bson_malloc0`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14517)
- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L14529)
- [`document\bson\bson_snprintf`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15029)
- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15057)
- [`document\bson\bson_strdup`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15070)
- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15082)
- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15095)
- [`document\bson\bson_strerror_r`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15108)
- [`document\bson\bson_strfreev`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15122)
- [`document\bson\bson_strncpy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15134)
- [`document\bson\bson_strndup`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15148)
- [`document\bson\bson_strnlen`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15161)
- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15174)
- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15904)
- [`document\bson\bson_zero_free`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L15996)

[Все группы операторов](../operators.ru.md)
