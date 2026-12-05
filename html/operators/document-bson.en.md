# BSON documents

BSON documents — the libbson library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\bson`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23631) | Building, traversing and validating BSON, including Decimal128, OID and vector values. |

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
- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L29915) — bson_array_builder_build initializes and moves BSON data to `out`. `bab` may be reused and will start appending a new array at index "0".
- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L29916)
- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L29917) — bson_array_builder_new may be used to build a top-level BSON array.

### Dense vector values

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `view_out`, `view`, `element_count` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `binary_data`, `binary_data_len` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L29833) — If @iter points to a supported vector type, converts the vector to a BSON array appended to @bson.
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

### Nested documents and arrays

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `child`, `value`, `array` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L29828) — Appends a BSON array to @bson.
- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/document.lm2#L29829)
- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L29830)
- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L29831)
- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L29832) — Finishes the appending of a array to a @bson. @child is considered disposed after this call and should not be used any further.
- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L29837)
- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L29846) — Appends a new field to @bson of the type BSON_TYPE_DOCUMENT.
- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L29847) — Appends a new field named @key to @bson.
- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L29848) — Finishes the appending of a document to a @bson. @child is considered disposed after this call and should not be used any further.

### Scalar fields

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `value`, `scope`, `iter` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | The chosen BSON type’s contents: binary data with subtype/length, ObjectId, regex/options or a timestamp with seconds and increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L29838) — Appends a binary buffer to the BSON document.
- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L29839)
- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L29840) — Appends a new field to @bson of type BSON_TYPE_BOOL.
- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L29841) — Appends a field of type BSON_TYPE_CODE to the BSON document. @javascript should contain a script in javascript to be executed.
- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L29842) — Appends a field of type BSON_TYPE_CODEWSCOPE to the BSON document. @javascript should contain a script in javascript to be executed.
- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L29843) — Appends a new field to @bson of type BSON_TYPE_DATE_TIME.
- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L29844)
- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L29845) — Appends a new field of type BSON_TYPE_DECIMAL128 to @bson.
- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L29849) — Appends a new field to @bson of the type BSON_TYPE_DOUBLE.
- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L29850) — Appends a new field of type BSON_TYPE_INT32 to @bson.
- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L29851) — Appends a new field of type BSON_TYPE_INT64 to @bson.
- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L29852) — Appends a new field to @bson that is equivalent to the field currently pointed to by @iter.
- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L29853) — Appends a new field of type BSON_TYPE_MAXKEY to @bson.
- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L29854) — Appends a new field of type BSON_TYPE_MINKEY to @bson.
- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L29855) — Appends a BSON_TYPE_DATE_TIME field to @bson using the current time in UTC as the field value.
- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L29856) — Appends a new field to @bson with NULL for the value.
- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L29857) — Appends a new field to the @bson of type BSON_TYPE_OID using the contents of @oid.
- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L29858) — Appends a new field to @bson of type BSON_TYPE_REGEX. @regex should be the regex string. @options should contain the options for the regex.
- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L29859)
- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L29860)
- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L29861) — Appends a BSON_TYPE_DATE_TIME field to @bson using the time_t @value for the number of seconds since UNIX epoch in UTC.
- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L29862) — Appends a field of type BSON_TYPE_TIMESTAMP to @bson.
- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L29863) — Appends a BSON_TYPE_DATE_TIME field to @bson using the struct timeval provided.
- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L29864)
- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L29865) — Appends a new field to @bson using @key as the key and @value as the UTF-8 encoded value.
- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L29866)

### Creating and copying documents

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter`, `b`, `context` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `first_exclude` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L29927)
- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L29930) — Initialize a new context with the given flags
- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L29931) — Copies @bson into a newly allocated bson_t.
- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L29932) — Initializes @dst and copies the content from @src into @dst.
- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/document.lm2#L29933) — Does not call bson_init() on the dst.
- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L29934)
- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L29952) — Initializes a bson_t for use.
- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L29953)
- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L29954) — Initializes a bson_t using @data and @length.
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
- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L30036) — Allocates a new bson_t structure.
- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L30037) — Creates a new bson_t structure using the data provided. @buf should contain a bson document, or null pointer should be passed for new allocations.
- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L30038) — Creates a new bson_t structure using the data provided. @data should contain at least @length bytes that can be copied into the new bson_t structure.
- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L30039)
- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L30043)
- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30044) — Copies the contents of @src into @dst.
- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L30051)
- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L30052)
- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L30053)
- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30054) — Convert a string of 24 hexadecimal characters to a bson_oid_t without validating the input.
- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L30059)
- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L30060)
- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L30061)
- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L30062)
- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L30070) — This is equivalent to calling bson_destroy() and bson_init() on a #bson_t.
- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L30073) — This will allocate a new bson_t with enough bytes to hold a buffer sized @size. @size must be smaller than INT_MAX bytes.
- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L30094)
- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L30145)

<a id="purpose-values"></a>
## Values and conversions

OID, Decimal128, strings and vectors have distinct representations. Extended JSON converts BSON to text with a selected level of type preservation.

### JSON representation and document reading

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `data`, `len` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `opts`, `error` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29875)
- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29876)
- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29877)
- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29918) — Creates a new string containing @bson in canonical extended JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L29919) — Creates a new string containing @bson in the selected JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29920) — Creates a new string containing @bson in libbson's legacy JSON format.
- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L29921) — Creates a new string containing @bson in relaxed extended JSON format, conforming to the MongoDB Extended JSON Spec:
- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L30022)
- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L30024)
- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L30026)
- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L30027)
- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L30031)
- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L30065)
- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L30066)
- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L30086)

