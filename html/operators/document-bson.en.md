# BSON documents

BSON documents — the libbson library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\bson`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L21289) | Building, traversing and validating BSON, including Decimal128, OID and vector values. |

## Contents

- [Document construction](#purpose-building)
- [Values and conversions](#purpose-values)
- [Field iteration and lookup](#purpose-iteration)
- [Validation and comparison](#purpose-validation)
- [Reading and writing](#purpose-io)
- [Memory and contexts](#purpose-resources)

<a id="purpose-building"></a>
## Document construction

A BSON document contains named, typed fields. Append a complete nested array or document, or build it between matching begin/end calls; an array builder supplies sequential array keys.

### Sequential array building

An array builder appends elements in call order and supplies the numeric keys of a BSON array.

| Arguments | Meaning and use |
| --- | --- |
| `bab`, `builder`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `value`, `child`, `iter`, `array`, `scope` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | The chosen BSON type’s contents: binary data with subtype/length, ObjectId, regex/options or a timestamp with seconds and increment. |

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
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L23086) — bson_array_builder_build initializes and moves BSON data to `out`. `bab` may be reused and will start appending a new array at index "0".
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L22976)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L22702) — bson_array_builder_new may be used to build a top-level BSON array.

### Dense vector values

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `view_out`, `view`, `element_count` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `binary_data`, `binary_data_len` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L22294) — If @iter points to a supported vector type, converts the vector to a BSON array appended to @bson.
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

### Nested documents and arrays

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `child`, `value`, `array` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L22253) — Appends a BSON array to @bson.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/document.lm2#L22266)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L22271)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L23160)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L23165) — Finishes the appending of a array to a @bson. @child is considered disposed after this call and should not be used any further.
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L22276)
- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L22343) — Appends a new field to @bson of the type BSON_TYPE_DOCUMENT.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L22281) — Appends a new field named @key to @bson.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L23170) — Finishes the appending of a document to a @bson. @child is considered disposed after this call and should not be used any further.

### Scalar fields

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `value`, `scope`, `iter` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | The chosen BSON type’s contents: binary data with subtype/length, ObjectId, regex/options or a timestamp with seconds and increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L22197) — Appends a binary buffer to the BSON document.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L22202)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L22026) — Appends a new field to @bson of type BSON_TYPE_BOOL.
- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L22312) — Appends a field of type BSON_TYPE_CODE to the BSON document. @javascript should contain a script in javascript to be executed.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L22126) — Appends a field of type BSON_TYPE_CODEWSCOPE to the BSON document. @javascript should contain a script in javascript to be executed.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L22068) — Appends a new field to @bson of type BSON_TYPE_DATE_TIME.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L22088)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L22338) — Appends a new field of type BSON_TYPE_DECIMAL128 to @bson.
- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L22040) — Appends a new field to @bson of the type BSON_TYPE_DOUBLE.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L22054) — Appends a new field of type BSON_TYPE_INT32 to @bson.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L22073) — Appends a new field of type BSON_TYPE_INT64 to @bson.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L22299) — Appends a new field to @bson that is equivalent to the field currently pointed to by @iter.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21968) — Appends a new field of type BSON_TYPE_MAXKEY to @bson.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21973) — Appends a new field of type BSON_TYPE_MINKEY to @bson.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21978) — Appends a BSON_TYPE_DATE_TIME field to @bson using the current time in UTC as the field value.
- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L21983) — Appends a new field to @bson with NULL for the value.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L22325) — Appends a new field to the @bson of type BSON_TYPE_OID using the contents of @oid.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L22140) — Appends a new field to @bson of type BSON_TYPE_REGEX. @regex should be the regex string. @options should contain the options for the regex.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L22156)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L22368)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L22387) — Appends a BSON_TYPE_DATE_TIME field to @bson using the time_t @value for the number of seconds since UNIX epoch in UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L22402) — Appends a field of type BSON_TYPE_TIMESTAMP to @bson.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L22348) — Appends a BSON_TYPE_DATE_TIME field to @bson using the struct timeval provided.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21988)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L22373) — Appends a new field to @bson using @key as the key and @value as the UTF-8 encoded value.
- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L22353)

### Creating and copying documents

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter`, `b`, `context` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `first_exclude` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L23288)
- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L22799) — Initialize a new context with the given flags
- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L23134) — Copies @bson into a newly allocated bson_t.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L23899) — Initializes @dst and copies the content from @src into @dst.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/document.lm2#L22551) — Does not call bson_init() on the dst.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L22479)
- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L22936) — Initializes a bson_t for use.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L22537)
- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L22415) — Initializes a bson_t using @data and @length.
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
- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L22752) — Allocates a new bson_t structure.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L22508) — Creates a new bson_t structure using the data provided. @buf should contain a bson document, or null pointer should be passed for new allocations.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L21731) — Creates a new bson_t structure using the data provided. @data should contain at least @length bytes that can be copied into the new bson_t structure.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L21907)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L23904)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23909) — Copies the contents of @src into @dst.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L23781)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L23792)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L23803)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23808) — Convert a string of 24 hexadecimal characters to a bson_oid_t without validating the input.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L21736)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L21347)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L23829)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L21686)
- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L22941) — This is equivalent to calling bson_destroy() and bson_init() on a #bson_t.
- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L22840) — This will allocate a new bson_t with enough bytes to hold a buffer sized @size. @size must be smaller than INT_MAX bytes.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L23914)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L22523)

