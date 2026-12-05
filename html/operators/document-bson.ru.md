# Документы BSON

Документы BSON — библиотека libbson.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\bson`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L21289) | Построение, обход и проверка BSON, включая Decimal128, OID и векторные значения. |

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

- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L22987)
- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L22998)
- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L23003)
- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L23036)
- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L21933)
- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L21938)
- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L21502)
- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L23052)
- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L23064)
- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L21607)
- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L23025)
- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L23109)
- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L23114)
- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L23008)
- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L23013)
- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L21561)
- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L21584)
- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L21612)
- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L23041)
- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L22951)
- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L22956)
- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L22961)
- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L22966)
- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L23075)
- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L23098)
- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L22240)
- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L21951)
- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L22601)
- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L22638)
- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L23119)
- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L22971)
- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L21956)
- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L23124)
- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L23256)
- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L21710)
- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L21715)
- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L21720)
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L23086) — Инициализировать out и переместить в него BSON. Построитель bab можно использовать повторно: новый массив начинается с индекса «0».
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L22976)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L22702) — Создать построитель массива BSON верхнего уровня.

### Плотные векторные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `view_out`, `view`, `element_count` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `binary_data`, `binary_data_len` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L22294) — Если iter указывает на поддерживаемый тип вектора, преобразовать его в массив BSON и добавить в bson.
- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L22216)
- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L22221)
- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L22226)
- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L22102)
- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L22171)
- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L22107)
- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L22176)
- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L22112)
- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L22181)
- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L22564)
- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L22569)
- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L22574)
- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L22579)
- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L22584)
- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L22589)

### Вложенные документы и массивы

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `child`, `value`, `array` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L22253) — Добавить массив BSON в `bson`.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/document.lm2#L22266)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L22271)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L23160)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L23165) — Завершить добавление массива в `bson`; после вызова `child` считается освобождённым и больше не используется.
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L22276)
- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L22343) — Добавить поле `BSON_TYPE_DOCUMENT` в `bson`.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L22281) — Добавить в `bson` новое поле с именем `key`.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L23170) — Завершить добавление документа в `bson`; после вызова `child` считается освобождённым и больше не используется.

### Скалярные поля

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `value`, `scope`, `iter` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L22197) — Добавить двоичный буфер в документ BSON.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L22202)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L22026) — Добавить поле `BSON_TYPE_BOOL` в `bson`.
- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L22312) — Добавить поле `BSON_TYPE_CODE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L22126) — Добавить поле `BSON_TYPE_CODEWSCOPE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L22068) — Добавить поле `BSON_TYPE_DATE_TIME` в `bson`.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L22088)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L22338) — Добавить поле `BSON_TYPE_DECIMAL128` в `bson`.
- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L22040) — Добавить поле `BSON_TYPE_DOUBLE` в `bson`.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L22054) — Добавить поле `BSON_TYPE_INT32` в `bson`.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L22073) — Добавить поле `BSON_TYPE_INT64` в `bson`.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L22299) — Добавить в `bson` поле, эквивалентное полю, на которое указывает `iter`.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21968) — Добавить поле `BSON_TYPE_MAXKEY` в `bson`.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21973) — Добавить поле `BSON_TYPE_MINKEY` в `bson`.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21978) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` с текущим временем UTC.
- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L21983) — Добавить в `bson` поле со значением `NULL`.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L22325) — Добавить в `bson` поле `BSON_TYPE_OID` из содержимого `oid`.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L22140) — Добавить поле `BSON_TYPE_REGEX` в `bson`; `regex` содержит регулярное выражение, `options` — его параметры.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L22156)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L22368)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L22387) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из `time_t value` — числа секунд от эпохи UNIX в UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L22402) — Добавить поле `BSON_TYPE_TIMESTAMP` в `bson`.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L22348) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из заданной структуры `timeval`.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21988)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L22373) — Добавить в `bson` поле с ключом `key` и значением `value` в UTF-8.
- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L22353)

### Создание и копирование документа

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter`, `b`, `context` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `first_exclude` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L23288)
- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L22799) — Инициализировать контекст с указанными флагами.
- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L23134) — Скопировать `bson` в новую структуру `bson_t`.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L23899) — Инициализировать dst и скопировать в него содержимое src.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/document.lm2#L22551) — Копирование в `dst` без вызова `bson_init()`.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L22479)
- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L22936) — Инициализировать bson_t.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L22537)
- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L22415) — Инициализировать bson_t по буферу data и его длине length.
- [`document\bson\bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L23483)
- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L23495)
- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L23500)
- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L22465)
- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L22439)
- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L22494)
- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L21330)
- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L21372)
- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L21673)
- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L21342)
- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L23314)
- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L22752) — Выделить новую структуру `bson_t`.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L22508) — Создать `bson_t` из заданных данных; `buf` содержит документ BSON либо равен нулевому указателю для выделения нового буфера.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L21731) — Создать `bson_t`, скопировав данные из `data`, который должен содержать не менее `length` байтов.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L21907)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L23904)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23909) — Скопировать содержимое `src` в `dst`.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L23781)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L23792)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L23803)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23808) — Преобразовать строку из 24 шестнадцатеричных символов в bson_oid_t без проверки входных данных.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L21736)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L21347)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L23829)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L21686)
- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L22941) — Повторно инициализировать bson_t, как последовательность bson_destroy() и bson_init().
- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L22840) — Создать bson_t с буфером не меньше size байтов; size должен быть меньше INT_MAX.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L23914)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L22523)