### ObjectId and Decimal128

| Arguments | Meaning and use |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | An ObjectId/Decimal128 and its text representation. ObjectId uses 24 hexadecimal characters; comparison functions take two OIDs. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L29936)
- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L29937)
- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L29938)
- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L30041)
- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30042) — Performs a qsort() style comparison between @oid1 and @oid2.
- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L30045)
- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30046) — Checks the equality of @oid1 and @oid2.
- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L30047)
- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30048) — Fetches the time @oid was generated.
- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L30049)
- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30050) — This function performs a DJB style hash upon the bytes contained in @oid.
- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L30055)
- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L30056) — This function contains a jump table to return the integer value for a character containing a hexadecimal value (0-9, a-f, A-F).
- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L30057)

### UTF-8

| Arguments | Meaning and use |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 with its byte length, or one Unicode code point. allow_null permits a NUL byte inside the validated range. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L30087)
- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L30088)
- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L30089)
- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L30090)

### Views, memory and version information

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | A BSON value/view, lookup key or allocator table. Domain/code and format build a diagnostic error. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L29929) — Obtain a pointer to the application-default bson_context_t
- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L29944) — Fetched the data buffer for @bson of @bson->len bytes in length.
- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L29945)
- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L29946)
- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L29947)
- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L29948)
- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L29949)
- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L29951) — Checks to see if @bson contains a field named @key.
- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L29955)
- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L30035)
- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L30040) — Determines the next larger power of two for the value of @v in a constant number of operations.
- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/document.lm2#L30072)
- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L30095)
- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L30096)
- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L30102)
- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L30114)
- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L30129)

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

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L29977)
- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L29978)
- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L29979)
- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L29980)
- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L29991)
- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L29992)
- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29993) — Similar to bson_iter_key() but performs no integrity checking.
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
- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30016) — Similar to bson_iter_type() but performs no integrity checking.
- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L30021)

### Reading a typed value

| Arguments | Meaning and use |
| --- | --- |
| `iter`, `writer`, `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Locations for the read value and its length. Array, document, binary and scope ranges refer to BSON data and share the document’s lifetime. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | A vector view, Decimal128, time or components of a special value; iter_a/iter_b selects two binary values for equality testing. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L29957)
- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L29958)
- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L29959)
- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L29960)
- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L29961)
- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L29962)
- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L29963)
- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L29964)
- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29965) — Similar to bson_iter_bool() but performs no integrity checking.
- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L29966)
- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29967) — Like bson_iter_code() but performs no integrity checks.
- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L29968)
- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L29969)
- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L29970)
- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L29971)
- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29972) — Similar to bson_iter_decimal128() but performs no integrity checks.
- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L29973)
- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L29974)
- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29975) — Similar to bson_iter_double() but does not perform an integrity checking.
- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L29976)
- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L29987)
- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29988) — Similar to bson_iter_int32() but with no integrity checking.
- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L29989)
- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29990) — Similar to bson_iter_int64() but without integrity checking.
- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L29996)
- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L29997) — Similar to bson_iter_oid() but performs no integrity checks.
- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L30008)
- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L30009)
- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L30010)
- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30011) — Similar to bson_iter_time_t() but performs no integrity checking.
- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L30012)
- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L30013)
- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30014) — Similar to bson_iter_timeval() but performs no integrity checking.
- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L30017)
- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30018) — Returns the length of a string currently pointed to by @iter.
- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L30019) — Similar to bson_iter_utf8() but performs no integrity checking.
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
## Validation and comparison

BSON validation detects format violations and can report an error position. Document comparison and key counting are separate operations, not substitutes for validation.

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | BSON-validation flags and error/byte-offset storage. Other is the second document for comparison; required_* supplies the version triple to check. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L29925)
- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L29926) — Compares @bson to @other in a qsort() style comparison.
- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L29935) — Counts the number of elements found in @bson.
- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L29941) — Checks to see if @bson and @other are equal.
- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L30091) — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L30092) — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L30093) — Validates a BSON document by walking through the document and inspecting the fields for valid content.

<a id="purpose-io"></a>
## Reading and writing

A reader consumes BSON documents sequentially from its source. Vector views separately read and write packed-array elements within the range represented by the view.

| Arguments | Meaning and use |
| --- | --- |
| `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |
| `reader`, `reached_eof` | Reader retains the position in a BSON sequence; reached_eof receives the end-of-input flag. |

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
## Memory and contexts

Creation, copying and destruction determine ownership of a document and its memory. A view over external bytes depends on that buffer; allocated strings and documents have their own release functions.

### Documents and contexts

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `context`, `ctx` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L29923)
- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L29924)
- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L29928) — Destroy and free a bson_context_t created by bson_context_new()
- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L29939) — Frees the resources associated with @bson.
- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L29940) — Destroys @bson similar to calling bson_destroy() except that the underlying buffer will be returned and ownership transferred to the caller if @steal is non-zero.
- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L30068)
- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L30069)
- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L30071)
- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L30075)

### Vector-data views

| Arguments | Meaning and use |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_1` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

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

### Memory and strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Allocation alignment/element count/element size, a string format and values, or a numeric parsing base. Endptr points to the first unconsumed character. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L29826)
- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L29827)
- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L29873)
- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L29874)
- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L29922)
- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L29942) — Reset the content of a bson_error_t to indicate no error.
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

[All operator groups](../operators.en.md)
