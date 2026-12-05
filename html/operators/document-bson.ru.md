# Документы BSON

Документы BSON — библиотека libbson.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\bson`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L23631) | Построение, обход и проверка BSON, включая Decimal128, OID и векторные значения. |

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

- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L29878)
- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L29879)
- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L29880)
- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L29881)
- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L29882)
- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L29883)
- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L29884)
- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L29885)
- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L29886)
- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L29887)
- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L29888)
- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L29889)
- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L29890)
- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L29891)
- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L29892)
- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L29893)
- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L29894)
- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L29895)
- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L29896)
- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L29897)
- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L29898)
- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L29899)
- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L29900)
- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L29901)
- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L29902)
- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L29903)
- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L29904)
- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L29905)
- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L29906)
- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L29907)
- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L29908)
- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L29909)
- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L29910)
- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L29911)
- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L29912)
- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L29913)
- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L29914)
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L29915) — Инициализировать out и переместить в него BSON. Построитель bab можно использовать повторно: новый массив начинается с индекса «0».
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L29916)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L29917) — Создать построитель массива BSON верхнего уровня.

### Плотные векторные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `view_out`, `view`, `element_count` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `binary_data`, `binary_data_len` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L29833) — Если iter указывает на поддерживаемый тип вектора, преобразовать его в массив BSON и добавить в bson.
- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L29834)
- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L29835)
- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L29836)
- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L29867)
- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L29868)
- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L29869)
- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L29870)
- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L29871)
- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L29872)
- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L30099)
- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L30104)
- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L30110)
- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L30116)
- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L30123)
- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L30131)

### Вложенные документы и массивы

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `child`, `value`, `array` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L29828) — Добавить массив BSON в `bson`.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/document.lm2#L29829)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L29830)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L29831)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L29832) — Завершить добавление массива в `bson`; после вызова `child` считается освобождённым и больше не используется.
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L29837)
- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L29846) — Добавить поле `BSON_TYPE_DOCUMENT` в `bson`.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L29847) — Добавить в `bson` новое поле с именем `key`.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L29848) — Завершить добавление документа в `bson`; после вызова `child` считается освобождённым и больше не используется.

### Скалярные поля

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `value`, `scope`, `iter` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L29838) — Добавить двоичный буфер в документ BSON.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L29839)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L29840) — Добавить поле `BSON_TYPE_BOOL` в `bson`.
- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L29841) — Добавить поле `BSON_TYPE_CODE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L29842) — Добавить поле `BSON_TYPE_CODEWSCOPE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L29843) — Добавить поле `BSON_TYPE_DATE_TIME` в `bson`.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L29844)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L29845) — Добавить поле `BSON_TYPE_DECIMAL128` в `bson`.
- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L29849) — Добавить поле `BSON_TYPE_DOUBLE` в `bson`.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L29850) — Добавить поле `BSON_TYPE_INT32` в `bson`.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L29851) — Добавить поле `BSON_TYPE_INT64` в `bson`.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L29852) — Добавить в `bson` поле, эквивалентное полю, на которое указывает `iter`.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L29853) — Добавить поле `BSON_TYPE_MAXKEY` в `bson`.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L29854) — Добавить поле `BSON_TYPE_MINKEY` в `bson`.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L29855) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` с текущим временем UTC.
- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L29856) — Добавить в `bson` поле со значением `NULL`.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L29857) — Добавить в `bson` поле `BSON_TYPE_OID` из содержимого `oid`.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L29858) — Добавить поле `BSON_TYPE_REGEX` в `bson`; `regex` содержит регулярное выражение, `options` — его параметры.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L29859)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L29860)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L29861) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из `time_t value` — числа секунд от эпохи UNIX в UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L29862) — Добавить поле `BSON_TYPE_TIMESTAMP` в `bson`.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L29863) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из заданной структуры `timeval`.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L29864)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L29865) — Добавить в `bson` поле с ключом `key` и значением `value` в UTF-8.
- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L29866)

