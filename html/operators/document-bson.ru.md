# Документы BSON

Документы BSON — библиотека libbson.

[Все группы операторов](../operators.ru.md)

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

- `document\bson\bson_array_builder_append_array`
- `document\bson\bson_array_builder_append_array_builder_begin`
- `document\bson\bson_array_builder_append_array_builder_end`
- `document\bson\bson_array_builder_append_array_from_vector`
- `document\bson\bson_array_builder_append_binary`
- `document\bson\bson_array_builder_append_binary_uninit`
- `document\bson\bson_array_builder_append_bool`
- `document\bson\bson_array_builder_append_code`
- `document\bson\bson_array_builder_append_code_with_scope`
- `document\bson\bson_array_builder_append_date_time`
- `document\bson\bson_array_builder_append_dbpointer`
- `document\bson\bson_array_builder_append_decimal128`
- `document\bson\bson_array_builder_append_document`
- `document\bson\bson_array_builder_append_document_begin`
- `document\bson\bson_array_builder_append_document_end`
- `document\bson\bson_array_builder_append_double`
- `document\bson\bson_array_builder_append_int32`
- `document\bson\bson_array_builder_append_int64`
- `document\bson\bson_array_builder_append_iter`
- `document\bson\bson_array_builder_append_maxkey`
- `document\bson\bson_array_builder_append_minkey`
- `document\bson\bson_array_builder_append_now_utc`
- `document\bson\bson_array_builder_append_null`
- `document\bson\bson_array_builder_append_oid`
- `document\bson\bson_array_builder_append_regex`
- `document\bson\bson_array_builder_append_regex_w_len`
- `document\bson\bson_array_builder_append_symbol`
- `document\bson\bson_array_builder_append_time_t`
- `document\bson\bson_array_builder_append_timestamp`
- `document\bson\bson_array_builder_append_timeval`
- `document\bson\bson_array_builder_append_undefined`
- `document\bson\bson_array_builder_append_utf8`
- `document\bson\bson_array_builder_append_value`
- `document\bson\bson_array_builder_append_vector_elements`
- `document\bson\bson_array_builder_append_vector_float32_elements`
- `document\bson\bson_array_builder_append_vector_int8_elements`
- `document\bson\bson_array_builder_append_vector_packed_bit_elements`
- `document\bson\bson_array_builder_build` — Инициализировать out и переместить в него BSON. Построитель bab можно использовать повторно: новый массив начинается с индекса «0».
- `document\bson\bson_array_builder_destroy`
- `document\bson\bson_array_builder_new` — Создать построитель массива BSON верхнего уровня.

### Плотные векторные значения

- `document\bson\bson_append_array_from_vector` — Если iter указывает на поддерживаемый тип вектора, преобразовать его в массив BSON и добавить в bson.
- `document\bson\bson_append_array_from_vector_float32`
- `document\bson\bson_append_array_from_vector_int8`
- `document\bson\bson_append_array_from_vector_packed_bit`
- `document\bson\bson_append_vector_float32_from_array`
- `document\bson\bson_append_vector_float32_uninit`
- `document\bson\bson_append_vector_int8_from_array`
- `document\bson\bson_append_vector_int8_uninit`
- `document\bson\bson_append_vector_packed_bit_from_array`
- `document\bson\bson_append_vector_packed_bit_uninit`
- `document\bson\bson_vector_float32_const_view_init`
- `document\bson\bson_vector_float32_view_init`
- `document\bson\bson_vector_int8_const_view_init`
- `document\bson\bson_vector_int8_view_init`
- `document\bson\bson_vector_packed_bit_const_view_init`
- `document\bson\bson_vector_packed_bit_view_init`

### Вложенные документы и массивы

- `document\bson\bson_append_array` — Добавить массив BSON в `bson`.
- `document\bson\bson_append_array_begin`
- `document\bson\bson_append_array_builder_begin`
- `document\bson\bson_append_array_builder_end`
- `document\bson\bson_append_array_end` — Завершить добавление массива в `bson`; после вызова `child` считается освобождённым и больше не используется.
- `document\bson\bson_append_array_unsafe_begin`
- `document\bson\bson_append_document` — Добавить поле `BSON_TYPE_DOCUMENT` в `bson`.
- `document\bson\bson_append_document_begin` — Добавить в `bson` новое поле с именем `key`.
- `document\bson\bson_append_document_end` — Завершить добавление документа в `bson`; после вызова `child` считается освобождённым и больше не используется.

### Скалярные поля