<a id="purpose-values"></a>
## Values and conversions

OID, Decimal128, strings and vectors have distinct representations. Extended JSON converts BSON to text with a selected level of type preservation.

### JSON representation and document reading

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `data`, `len` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `opts`, `error` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23192)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23197)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23202)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23207) — Creates a new string containing @bson in canonical extended JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L23229) — Creates a new string containing @bson in the selected JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23212) — Creates a new string containing @bson in libbson's legacy JSON format.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L23217) — Creates a new string containing @bson in relaxed extended JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L22451)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L23818)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L21524)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L23839)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L23866)
- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L21653)
- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L21658)
- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L21802)

### ObjectId and Decimal128

| Arguments | Meaning and use |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | An ObjectId/Decimal128 and its text representation. ObjectId uses 24 hexadecimal characters; comparison functions take two OIDs. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L23935)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L21641)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L23277)
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L23755)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23760) — Performs a qsort() style comparison between @oid1 and @oid2.
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L23765)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23770) — Checks the equality of @oid1 and @oid2.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L23729)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23734) — Fetches the time @oid was generated.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L23739)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23744) — This function performs a DJB style hash upon the bytes contained in @oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L21780)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L21295) — This function contains a jump table to return the integer value for a character containing a hexadecimal value (0-9, a-f, A-F).
- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L21698)

### UTF-8

| Arguments | Meaning and use |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 with its byte length, or one Unicode code point. allow_null permits a NUL byte inside the validated range. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L22678)
- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L23965)
- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L23970)
- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L21815)

### Views, memory and version information

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | A BSON value/view, lookup key or allocator table. Domain/code and format build a diagnostic error. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L22717) — Obtain a pointer to the application-default bson_context_t
- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L23149) — Fetched the data buffer for @bson of @bson->len bytes in length.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L22722)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L22727)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L22732)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L22737)
- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L22742)
- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L23181) — Checks to see if @bson contains a field named @key.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L24073)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L24026)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L26345) — Determines the next larger power of two for the value of @v in a constant number of operations.
- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/document.lm2#L22665)
- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L23980)
- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L22850)
- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L22860)
- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L22880)
- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L22910)

<a id="example-capi_198a741c0cd2d423"></a>
#### Example: `document\bson\bson_get_major_version`

Read the major version of the pinned BSON library.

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

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L59)

<a id="purpose-iteration"></a>
## Field iteration and lookup

