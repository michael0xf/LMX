# Документы BSON

Документы BSON — библиотека libbson.

[Все группы операторов](../operators.ru.md)

Группа: `document\bson`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libbson | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | [Каталог](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx) |

## Содержание

- [Построение документов](#purpose-building)
- [Значения и преобразования](#purpose-values)
- [Обход и поиск полей](#purpose-iteration)
- [Проверка и сравнение](#purpose-validation)
- [Чтение и запись](#purpose-io)
- [Память и контексты](#purpose-resources)

<a id="purpose-building"></a>
## Построение документов

- [`document\bson\bson_append_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1054) — Добавить массив BSON в `bson`.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1055)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1056)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1057)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1058) — Завершить добавление массива в `bson`; после вызова `child` считается освобождённым и больше не используется.
- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1059) — Если iter указывает на поддерживаемый тип вектора, преобразовать его в массив BSON и добавить в bson.
- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1060)
- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1061)
- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1062)
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1063)
- [`document\bson\bson_append_binary`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1064) — Добавить двоичный буфер в документ BSON.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1065)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1066) — Добавить поле `BSON_TYPE_BOOL` в `bson`.
- [`document\bson\bson_append_code`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1067) — Добавить поле `BSON_TYPE_CODE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1068) — Добавить поле `BSON_TYPE_CODEWSCOPE` в документ BSON; `javascript` содержит выполняемый скрипт JavaScript.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1069) — Добавить поле `BSON_TYPE_DATE_TIME` в `bson`.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1070)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1071) — Добавить поле `BSON_TYPE_DECIMAL128` в `bson`.
- [`document\bson\bson_append_document`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1072) — Добавить поле `BSON_TYPE_DOCUMENT` в `bson`.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1073) — Добавить в `bson` новое поле с именем `key`.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1074) — Завершить добавление документа в `bson`; после вызова `child` считается освобождённым и больше не используется.
- [`document\bson\bson_append_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1075) — Добавить поле `BSON_TYPE_DOUBLE` в `bson`.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1076) — Добавить поле `BSON_TYPE_INT32` в `bson`.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1077) — Добавить поле `BSON_TYPE_INT64` в `bson`.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1078) — Добавить в `bson` поле, эквивалентное полю, на которое указывает `iter`.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1079) — Добавить поле `BSON_TYPE_MAXKEY` в `bson`.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1080) — Добавить поле `BSON_TYPE_MINKEY` в `bson`.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1081) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` с текущим временем UTC.
- [`document\bson\bson_append_null`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1082) — Добавить в `bson` поле со значением `NULL`.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1083) — Добавить в `bson` поле `BSON_TYPE_OID` из содержимого `oid`.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1084) — Добавить поле `BSON_TYPE_REGEX` в `bson`; `regex` содержит регулярное выражение, `options` — его параметры.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1085)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1086)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1087) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из `time_t value` — числа секунд от эпохи UNIX в UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1088) — Добавить поле `BSON_TYPE_TIMESTAMP` в `bson`.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1089) — Добавить в `bson` поле `BSON_TYPE_DATE_TIME` из заданной структуры `timeval`.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1090)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1091) — Добавить в `bson` поле с ключом `key` и значением `value` в UTF-8.
- [`document\bson\bson_append_value`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1092)
- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1093)
- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1094)
- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1095)
- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1096)
- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1097)
- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1098)
- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1104)
- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1105)
- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1106)
- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1107)
- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1108)
- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1109)
- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1110)
- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1111)
- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1112)
- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1113)
- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1114)
- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1115)
- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1116)
- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1117)
- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1118)
- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1119)
- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1120)
- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1121)
- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1122)
- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1123)
- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1124)
- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1125)
- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1126)
- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1127)
- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1128)
- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1129)
- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1130)
- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1131)
- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1132)
- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1133)
- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1134)
- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1135)
- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1136)
- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1137)
- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1138)
- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1139)
- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1140)
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1141) — Инициализировать out и переместить в него BSON. Построитель bab можно использовать повторно: новый массив начинается с индекса «0».
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1142)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1143) — Создать построитель массива BSON верхнего уровня.
- [`document\bson\bson_concat`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1154)
- [`document\bson\bson_context_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1157) — Инициализировать контекст с указанными флагами.
- [`document\bson\bson_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1158) — Скопировать `bson` в новую структуру `bson_t`.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1159) — Инициализировать dst и скопировать в него содержимое src.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1160) — Копирование в `dst` без вызова `bson_init()`.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1161)
- [`document\bson\bson_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1184) — Инициализировать bson_t.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1185)
- [`document\bson\bson_init_static`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1186) — Инициализировать bson_t по буферу data и его длине length.
- [`document\bson\bson_iter_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1213)
- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1214)
- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1215)
- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1216)
- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1217)
- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1218)
- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1255)
- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1258)
- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1262)
- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1263)
- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1264)
- [`document\bson\bson_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1270) — Выделить новую структуру `bson_t`.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1271) — Создать `bson_t` из заданных данных; `buf` содержит документ BSON либо равен нулевому указателю для выделения нового буфера.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1272) — Создать `bson_t`, скопировав данные из `data`, который должен содержать не менее `length` байтов.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1273)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1277)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1278) — Скопировать содержимое `src` в `dst`.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1285)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1286)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1287)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1288) — Преобразовать строку из 24 шестнадцатеричных символов в bson_oid_t без проверки входных данных.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1294)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1295)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1296)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1297)
- [`document\bson\bson_reinit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1307) — Повторно инициализировать bson_t, как последовательность bson_destroy() и bson_init().
- [`document\bson\bson_sized_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1311) — Создать bson_t с буфером не меньше size байтов; size должен быть меньше INT_MAX.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1334)
- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1339)
- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1344)
- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1352)
- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1358)
- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1365)
- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1373)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1387)

<a id="purpose-values"></a>
## Значения и преобразования

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1101)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1102)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1103)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1144) — Создать строку с `bson` в формате Canonical Extended JSON по спецификации MongoDB.
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1145) — Создать строку с `bson` в выбранном формате JSON по спецификации MongoDB Extended JSON.
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1146) — Создать строку с `bson` в формате Legacy JSON библиотеки libbson.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1147) — Создать строку с `bson` в формате Relaxed Extended JSON по спецификации MongoDB.
- [`document\bson\bson_context_get_default`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1156) — Получить указатель на bson_context_t, используемый приложением по умолчанию.
- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1165)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1166)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1167)
- [`document\bson\bson_get_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1176) — Получить буфер данных `bson` длиной `bson->len` байтов.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1177)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1178)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1179)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1180)
- [`document\bson\bson_get_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1181)
- [`document\bson\bson_has_field`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1183) — Проверить наличие поля `key` в `bson`.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1187)
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1254)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1257)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1259)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1261)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1265)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1269)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1274) — Найти ближайшую большую степень двойки для `v` за постоянное число операций.
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1275)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1276) — Сравнить oid1 и oid2 по соглашению qsort().
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1279)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1280) — Проверить равенство `oid1` и `oid2`.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1281)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1282) — Получить время создания `oid`.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1283)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1284) — Вычислить хеш DJB по байтам oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1289)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1290) — Преобразовать шестнадцатеричный символ 0–9, a–f или A–F в целое число.
- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1291)
- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1301)
- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1302)
- [`document\bson\bson_set_error`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1309)
- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1326)
- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1327)
- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1328)
- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1329)
- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1330)
- [`document\bson\bson_value_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1335)
- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1336)
- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1342)
- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1356)
- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1371)