<a id="purpose-values"></a>
## Значения и преобразования

OID, Decimal128, строки и векторы имеют отдельные представления. Extended JSON переводит BSON в текст с выбранной степенью сохранения информации о типах.

### JSON-представление и чтение документов

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `data`, `len` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `opts`, `error` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23192)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23197)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23202)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23207) — Создать строку с `bson` в формате Canonical Extended JSON по спецификации MongoDB.
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L23229) — Создать строку с `bson` в выбранном формате JSON по спецификации MongoDB Extended JSON.
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23212) — Создать строку с `bson` в формате Legacy JSON библиотеки libbson.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23217) — Создать строку с `bson` в формате Relaxed Extended JSON по спецификации MongoDB.
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L22451)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L23818)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L21524)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L23839)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L23866)
- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L21653)
- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L21658)
- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L21802)

### ObjectId и Decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | ObjectId или Decimal128 и их текстовое представление. ObjectId записывается 24 шестнадцатеричными символами; функции сравнения получают два OID. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L23935)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L21641)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L23277)
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L23755)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23760) — Сравнить oid1 и oid2 по соглашению qsort().
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L23765)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23770) — Проверить равенство `oid1` и `oid2`.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L23729)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23734) — Получить время создания `oid`.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L23739)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23744) — Вычислить хеш DJB по байтам oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L21780)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L21295) — Преобразовать шестнадцатеричный символ 0–9, a–f или A–F в целое число.
- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L21698)

### UTF-8

| Аргументы | Назначение и использование |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 с длиной в байтах либо одна кодовая точка Unicode. allow_null разрешает байт NUL внутри проверяемого диапазона. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L22678)
- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L23965)
- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L23970)
- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L21815)

### Представления, память и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | Значение/представление BSON, ключ поиска либо таблица аллокаторов. Domain/code и format формируют диагностическую ошибку. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L22717) — Получить указатель на bson_context_t, используемый приложением по умолчанию.
- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L23149) — Получить буфер данных `bson` длиной `bson->len` байтов.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L22722)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L22727)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L22732)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L22737)
- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L22742)
- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L23181) — Проверить наличие поля `key` в `bson`.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L24073)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L24026)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L26345) — Найти ближайшую большую степень двойки для `v` за постоянное число операций.
- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/document.lm2#L22665)
- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L23980)
- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L22850)
- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L22860)
- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L22880)
- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L22910)

<a id="example-capi_198a741c0cd2d423"></a>
#### Пример: `document\bson\bson_get_major_version`