### Создание и копирование документа

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter`, `b`, `context` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `first_exclude` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L29927)
- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L29930) — Инициализировать контекст с указанными флагами.
- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L29931) — Скопировать `bson` в новую структуру `bson_t`.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L29932) — Инициализировать dst и скопировать в него содержимое src.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/document.lm2#L29933) — Копирование в `dst` без вызова `bson_init()`.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L29934)
- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L29952) — Инициализировать bson_t.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L29953)
- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L29954) — Инициализировать bson_t по буферу data и его длине length.
- [`document\bson\bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L29981)
- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L29982)
- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L29983)
- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L29984)
- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L29985)
- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L29986)
- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L30023)
- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L30025)
- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L30028)
- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L30029)
- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L30030)
- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L30036) — Выделить новую структуру `bson_t`.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L30037) — Создать `bson_t` из заданных данных; `buf` содержит документ BSON либо равен нулевому указателю для выделения нового буфера.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L30038) — Создать `bson_t`, скопировав данные из `data`, который должен содержать не менее `length` байтов.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L30039)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L30043)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30044) — Скопировать содержимое `src` в `dst`.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L30051)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L30052)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L30053)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30054) — Преобразовать строку из 24 шестнадцатеричных символов в bson_oid_t без проверки входных данных.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L30059)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L30060)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L30061)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L30062)
- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L30070) — Повторно инициализировать bson_t, как последовательность bson_destroy() и bson_init().
- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L30073) — Создать bson_t с буфером не меньше size байтов; size должен быть меньше INT_MAX.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L30094)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L30145)

<a id="purpose-values"></a>
## Значения и преобразования

OID, Decimal128, строки и векторы имеют отдельные представления. Extended JSON переводит BSON в текст с выбранной степенью сохранения информации о типах.

### JSON-представление и чтение документов

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `data`, `len` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `opts`, `error` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29875)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29876)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29877)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29918) — Создать строку с `bson` в формате Canonical Extended JSON по спецификации MongoDB.
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L29919) — Создать строку с `bson` в выбранном формате JSON по спецификации MongoDB Extended JSON.
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29920) — Создать строку с `bson` в формате Legacy JSON библиотеки libbson.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29921) — Создать строку с `bson` в формате Relaxed Extended JSON по спецификации MongoDB.
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L30022)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L30024)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L30026)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L30027)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L30031)
- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L30065)
- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L30066)
- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L30086)

### ObjectId и Decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | ObjectId или Decimal128 и их текстовое представление. ObjectId записывается 24 шестнадцатеричными символами; функции сравнения получают два OID. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L29936)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L29937)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L29938)
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L30041)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30042) — Сравнить oid1 и oid2 по соглашению qsort().
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L30045)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30046) — Проверить равенство `oid1` и `oid2`.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L30047)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30048) — Получить время создания `oid`.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L30049)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30050) — Вычислить хеш DJB по байтам oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L30055)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L30056) — Преобразовать шестнадцатеричный символ 0–9, a–f или A–F в целое число.
- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L30057)

### UTF-8

| Аргументы | Назначение и использование |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 с длиной в байтах либо одна кодовая точка Unicode. allow_null разрешает байт NUL внутри проверяемого диапазона. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L30087)
- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L30088)
- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L30089)
- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L30090)