<a id="example-capi_198a741c0cd2d423"></a>
### Пример: `document\bson\bson_get_major_version`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx)

<a id="purpose-iteration"></a>
## Обход и поиск полей

- [`document\bson\bson_iter_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1189)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1190)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1191)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1192)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1193)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1194)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1195)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1196)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1197) — Получить логическое значение, как bson_iter_bool(), без проверки целостности.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1198)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1199) — Получить код, как bson_iter_code(), без проверки целостности.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1200)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1201)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1202)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1203)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1204) — Получить decimal128, как bson_iter_decimal128(), без проверки целостности.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1205)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1206)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1207) — Получить double, как bson_iter_double(), без проверки целостности.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1208)
- [`document\bson\bson_iter_find`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1209)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1210)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1211)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1212)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1219)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1220) — Получить int32, как bson_iter_int32(), без проверки целостности.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1221)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1222) — Получить int64, как bson_iter_int64(), без проверки целостности.
- [`document\bson\bson_iter_key`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1223)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1224)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1225) — Получить ключ, как bson_iter_key(), без проверки целостности.
- [`document\bson\bson_iter_next`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1226)
- [`document\bson\bson_iter_offset`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1227)
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1228)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1229) — Получить OID, как bson_iter_oid(), без проверки целостности.
- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1230)
- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1231)
- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1232)
- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1233)
- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1234)
- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1235)
- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1236)
- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1237)
- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1238)
- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1239)
- [`document\bson\bson_iter_regex`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1240)
- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1241)
- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1242)
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1243) — Получить время, как bson_iter_time_t(), без проверки целостности.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1244)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1245)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1246) — Получить время, как bson_iter_timeval(), без проверки целостности.
- [`document\bson\bson_iter_type`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1247)
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1248) — Получить тип, как bson_iter_type(), без проверки целостности.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1249)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1250) — Получить длину строки, на которую указывает iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1251) — Получить строку UTF-8, как bson_iter_utf8(), без проверки целостности.
- [`document\bson\bson_iter_value`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1252)
- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1253)
- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1338)
- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1343)
- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1351)
- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1357)
- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1364)
- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1372)
- [`document\bson\bson_writer_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1383)
- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1384)
- [`document\bson\bson_writer_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1385)
- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1386)
- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1388)

<a id="purpose-validation"></a>
## Проверка и сравнение

- [`document\bson\bson_check_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1151)
- [`document\bson\bson_compare`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1153) — Сравнить `bson` и `other` по правилам `qsort()`.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1164) — Подсчитать элементы в `bson`.
- [`document\bson\bson_equal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1172) — Проверить равенство `bson` и `other`.
- [`document\bson\bson_validate`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1331) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1332) — Проверить документ BSON, обходя поля и проверяя их содержимое.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1333) — Проверить документ BSON, обходя поля и проверяя их содержимое.

<a id="purpose-io"></a>
## Чтение и запись

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1292)
- [`document\bson\bson_reader_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1298)
- [`document\bson\bson_reader_reset`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1300)
- [`document\bson\bson_reader_tell`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1303)
- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1341)
- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1346)
- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1347)
- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1355)
- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1361)
- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1362)
- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1369)
- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1378)
- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1380)