An iterator points to one document field. Initialize it and move to a field before checking its type and reading its value; recursive traversal enters a nested document or array.

### Advancing, finding and visiting fields

| Arguments | Meaning and use |
| --- | --- |
| `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `dotkey` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `descendant`, `child`, `visitor`, `data` | Descendant/child receives an iterator for a found/nested field. Visitor supplies type-specific callbacks, with data passed as user context. |

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L23575)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L23580)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L23564)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L22000)
- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L23389)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L23394)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23399) — Similar to bson_iter_key() but performs no integrity checking.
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
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23439) — Similar to bson_iter_type() but performs no integrity checking.
- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L23709)

### Reading a typed value

| Arguments | Meaning and use |
| --- | --- |
| `iter`, `writer`, `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Locations for the read value and its length. Array, document, binary and scope ranges refer to BSON data and share the document’s lifetime. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | A vector view, Decimal128, time or components of a special value; iter_a/iter_b selects two binary values for equality testing. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L23472)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L23324)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L23329)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L23334)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L23653)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L23460)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L23339)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L23344)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23349) — Similar to bson_iter_bool() but performs no integrity checking.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L23591)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23596) — Like bson_iter_code() but performs no integrity checks.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L23629)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L23354)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L23524)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L23535)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23540) — Similar to bson_iter_decimal128() but performs no integrity checks.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L23552)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L23359)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23364) — Similar to bson_iter_double() but does not perform an integrity checking.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L23601)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L23369)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23374) — Similar to bson_iter_int32() but with no integrity checking.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L23379)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23384) — Similar to bson_iter_int64() but without integrity checking.
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L23414)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23419) — Similar to bson_iter_oid() but performs no integrity checks.
- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L23640)
- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L23606)
- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L23424)
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23429) — Similar to bson_iter_time_t() but performs no integrity checking.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L23665)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L23676)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23681) — Similar to bson_iter_timeval() but performs no integrity checking.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L23611)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23444) — Returns the length of a string currently pointed to by @iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L23616) — Similar to bson_iter_utf8() but performs no integrity checking.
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
## Validation and comparison

BSON validation detects format violations and can report an error position. Document comparison and key counting are separate operations, not substitutes for validation.

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | BSON-validation flags and error/byte-offset storage. Other is the second document for comparison; required_* supplies the version triple to check. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L21318)
- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L23240) — Compares @bson to @other in a qsort() style comparison.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L23139) — Counts the number of elements found in @bson.
- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L23245) — Checks to see if @bson and @other are equal.
- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L21895) — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L21883) — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L21829) — Validates a BSON document by walking through the document and inspecting the fields for valid content.

<a id="purpose-io"></a>
## Reading and writing

A reader consumes BSON documents sequentially from its source. Vector views separately read and write packed-array elements within the range represented by the view.

| Arguments | Meaning and use |
| --- | --- |
| `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |
| `reader`, `reached_eof` | Reader retains the position in a BSON sequence; reached_eof receives the end-of-input flag. |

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
## Memory and contexts

Creation, copying and destruction determine ownership of a document and its memory. A view over external bytes depends on that buffer; allocated strings and documents have their own release functions.

### Documents and contexts

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `context`, `ctx` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L22707)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L22712)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L23266) — Destroy and free a bson_context_t created by bson_context_new()
- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L23144) — Frees the resources associated with @bson.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L21537) — Destroys @bson similar to calling bson_destroy() except that the underlying buffer will be returned and ownership transferred to the caller if @steal is non-zero.
- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L21747)
- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L21919)
- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L22625)
- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L23293)

### Vector-data views

| Arguments | Meaning and use |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_1` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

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

### Memory and strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Allocation alignment/element count/element size, a string format and values, or a numeric parsing base. Endptr points to the first unconsumed character. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L22764)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22769)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L22825)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22830)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L22012)
- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L23303) — Reset the content of a bson_error_t to indicate no error.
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

[All operator groups](../operators.en.md)
