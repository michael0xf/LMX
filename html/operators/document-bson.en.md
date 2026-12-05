# BSON documents

BSON documents — the libbson library.

[All operator groups](../operators.en.md)

Group: `document\bson`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libbson | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | [Catalog](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx) |

## Contents

- [Document construction](#purpose-building)
- [Values and conversions](#purpose-values)
- [Field iteration and lookup](#purpose-iteration)
- [Validation and comparison](#purpose-validation)
- [Reading and writing](#purpose-io)
- [Memory and contexts](#purpose-resources)

<a id="purpose-building"></a>
## Document construction

- [`document\bson\bson_append_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1054) — Appends a BSON array to @bson.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1055)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1056)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1057)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1058) — Finishes the appending of a array to a @bson. @child is considered disposed after this call and should not be used any further.
- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1059) — If @iter points to a supported vector type, converts the vector to a BSON array appended to @bson.
- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1060)
- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1061)
- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1062)
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1063)
- [`document\bson\bson_append_binary`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1064) — Appends a binary buffer to the BSON document.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1065)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1066) — Appends a new field to @bson of type BSON_TYPE_BOOL.
- [`document\bson\bson_append_code`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1067) — Appends a field of type BSON_TYPE_CODE to the BSON document. @javascript should contain a script in javascript to be executed.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1068) — Appends a field of type BSON_TYPE_CODEWSCOPE to the BSON document. @javascript should contain a script in javascript to be executed.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1069) — Appends a new field to @bson of type BSON_TYPE_DATE_TIME.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1070)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1071) — Appends a new field of type BSON_TYPE_DECIMAL128 to @bson.
- [`document\bson\bson_append_document`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1072) — Appends a new field to @bson of the type BSON_TYPE_DOCUMENT.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1073) — Appends a new field named @key to @bson.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1074) — Finishes the appending of a document to a @bson. @child is considered disposed after this call and should not be used any further.
- [`document\bson\bson_append_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1075) — Appends a new field to @bson of the type BSON_TYPE_DOUBLE.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1076) — Appends a new field of type BSON_TYPE_INT32 to @bson.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1077) — Appends a new field of type BSON_TYPE_INT64 to @bson.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1078) — Appends a new field to @bson that is equivalent to the field currently pointed to by @iter.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1079) — Appends a new field of type BSON_TYPE_MAXKEY to @bson.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1080) — Appends a new field of type BSON_TYPE_MINKEY to @bson.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1081) — Appends a BSON_TYPE_DATE_TIME field to @bson using the current time in UTC as the field value.
- [`document\bson\bson_append_null`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1082) — Appends a new field to @bson with NULL for the value.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1083) — Appends a new field to the @bson of type BSON_TYPE_OID using the contents of @oid.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1084) — Appends a new field to @bson of type BSON_TYPE_REGEX. @regex should be the regex string. @options should contain the options for the regex.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1085)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1086)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1087) — Appends a BSON_TYPE_DATE_TIME field to @bson using the time_t @value for the number of seconds since UNIX epoch in UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1088) — Appends a field of type BSON_TYPE_TIMESTAMP to @bson.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1089) — Appends a BSON_TYPE_DATE_TIME field to @bson using the struct timeval provided.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1090)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1091) — Appends a new field to @bson using @key as the key and @value as the UTF-8 encoded value.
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
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1141) — bson_array_builder_build initializes and moves BSON data to `out`. `bab` may be reused and will start appending a new array at index "0".
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1142)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1143) — bson_array_builder_new may be used to build a top-level BSON array.
- [`document\bson\bson_concat`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1154)
- [`document\bson\bson_context_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1157) — Initialize a new context with the given flags
- [`document\bson\bson_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1158) — Copies @bson into a newly allocated bson_t.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1159) — Initializes @dst and copies the content from @src into @dst.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1160) — Does not call bson_init() on the dst.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1161)
- [`document\bson\bson_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1184) — Initializes a bson_t for use.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1185)
- [`document\bson\bson_init_static`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1186) — Initializes a bson_t using @data and @length.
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
- [`document\bson\bson_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1270) — Allocates a new bson_t structure.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1271) — Creates a new bson_t structure using the data provided. @buf should contain a bson document, or null pointer should be passed for new allocations.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1272) — Creates a new bson_t structure using the data provided. @data should contain at least @length bytes that can be copied into the new bson_t structure.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1273)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1277)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1278) — Copies the contents of @src into @dst.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1285)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1286)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1287)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1288) — Convert a string of 24 hexadecimal characters to a bson_oid_t without validating the input.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1294)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1295)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1296)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1297)
- [`document\bson\bson_reinit`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1307) — This is equivalent to calling bson_destroy() and bson_init() on a #bson_t.
- [`document\bson\bson_sized_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1311) — This will allocate a new bson_t with enough bytes to hold a buffer sized @size. @size must be smaller than INT_MAX bytes.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1334)
- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1339)
- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1344)
- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1352)
- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1358)
- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1365)
- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1373)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1387)

<a id="purpose-values"></a>
## Values and conversions

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1101)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1102)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1103)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1144) — Creates a new string containing @bson in canonical extended JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1145) — Creates a new string containing @bson in the selected JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1146) — Creates a new string containing @bson in libbson's legacy JSON format.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1147) — Creates a new string containing @bson in relaxed extended JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_context_get_default`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1156) — Obtain a pointer to the application-default bson_context_t
- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1165)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1166)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1167)
- [`document\bson\bson_get_data`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1176) — Fetched the data buffer for @bson of @bson->len bytes in length.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1177)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1178)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1179)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1180)
- [`document\bson\bson_get_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1181)
- [`document\bson\bson_has_field`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1183) — Checks to see if @bson contains a field named @key.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1187)
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1254)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1257)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1259)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1261)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1265)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1269)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1274) — Determines the next larger power of two for the value of @v in a constant number of operations.
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1275)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1276) — Performs a qsort() style comparison between @oid1 and @oid2.
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1279)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1280) — Checks the equality of @oid1 and @oid2.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1281)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1282) — Fetches the time @oid was generated.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1283)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1284) — This function performs a DJB style hash upon the bytes contained in @oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1289)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1290) — This function contains a jump table to return the integer value for a character containing a hexadecimal value (0-9, a-f, A-F).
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
### Example: `document\bson\bson_get_major_version`

Read the major version of the pinned BSON library.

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

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx)

<a id="purpose-iteration"></a>
## Field iteration and lookup

- [`document\bson\bson_iter_array`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1189)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1190)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1191)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1192)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1193)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1194)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1195)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1196)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1197) — Similar to bson_iter_bool() but performs no integrity checking.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1198)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1199) — Like bson_iter_code() but performs no integrity checks.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1200)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1201)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1202)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1203)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1204) — Similar to bson_iter_decimal128() but performs no integrity checks.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1205)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1206)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1207) — Similar to bson_iter_double() but does not perform an integrity checking.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1208)
- [`document\bson\bson_iter_find`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1209)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1210)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1211)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1212)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1219)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1220) — Similar to bson_iter_int32() but with no integrity checking.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1221)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1222) — Similar to bson_iter_int64() but without integrity checking.
- [`document\bson\bson_iter_key`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1223)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1224)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1225) — Similar to bson_iter_key() but performs no integrity checking.
- [`document\bson\bson_iter_next`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1226)
- [`document\bson\bson_iter_offset`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1227)
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1228)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1229) — Similar to bson_iter_oid() but performs no integrity checks.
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
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1243) — Similar to bson_iter_time_t() but performs no integrity checking.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1244)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1245)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1246) — Similar to bson_iter_timeval() but performs no integrity checking.
- [`document\bson\bson_iter_type`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1247)
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1248) — Similar to bson_iter_type() but performs no integrity checking.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1249)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1250) — Returns the length of a string currently pointed to by @iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1251) — Similar to bson_iter_utf8() but performs no integrity checking.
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
## Validation and comparison

- [`document\bson\bson_check_version`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1151)
- [`document\bson\bson_compare`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1153) — Compares @bson to @other in a qsort() style comparison.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1164) — Counts the number of elements found in @bson.
- [`document\bson\bson_equal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1172) — Checks to see if @bson and @other are equal.
- [`document\bson\bson_validate`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1331) — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1332) — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1333) — Validates a BSON document by walking through the document and inspecting the fields for valid content.

<a id="purpose-io"></a>
## Reading and writing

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
## Memory and contexts

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1052)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1053)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1099)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1100)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1148)
- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1149)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1150)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1155) — Destroy and free a bson_context_t created by bson_context_new()
- [`document\bson\bson_destroy`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1168) — Frees the resources associated with @bson.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1169) — Destroys @bson similar to calling bson_destroy() except that the underlying buffer will be returned and ownership transferred to the caller if @steal is non-zero.
- [`document\bson\bson_error_clear`](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx#L1173) — Reset the content of a bson_error_t to indicate no error.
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

[All operator groups](../operators.en.md)