<a id="purpose-resources"></a>
## Память и контексты

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1052)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1053)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1099)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1100)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1148)
- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1149)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1150)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1155) — Освободить `bson_context_t`, созданный через `bson_context_new()`.
- [`document\bson\bson_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1168) — Освободить ресурсы `bson`.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1169) — Удалить `bson`, как `bson_destroy()`; если `steal` ненулевой, вернуть буфер и передать владение им вызывающему коду.
- [`document\bson\bson_error_clear`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1173) — Сбросить bson_error_t в состояние без ошибки.
- [`document\bson\bson_free`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1175)
- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1182)
- [`document\bson\bson_isspace`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1188)
- [`document\bson\bson_malloc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1266)
- [`document\bson\bson_malloc0`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1267)
- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1268)
- [`document\bson\bson_realloc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1304)
- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1305)
- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1308)
- [`document\bson\bson_snprintf`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1312)
- [`document\bson\bson_steal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1313)
- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1316)
- [`document\bson\bson_strdup`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1317)
- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1318)
- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1319)
- [`document\bson\bson_strerror_r`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1320)
- [`document\bson\bson_strfreev`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1321)
- [`document\bson\bson_strncpy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1322)
- [`document\bson\bson_strndup`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1323)
- [`document\bson\bson_strnlen`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1324)
- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1325)
- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1337)
- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1340)
- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1345)
- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1350)
- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1353)
- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1354)
- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1359)
- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1360)
- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1363)
- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1366)
- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1367)
- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1368)
- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1370)
- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1374)
- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1375)
- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1376)
- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1377)
- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1379)
- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1381)
- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1382)
- [`document\bson\bson_zero_free`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1389)

[Все группы операторов](../operators.ru.md)