- `document\bson\bson_append_binary` — Добавить двоичный буфер в документ BSON.
- `document\bson\bson_append_binary_uninit`
- `document\bson\bson_append_bool` — Добавить поле `BSON_TYPE_BOOL` в `bson`.
- `document\bson\bson_append_code` — Добавить поле `BSON_TYPE_CODE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- `document\bson\bson_append_code_with_scope` — Добавить поле `BSON_TYPE_CODEWSCOPE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- `document\bson\bson_append_date_time` — Добавить поле `BSON_TYPE_DATE_TIME` в `bson`.
- `document\bson\bson_append_dbpointer`
- `document\bson\bson_append_decimal128` — Добавить поле `BSON_TYPE_DECIMAL128` в `bson`.
- `document\bson\bson_append_double` — Добавить поле `BSON_TYPE_DOUBLE` в `bson`.
- `document\bson\bson_append_int32` — Добавить поле `BSON_TYPE_INT32` в `bson`.
- `document\bson\bson_append_int64` — Добавить поле `BSON_TYPE_INT64` в `bson`.
- `document\bson\bson_append_iter` — Добавить в `bson` поле, эквивалентное полю, на которое указывает `iter`.
- `document\bson\bson_append_maxkey` — Добавить поле `BSON_TYPE_MAXKEY` в `bson`.
- `document\bson\bson_append_minkey` — Добавить поле `BSON_TYPE_MINKEY` в `bson`.
- `document\bson\bson_append_now_utc` — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` с текущим временем UTC.
- `document\bson\bson_append_null` — Добавить в `bson` поле со значением `NULL`.
- `document\bson\bson_append_oid` — Добавить в `bson` поле `BSON_TYPE_OID` из содержимого `oid`.
- `document\bson\bson_append_regex` — Добавить поле `BSON_TYPE_REGEX` в `bson`; `regex` содержит регулярное выражение, `options` — его параметры.
- `document\bson\bson_append_regex_w_len`
- `document\bson\bson_append_symbol`
- `document\bson\bson_append_time_t` — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из `time_t value` — числа секунд от эпохи UNIX в UTC.
- `document\bson\bson_append_timestamp` — Добавить поле `BSON_TYPE_TIMESTAMP` в `bson`.
- `document\bson\bson_append_timeval` — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из заданной структуры `timeval`.
- `document\bson\bson_append_undefined`
- `document\bson\bson_append_utf8` — Добавить в `bson` поле с ключом `key` и значением `value` в UTF-8.
- `document\bson\bson_append_value`

### Создание и копирование документа

- `document\bson\bson_concat`
- `document\bson\bson_context_new` — Инициализировать контекст с указанными флагами.
- `document\bson\bson_copy` — Скопировать `bson` в новую структуру `bson_t`.
- `document\bson\bson_copy_to` — Инициализировать dst и скопировать в него содержимое src.
- `document\bson\bson_copy_to_excluding_noinit` — Копирование в `dst` без вызова `bson_init()`.
- `document\bson\bson_copy_to_excluding_noinit_va`
- `document\bson\bson_init` — Инициализировать bson_t.
- `document\bson\bson_init_from_json`
- `document\bson\bson_init_static` — Инициализировать bson_t по буферу data и его длине length.
- `document\bson\bson_iter_init`
- `document\bson\bson_iter_init_find`
- `document\bson\bson_iter_init_find_case`
- `document\bson\bson_iter_init_find_w_len`
- `document\bson\bson_iter_init_from_data`
- `document\bson\bson_iter_init_from_data_at_offset`
- `document\bson\bson_json_data_reader_new`
- `document\bson\bson_json_opts_new`
- `document\bson\bson_json_reader_new`
- `document\bson\bson_json_reader_new_from_fd`
- `document\bson\bson_json_reader_new_from_file`
- `document\bson\bson_new` — Выделить новую структуру `bson_t`.
- `document\bson\bson_new_from_buffer` — Создать `bson_t` из заданных данных; `buf` содержит документ BSON либо равен нулевому указателю для выделения нового буфера.
- `document\bson\bson_new_from_data` — Создать `bson_t`, скопировав данные из `data`, который должен содержать не менее `length` байтов.
- `document\bson\bson_new_from_json`
- `document\bson\bson_oid_copy`
- `document\bson\bson_oid_copy_unsafe` — Скопировать содержимое `src` в `dst`.
- `document\bson\bson_oid_init`
- `document\bson\bson_oid_init_from_data`
- `document\bson\bson_oid_init_from_string`
- `document\bson\bson_oid_init_from_string_unsafe` — Преобразовать строку из 24 шестнадцатеричных символов в bson_oid_t без проверки входных данных.
- `document\bson\bson_reader_new_from_data`
- `document\bson\bson_reader_new_from_fd`
- `document\bson\bson_reader_new_from_file`
- `document\bson\bson_reader_new_from_handle`
- `document\bson\bson_reinit` — Повторно инициализировать bson_t, как последовательность bson_destroy() и bson_init().
- `document\bson\bson_sized_new` — Создать bson_t с буфером не меньше size байтов; size должен быть меньше INT_MAX.
- `document\bson\bson_value_copy`
- `document\bson\bson_writer_new`

<a id="purpose-values"></a>
## Значения и преобразования

OID, Decimal128, строки и векторы имеют отдельные представления. Extended JSON переводит BSON в текст с выбранной степенью сохранения информации о типах.

### JSON-представление и чтение документов

- `document\bson\bson_array_as_canonical_extended_json`
- `document\bson\bson_array_as_legacy_extended_json`
- `document\bson\bson_array_as_relaxed_extended_json`
- `document\bson\bson_as_canonical_extended_json` — Создать строку с `bson` в формате Canonical Extended JSON по спецификации MongoDB.
- `document\bson\bson_as_json_with_opts` — Создать строку с `bson` в выбранном формате JSON по спецификации MongoDB Extended JSON.
- `document\bson\bson_as_legacy_extended_json` — Создать строку с `bson` в формате Legacy JSON библиотеки libbson.
- `document\bson\bson_as_relaxed_extended_json` — Создать строку с `bson` в формате Relaxed Extended JSON по спецификации MongoDB.
- `document\bson\bson_json_data_reader_ingest`
- `document\bson\bson_json_opts_destroy`
- `document\bson\bson_json_opts_set_outermost_array`
- `document\bson\bson_json_reader_destroy`
- `document\bson\bson_json_reader_read`
- `document\bson\bson_reader_set_destroy_func`
- `document\bson\bson_reader_set_read_func`
- `document\bson\bson_utf8_escape_for_json`

### ObjectId и Decimal128

- `document\bson\bson_decimal128_from_string`
- `document\bson\bson_decimal128_from_string_w_len`
- `document\bson\bson_decimal128_to_string`
- `document\bson\bson_oid_compare`
- `document\bson\bson_oid_compare_unsafe` — Сравнить oid1 и oid2 по соглашению qsort().
- `document\bson\bson_oid_equal`
- `document\bson\bson_oid_equal_unsafe` — Проверить равенство `oid1` и `oid2`.
- `document\bson\bson_oid_get_time_t`
- `document\bson\bson_oid_get_time_t_unsafe` — Получить время создания `oid`.
- `document\bson\bson_oid_hash`
- `document\bson\bson_oid_hash_unsafe` — Вычислить хеш DJB по байтам oid.
- `document\bson\bson_oid_is_valid`
- `document\bson\bson_oid_parse_hex_char` — Преобразовать шестнадцатеричный символ 0–9, a–f или A–F в целое число.
- `document\bson\bson_oid_to_string`

### UTF-8

- `document\bson\bson_utf8_from_unichar`
- `document\bson\bson_utf8_get_char`
- `document\bson\bson_utf8_next_char`
- `document\bson\bson_utf8_validate`

### Представления, память и сведения о версии

- `document\bson\bson_context_get_default` — Получить указатель на bson_context_t, используемый приложением по умолчанию.
- `document\bson\bson_get_data` — Получить буфер данных `bson` длиной `bson->len` байтов.
- `document\bson\bson_get_major_version`
- `document\bson\bson_get_micro_version`
- `document\bson\bson_get_minor_version`
- `document\bson\bson_get_monotonic_time`
- `document\bson\bson_get_version`
- `document\bson\bson_has_field` — Проверить наличие поля `key` в `bson`.
- `document\bson\bson_is_power_of_two`
- `document\bson\bson_mem_set_vtable`
- `document\bson\bson_next_power_of_two` — Найти ближайшую большую степень двойки для `v` за постоянное число операций.
- `document\bson\bson_set_error`
- `document\bson\bson_value_destroy`
- `document\bson\bson_vector_binary_view_impl_as_const`
- `document\bson\bson_vector_float32_view_as_const`
- `document\bson\bson_vector_int8_view_as_const`
- `document\bson\bson_vector_packed_bit_view_as_const`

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

- `document\bson\bson_iter_find`
- `document\bson\bson_iter_find_case`
- `document\bson\bson_iter_find_descendant`
- `document\bson\bson_iter_find_w_len`
- `document\bson\bson_iter_key`
- `document\bson\bson_iter_key_len`
- `document\bson\bson_iter_key_unsafe` — Получить ключ, как bson_iter_key(), без проверки целостности.
- `document\bson\bson_iter_next`
- `document\bson\bson_iter_offset`
- `document\bson\bson_iter_overwrite_binary`
- `document\bson\bson_iter_overwrite_bool`
- `document\bson\bson_iter_overwrite_date_time`
- `document\bson\bson_iter_overwrite_decimal128`
- `document\bson\bson_iter_overwrite_double`
- `document\bson\bson_iter_overwrite_int32`
- `document\bson\bson_iter_overwrite_int64`
- `document\bson\bson_iter_overwrite_oid`
- `document\bson\bson_iter_overwrite_timestamp`
- `document\bson\bson_iter_recurse`
- `document\bson\bson_iter_type`
- `document\bson\bson_iter_type_unsafe` — Получить тип, как bson_iter_type(), без проверки целостности.
- `document\bson\bson_iter_visit_all`

### Чтение типизированного значения

- `document\bson\bson_iter_array`
- `document\bson\bson_iter_as_bool`
- `document\bson\bson_iter_as_double`
- `document\bson\bson_iter_as_int64`
- `document\bson\bson_iter_binary`
- `document\bson\bson_iter_binary_equal`
- `document\bson\bson_iter_binary_subtype`
- `document\bson\bson_iter_bool`
- `document\bson\bson_iter_bool_unsafe` — Получить логическое значение, как bson_iter_bool(), без проверки целостности.
- `document\bson\bson_iter_code`
- `document\bson\bson_iter_code_unsafe` — Получить код, как bson_iter_code(), без проверки целостности.
- `document\bson\bson_iter_codewscope`
- `document\bson\bson_iter_date_time`
- `document\bson\bson_iter_dbpointer`
- `document\bson\bson_iter_decimal128`
- `document\bson\bson_iter_decimal128_unsafe` — Получить decimal128, как bson_iter_decimal128(), без проверки целостности.
- `document\bson\bson_iter_document`
- `document\bson\bson_iter_double`
- `document\bson\bson_iter_double_unsafe` — Получить double, как bson_iter_double(), без проверки целостности.
- `document\bson\bson_iter_dup_utf8`
- `document\bson\bson_iter_int32`
- `document\bson\bson_iter_int32_unsafe` — Получить int32, как bson_iter_int32(), без проверки целостности.
- `document\bson\bson_iter_int64`
- `document\bson\bson_iter_int64_unsafe` — Получить int64, как bson_iter_int64(), без проверки целостности.
- `document\bson\bson_iter_oid`
- `document\bson\bson_iter_oid_unsafe` — Получить OID, как bson_iter_oid(), без проверки целостности.
- `document\bson\bson_iter_regex`
- `document\bson\bson_iter_symbol`
- `document\bson\bson_iter_time_t`
- `document\bson\bson_iter_time_t_unsafe` — Получить время, как bson_iter_time_t(), без проверки целостности.
- `document\bson\bson_iter_timestamp`
- `document\bson\bson_iter_timeval`
- `document\bson\bson_iter_timeval_unsafe` — Получить время, как bson_iter_timeval(), без проверки целостности.
- `document\bson\bson_iter_utf8`
- `document\bson\bson_iter_utf8_len_unsafe` — Получить длину строки, на которую указывает iter.
- `document\bson\bson_iter_utf8_unsafe` — Получить строку UTF-8, как bson_iter_utf8(), без проверки целостности.
- `document\bson\bson_iter_value`
- `document\bson\bson_vector_float32_const_view_from_iter`
- `document\bson\bson_vector_float32_view_from_iter`
- `document\bson\bson_vector_int8_const_view_from_iter`
- `document\bson\bson_vector_int8_view_from_iter`
- `document\bson\bson_vector_packed_bit_const_view_from_iter`
- `document\bson\bson_vector_packed_bit_view_from_iter`
- `document\bson\bson_writer_begin`
- `document\bson\bson_writer_destroy`
- `document\bson\bson_writer_end`
- `document\bson\bson_writer_get_length`
- `document\bson\bson_writer_rollback`

<a id="purpose-validation"></a>
## Проверка и сравнение

Проверка BSON выявляет нарушения формата и может вернуть позицию ошибки. Сравнение документов и подсчёт ключей выполняют отдельные задачи и не заменяют валидацию.

- `document\bson\bson_check_version`
- `document\bson\bson_compare` — Сравнить `bson` и `other` по правилам `qsort()`.
- `document\bson\bson_count_keys` — Подсчитать элементы в `bson`.
- `document\bson\bson_equal` — Проверить равенство `bson` и `other`.
- `document\bson\bson_validate` — Проверить документ BSON, обходя поля и проверяя их содержимое.
- `document\bson\bson_validate_with_error` — Проверить документ BSON, обходя поля и проверяя их содержимое.
- `document\bson\bson_validate_with_error_and_offset` — Проверить документ BSON, обходя поля и проверяя их содержимое.

<a id="purpose-io"></a>
## Чтение и запись

Reader последовательно читает документы BSON из источника. Векторные представления отдельно читают и записывают элементы упакованных массивов; их доступный диапазон задаётся самим представлением.

- `document\bson\bson_reader_destroy`
- `document\bson\bson_reader_read`
- `document\bson\bson_reader_reset`
- `document\bson\bson_reader_tell`
- `document\bson\bson_vector_float32_const_view_read`
- `document\bson\bson_vector_float32_view_read`
- `document\bson\bson_vector_float32_view_write`
- `document\bson\bson_vector_int8_const_view_read`
- `document\bson\bson_vector_int8_view_read`
- `document\bson\bson_vector_int8_view_write`
- `document\bson\bson_vector_packed_bit_const_view_read_packed`
- `document\bson\bson_vector_packed_bit_view_read_packed`
- `document\bson\bson_vector_packed_bit_view_write_packed`

<a id="purpose-resources"></a>
## Память и контексты

Создание, копирование и уничтожение определяют владение документом и его памятью. Представление над внешним буфером сохраняет зависимость от этого буфера; выделенные строки и документы освобождаются своими функциями.

### Документы и контексты

- `document\bson\bson_bcon_magic`
- `document\bson\bson_bcone_magic`
- `document\bson\bson_context_destroy` — Освободить `bson_context_t`, созданный через `bson_context_new()`.
- `document\bson\bson_destroy` — Освободить ресурсы `bson`.
- `document\bson\bson_destroy_with_steal` — Удалить `bson`, как `bson_destroy()`; если `steal` ненулевой, вернуть буфер и передать владение им вызывающему коду.
- `document\bson\bson_realloc`
- `document\bson\bson_realloc_ctx`
- `document\bson\bson_reserve_buffer`
- `document\bson\bson_steal`

### Представления векторных данных

- `document\bson\bson_vector_float32_binary_data_length`
- `document\bson\bson_vector_float32_const_view_length`
- `document\bson\bson_vector_float32_view_length`
- `document\bson\bson_vector_int8_binary_data_length`
- `document\bson\bson_vector_int8_const_view_length`
- `document\bson\bson_vector_int8_const_view_pointer`
- `document\bson\bson_vector_int8_view_length`
- `document\bson\bson_vector_int8_view_pointer`
- `document\bson\bson_vector_packed_bit_binary_data_length`
- `document\bson\bson_vector_packed_bit_const_view_length`
- `document\bson\bson_vector_packed_bit_const_view_length_bytes`
- `document\bson\bson_vector_packed_bit_const_view_padding`
- `document\bson\bson_vector_packed_bit_const_view_unpack_bool`
- `document\bson\bson_vector_packed_bit_view_length`
- `document\bson\bson_vector_packed_bit_view_length_bytes`
- `document\bson\bson_vector_packed_bit_view_pack_bool`
- `document\bson\bson_vector_packed_bit_view_padding`
- `document\bson\bson_vector_packed_bit_view_unpack_bool`
- `document\bson\bson_vector_padding_from_header_byte_1`

### Память и строки

- `document\bson\bson_aligned_alloc`
- `document\bson\bson_aligned_alloc0`
- `document\bson\bson_array_alloc`
- `document\bson\bson_array_alloc0`
- `document\bson\bson_ascii_strtoll`
- `document\bson\bson_error_clear` — Сбросить bson_error_t в состояние без ошибки.
- `document\bson\bson_free`
- `document\bson\bson_gettimeofday`
- `document\bson\bson_isspace`
- `document\bson\bson_malloc`
- `document\bson\bson_malloc0`
- `document\bson\bson_mem_restore_vtable`
- `document\bson\bson_snprintf`
- `document\bson\bson_strcasecmp`
- `document\bson\bson_strdup`
- `document\bson\bson_strdup_printf`
- `document\bson\bson_strdupv_printf`
- `document\bson\bson_strerror_r`
- `document\bson\bson_strfreev`
- `document\bson\bson_strncpy`
- `document\bson\bson_strndup`
- `document\bson\bson_strnlen`
- `document\bson\bson_uint32_to_string`
- `document\bson\bson_vsnprintf`
- `document\bson\bson_zero_free`

[Все группы операторов](../operators.ru.md)