Чтение старшей части версии библиотеки BSON.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\bson\mongo_c_driver\prepared\bson_get_major_version(request := activeRequest)
```

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L59)

<a id="purpose-iteration"></a>
## Обход и поиск полей

Итератор указывает на одно поле документа. Его сначала инициализируют и перемещают к нужному полю, затем проверяют тип и читают значение; рекурсивный обход входит во вложенный документ или массив.

### Переход, поиск и посещение полей

| Аргументы | Назначение и использование |
| --- | --- |
| `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `dotkey` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `descendant`, `child`, `visitor`, `data` | Descendant/child получают итератор найденного или вложенного поля. Visitor задаёт обработчики типов, data передаётся им как пользовательский контекст. |

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L23575)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L23580)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L23564)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L22000)
- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L23389)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L23394)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23399) — Получить ключ, как bson_iter_key(), без проверки целостности.
- [`document\bson\bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L23404)
- [`document\bson\bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L23409)
- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L21842)
- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L21513)
- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L21623)
- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L23692)
- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L21572)
- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L21595)
- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L21628)
- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L23697)
- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L22650)
- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L23511)
- [`document\bson\bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L23434)
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23439) — Получить тип, как bson_iter_type(), без проверки целостности.
- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L23709)

### Чтение типизированного значения

| Аргументы | Назначение и использование |
| --- | --- |
| `iter`, `writer`, `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Места для прочитанного значения и его длины. Диапазоны массива, документа, binary и scope ссылаются на данные BSON; их время жизни связано с документом. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | Представление вектора, Decimal128, время или части специального значения; iter_a/iter_b задают два binary-значения для проверки равенства. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L23472)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L23324)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L23329)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L23334)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L23653)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L23460)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L23339)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L23344)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23349) — Получить логическое значение, как bson_iter_bool(), без проверки целостности.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L23591)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23596) — Получить код, как bson_iter_code(), без проверки целостности.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L23629)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L23354)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L23524)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L23535)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23540) — Получить decimal128, как bson_iter_decimal128(), без проверки целостности.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L23552)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L23359)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23364) — Получить double, как bson_iter_double(), без проверки целостности.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L23601)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L23369)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23374) — Получить int32, как bson_iter_int32(), без проверки целостности.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L23379)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23384) — Получить int64, как bson_iter_int64(), без проверки целостности.
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L23414)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23419) — Получить OID, как bson_iter_oid(), без проверки целостности.
- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L23640)
- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L23606)
- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L23424)
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23429) — Получить время, как bson_iter_time_t(), без проверки целостности.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L23665)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L23676)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23681) — Получить время, как bson_iter_timeval(), без проверки целостности.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L23611)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23444) — Получить длину строки, на которую указывает iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23616) — Получить строку UTF-8, как bson_iter_utf8(), без проверки целостности.
- [`document\bson\bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L23449)
- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L23991)
- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L23996)
- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L24001)
- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L24006)
- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L24011)
- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L24016)
- [`document\bson\bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L24062)
- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L24036)
- [`document\bson\bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L24041)
- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L24046)
- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L24051)

<a id="purpose-validation"></a>
## Проверка и сравнение

Проверка BSON выявляет нарушения формата и может вернуть позицию ошибки. Сравнение документов и подсчёт ключей выполняют отдельные задачи и не заменяют валидацию.

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | Флаги проверки BSON и место ошибки/байтового смещения. Other задаёт второй документ для сравнения, тройка required_* — минимальную проверяемую версию. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L21318)
- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L23240) — Сравнить `bson` и `other` по правилам `qsort()`.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L23139) — Подсчитать элементы в `bson`.
- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L23245) — Проверить равенство `bson` и `other`.
- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L21895) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L21883) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L21829) — Проверить документ BSON, обходя поля и проверяя их содержимое.

<a id="purpose-io"></a>
## Чтение и запись

Reader последовательно читает документы BSON из источника. Векторные представления отдельно читают и записывают элементы упакованных массивов; их доступный диапазон задаётся самим представлением.

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |
| `reader`, `reached_eof` | Reader хранит позицию чтения последовательности BSON; reached_eof получает признак достижения конца источника. |

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L23844)
- [`document\bson\bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L23877)
- [`document\bson\bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L23849)
- [`document\bson\bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L23854)
- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L21466)
- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L21471)
- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L21448)
- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L21476)
- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L21490)
- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L21453)
- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L21399)
- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L21404)
- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L21386)

<a id="purpose-resources"></a>
## Память и контексты

Создание, копирование и уничтожение определяют владение документом и его памятью. Представление над внешним буфером сохраняет зависимость от этого буфера; выделенные строки и документы освобождаются своими функциями.

### Документы и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `context`, `ctx` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L22707)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L22712)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L23266) — Освободить `bson_context_t`, созданный через `bson_context_new()`.
- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L23144) — Освободить ресурсы `bson`.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L21537) — Удалить `bson`, как `bson_destroy()`; если `steal` ненулевой, вернуть буфер и передать владение им вызывающему коду.
- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L21747)
- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L21919)
- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L22625)
- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L23293)

### Представления векторных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_1` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22779)
- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L22855)
- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L22865)
- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22784)
- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L22870)
- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L22875)
- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L22885)
- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L22890)
- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22789)
- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L22895)
- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L22900)
- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L22905)
- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L21430)
- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L22915)
- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L22920)
- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L21417)
- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L22925)
- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L21435)
- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L24084)

### Память и строки

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Выравнивание/число/размер элементов для памяти, формат и значения для строки либо основание разбора числа. Endptr указывает на первый непрочитанный символ. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L22764)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22769)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L22825)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22830)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L22012)
- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L23303) — Сбросить bson_error_t в состояние без ошибки.
- [`document\bson\bson_free`](../../docs/core_catalog/bindings/document.lm2#L23719)
- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L23955)
- [`document\bson\bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L21306)
- [`document\bson\bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L22809)
- [`document\bson\bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L22814)
- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L22747)
- [`document\bson\bson_snprintf`](../../docs/core_catalog/bindings/document.lm2#L21870)
- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L23888)
- [`document\bson\bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L23924)
- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/bindings/document.lm2#L21549)
- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L22613)
- [`document\bson\bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L21360)
- [`document\bson\bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L23945)
- [`document\bson\bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L22427)
- [`document\bson\bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L21791)
- [`document\bson\bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L21769)
- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L22692)
- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L21856)
- [`document\bson\bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L21758)

[Все группы операторов](../operators.ru.md)