### Представления, память и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | Значение/представление BSON, ключ поиска либо таблица аллокаторов. Domain/code и format формируют диагностическую ошибку. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L29929) — Получить указатель на bson_context_t, используемый приложением по умолчанию.
- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L29944) — Получить буфер данных `bson` длиной `bson->len` байтов.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L29945)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L29946)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L29947)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L29948)
- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L29949)
- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L29951) — Проверить наличие поля `key` в `bson`.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L29955)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L30035)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L30040) — Найти ближайшую большую степень двойки для `v` за постоянное число операций.
- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/document.lm2#L30072)
- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L30095)
- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L30096)
- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L30102)
- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L30114)
- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L30129)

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

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L29977)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L29978)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L29979)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L29980)
- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L29991)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L29992)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29993) — Получить ключ, как bson_iter_key(), без проверки целостности.
- [`document\bson\bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L29994)
- [`document\bson\bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L29995)
- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L29998)
- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L29999)
- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L30000)
- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L30001)
- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L30002)
- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L30003)
- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L30004)
- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L30005)
- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L30006)
- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L30007)
- [`document\bson\bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L30015)
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30016) — Получить тип, как bson_iter_type(), без проверки целостности.
- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L30021)

### Чтение типизированного значения

| Аргументы | Назначение и использование |
| --- | --- |
| `iter`, `writer`, `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Места для прочитанного значения и его длины. Диапазоны массива, документа, binary и scope ссылаются на данные BSON; их время жизни связано с документом. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | Представление вектора, Decimal128, время или части специального значения; iter_a/iter_b задают два binary-значения для проверки равенства. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L29957)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L29958)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L29959)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L29960)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L29961)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L29962)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L29963)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L29964)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29965) — Получить логическое значение, как bson_iter_bool(), без проверки целостности.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L29966)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29967) — Получить код, как bson_iter_code(), без проверки целостности.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L29968)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L29969)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L29970)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L29971)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29972) — Получить decimal128, как bson_iter_decimal128(), без проверки целостности.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L29973)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L29974)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29975) — Получить double, как bson_iter_double(), без проверки целостности.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L29976)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L29987)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29988) — Получить int32, как bson_iter_int32(), без проверки целостности.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L29989)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29990) — Получить int64, как bson_iter_int64(), без проверки целостности.
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L29996)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29997) — Получить OID, как bson_iter_oid(), без проверки целостности.
- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L30008)
- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L30009)
- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L30010)
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30011) — Получить время, как bson_iter_time_t(), без проверки целостности.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L30012)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L30013)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30014) — Получить время, как bson_iter_timeval(), без проверки целостности.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L30017)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30018) — Получить длину строки, на которую указывает iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30019) — Получить строку UTF-8, как bson_iter_utf8(), без проверки целостности.
- [`document\bson\bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L30020)
- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L30098)
- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L30103)
- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L30109)
- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L30115)
- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L30122)
- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L30130)
- [`document\bson\bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L30141)
- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L30142)
- [`document\bson\bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L30143)
- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L30144)
- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L30146)

<a id="purpose-validation"></a>
## Проверка и сравнение

Проверка BSON выявляет нарушения формата и может вернуть позицию ошибки. Сравнение документов и подсчёт ключей выполняют отдельные задачи и не заменяют валидацию.

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | Флаги проверки BSON и место ошибки/байтового смещения. Other задаёт второй документ для сравнения, тройка required_* — минимальную проверяемую версию. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L29925)
- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L29926) — Сравнить `bson` и `other` по правилам `qsort()`.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L29935) — Подсчитать элементы в `bson`.
- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L29941) — Проверить равенство `bson` и `other`.
- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L30091) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L30092) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L30093) — Проверить документ BSON, обходя поля и проверяя их содержимое.

<a id="purpose-io"></a>
## Чтение и запись

Reader последовательно читает документы BSON из источника. Векторные представления отдельно читают и записывают элементы упакованных массивов; их доступный диапазон задаётся самим представлением.

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |
| `reader`, `reached_eof` | Reader хранит позицию чтения последовательности BSON; reached_eof получает признак достижения конца источника. |

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L30058)
- [`document\bson\bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L30063)
- [`document\bson\bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L30064)
- [`document\bson\bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L30067)
- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L30101)
- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L30106)
- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L30107)
- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L30113)
- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L30119)
- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L30120)
- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L30127)
- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L30136)
- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L30138)

<a id="purpose-resources"></a>
## Память и контексты

Создание, копирование и уничтожение определяют владение документом и его памятью. Представление над внешним буфером сохраняет зависимость от этого буфера; выделенные строки и документы освобождаются своими функциями.

### Документы и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `context`, `ctx` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L29923)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L29924)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L29928) — Освободить `bson_context_t`, созданный через `bson_context_new()`.
- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L29939) — Освободить ресурсы `bson`.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L29940) — Удалить `bson`, как `bson_destroy()`; если `steal` ненулевой, вернуть буфер и передать владение им вызывающему коду.
- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L30068)
- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L30069)
- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L30071)
- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L30075)

### Представления векторных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_1` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L30097)
- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L30100)
- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L30105)
- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L30108)
- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L30111)
- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L30112)
- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L30117)
- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L30118)
- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L30121)
- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L30124)
- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L30125)
- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L30126)
- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L30128)
- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L30132)
- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L30133)
- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L30134)
- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L30135)
- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L30137)
- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L30139)

### Память и строки

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Выравнивание/число/размер элементов для памяти, формат и значения для строки либо основание разбора числа. Endptr указывает на первый непрочитанный символ. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L29826)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L29827)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L29873)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L29874)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L29922)
- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L29942) — Сбросить bson_error_t в состояние без ошибки.
- [`document\bson\bson_free`](../../docs/core_catalog/bindings/document.lm2#L29943)
- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L29950)
- [`document\bson\bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L29956)
- [`document\bson\bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L30032)
- [`document\bson\bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L30033)
- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L30034)
- [`document\bson\bson_snprintf`](../../docs/core_catalog/bindings/document.lm2#L30074)
- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L30076)
- [`document\bson\bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L30077)
- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/bindings/document.lm2#L30078)
- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L30079)
- [`document\bson\bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L30080)
- [`document\bson\bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L30081)
- [`document\bson\bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L30082)
- [`document\bson\bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L30083)
- [`document\bson\bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L30084)
- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L30085)
- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L30140)
- [`document\bson\bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L30147)

[Все группы операторов](../operators.ru.md)
