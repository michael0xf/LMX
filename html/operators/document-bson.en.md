# BSON documents

BSON documents — the libbson library.

[All operator groups](../operators.en.md)

Group: `document\bson`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Building, traversing and validating BSON, including Decimal128, OID and vector values. |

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
- `document\bson\bson_array_builder_build` — bson_array_builder_build initializes and moves BSON data to `out`. `bab` may be reused and will start appending a new array at index "0".
- `document\bson\bson_array_builder_destroy`
- `document\bson\bson_array_builder_new` — bson_array_builder_new may be used to build a top-level BSON array.

### Dense vector values

- `document\bson\bson_append_array_from_vector` — If @iter points to a supported vector type, converts the vector to a BSON array appended to @bson.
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

### Nested documents and arrays

- `document\bson\bson_append_array` — Appends a BSON array to @bson.
- `document\bson\bson_append_array_begin`
- `document\bson\bson_append_array_builder_begin`
- `document\bson\bson_append_array_builder_end`
- `document\bson\bson_append_array_end` — Finishes the appending of a array to a @bson. @child is considered disposed after this call and should not be used any further.
- `document\bson\bson_append_array_unsafe_begin`
- `document\bson\bson_append_document` — Appends a new field to @bson of the type BSON_TYPE_DOCUMENT.
- `document\bson\bson_append_document_begin` — Appends a new field named @key to @bson.
- `document\bson\bson_append_document_end` — Finishes the appending of a document to a @bson. @child is considered disposed after this call and should not be used any further.

### Scalar fields

- `document\bson\bson_append_binary` — Appends a binary buffer to the BSON document.
- `document\bson\bson_append_binary_uninit`
- `document\bson\bson_append_bool` — Appends a new field to @bson of type BSON_TYPE_BOOL.
- `document\bson\bson_append_code` — Appends a field of type BSON_TYPE_CODE to the BSON document. @javascript should contain a script in javascript to be executed.
- `document\bson\bson_append_code_with_scope` — Appends a field of type BSON_TYPE_CODEWSCOPE to the BSON document. @javascript should contain a script in javascript to be executed.
- `document\bson\bson_append_date_time` — Appends a new field to @bson of type BSON_TYPE_DATE_TIME.
- `document\bson\bson_append_dbpointer`
- `document\bson\bson_append_decimal128` — Appends a new field of type BSON_TYPE_DECIMAL128 to @bson.
- `document\bson\bson_append_double` — Appends a new field to @bson of the type BSON_TYPE_DOUBLE.
- `document\bson\bson_append_int32` — Appends a new field of type BSON_TYPE_INT32 to @bson.
- `document\bson\bson_append_int64` — Appends a new field of type BSON_TYPE_INT64 to @bson.
- `document\bson\bson_append_iter` — Appends a new field to @bson that is equivalent to the field currently pointed to by @iter.
- `document\bson\bson_append_maxkey` — Appends a new field of type BSON_TYPE_MAXKEY to @bson.
- `document\bson\bson_append_minkey` — Appends a new field of type BSON_TYPE_MINKEY to @bson.
- `document\bson\bson_append_now_utc` — Appends a BSON_TYPE_DATE_TIME field to @bson using the current time in UTC as the field value.
- `document\bson\bson_append_null` — Appends a new field to @bson with NULL for the value.
- `document\bson\bson_append_oid` — Appends a new field to the @bson of type BSON_TYPE_OID using the contents of @oid.
- `document\bson\bson_append_regex` — Appends a new field to @bson of type BSON_TYPE_REGEX. @regex should be the regex string. @options should contain the options for the regex.
- `document\bson\bson_append_regex_w_len`
- `document\bson\bson_append_symbol`
- `document\bson\bson_append_time_t` — Appends a BSON_TYPE_DATE_TIME field to @bson using the time_t @value for the number of seconds since UNIX epoch in UTC.
- `document\bson\bson_append_timestamp` — Appends a field of type BSON_TYPE_TIMESTAMP to @bson.
- `document\bson\bson_append_timeval` — Appends a BSON_TYPE_DATE_TIME field to @bson using the struct timeval provided.
- `document\bson\bson_append_undefined`
- `document\bson\bson_append_utf8` — Appends a new field to @bson using @key as the key and @value as the UTF-8 encoded value.
- `document\bson\bson_append_value`

### Creating and copying documents

- `document\bson\bson_concat`
- `document\bson\bson_context_new` — Initialize a new context with the given flags
- `document\bson\bson_copy` — Copies @bson into a newly allocated bson_t.
- `document\bson\bson_copy_to` — Initializes @dst and copies the content from @src into @dst.
- `document\bson\bson_copy_to_excluding_noinit` — Does not call bson_init() on the dst.
- `document\bson\bson_copy_to_excluding_noinit_va`
- `document\bson\bson_init` — Initializes a bson_t for use.
- `document\bson\bson_init_from_json`
- `document\bson\bson_init_static` — Initializes a bson_t using @data and @length.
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
- `document\bson\bson_new` — Allocates a new bson_t structure.
- `document\bson\bson_new_from_buffer` — Creates a new bson_t structure using the data provided. @buf should contain a bson document, or null pointer should be passed for new allocations.
- `document\bson\bson_new_from_data` — Creates a new bson_t structure using the data provided. @data should contain at least @length bytes that can be copied into the new bson_t structure.
- `document\bson\bson_new_from_json`
- `document\bson\bson_oid_copy`
- `document\bson\bson_oid_copy_unsafe` — Copies the contents of @src into @dst.
- `document\bson\bson_oid_init`
- `document\bson\bson_oid_init_from_data`
- `document\bson\bson_oid_init_from_string`
- `document\bson\bson_oid_init_from_string_unsafe` — Convert a string of 24 hexadecimal characters to a bson_oid_t without validating the input.
- `document\bson\bson_reader_new_from_data`
- `document\bson\bson_reader_new_from_fd`
- `document\bson\bson_reader_new_from_file`
- `document\bson\bson_reader_new_from_handle`
- `document\bson\bson_reinit` — This is equivalent to calling bson_destroy() and bson_init() on a #bson_t.
- `document\bson\bson_sized_new` — This will allocate a new bson_t with enough bytes to hold a buffer sized @size. @size must be smaller than INT_MAX bytes.
- `document\bson\bson_value_copy`
- `document\bson\bson_writer_new`

<a id="purpose-values"></a>
## Values and conversions

OID, Decimal128, strings and vectors have distinct representations. Extended JSON converts BSON to text with a selected level of type preservation.

### JSON representation and document reading

- `document\bson\bson_array_as_canonical_extended_json`
- `document\bson\bson_array_as_legacy_extended_json`
- `document\bson\bson_array_as_relaxed_extended_json`
- `document\bson\bson_as_canonical_extended_json` — Creates a new string containing @bson in canonical extended JSON format, conforming to the MongoDB Extended JSON Spec:
- `document\bson\bson_as_json_with_opts` — Creates a new string containing @bson in the selected JSON format, conforming to the MongoDB Extended JSON Spec:
- `document\bson\bson_as_legacy_extended_json` — Creates a new string containing @bson in libbson's legacy JSON format.
- `document\bson\bson_as_relaxed_extended_json` — Creates a new string containing @bson in relaxed extended JSON format, conforming to the MongoDB Extended JSON Spec:
- `document\bson\bson_json_data_reader_ingest`
- `document\bson\bson_json_opts_destroy`
- `document\bson\bson_json_opts_set_outermost_array`
- `document\bson\bson_json_reader_destroy`
- `document\bson\bson_json_reader_read`
- `document\bson\bson_reader_set_destroy_func`
- `document\bson\bson_reader_set_read_func`
- `document\bson\bson_utf8_escape_for_json`

### ObjectId and Decimal128

- `document\bson\bson_decimal128_from_string`
- `document\bson\bson_decimal128_from_string_w_len`
- `document\bson\bson_decimal128_to_string`
- `document\bson\bson_oid_compare`
- `document\bson\bson_oid_compare_unsafe` — Performs a qsort() style comparison between @oid1 and @oid2.
- `document\bson\bson_oid_equal`
- `document\bson\bson_oid_equal_unsafe` — Checks the equality of @oid1 and @oid2.
- `document\bson\bson_oid_get_time_t`
- `document\bson\bson_oid_get_time_t_unsafe` — Fetches the time @oid was generated.
- `document\bson\bson_oid_hash`
- `document\bson\bson_oid_hash_unsafe` — This function performs a DJB style hash upon the bytes contained in @oid.
- `document\bson\bson_oid_is_valid`
- `document\bson\bson_oid_parse_hex_char` — This function contains a jump table to return the integer value for a character containing a hexadecimal value (0-9, a-f, A-F).
- `document\bson\bson_oid_to_string`

### UTF-8

- `document\bson\bson_utf8_from_unichar`
- `document\bson\bson_utf8_get_char`
- `document\bson\bson_utf8_next_char`
- `document\bson\bson_utf8_validate`

### Views, memory and version information

- `document\bson\bson_context_get_default` — Obtain a pointer to the application-default bson_context_t
- `document\bson\bson_get_data` — Fetched the data buffer for @bson of @bson->len bytes in length.
- `document\bson\bson_get_major_version`
- `document\bson\bson_get_micro_version`
- `document\bson\bson_get_minor_version`
- `document\bson\bson_get_monotonic_time`
- `document\bson\bson_get_version`
- `document\bson\bson_has_field` — Checks to see if @bson contains a field named @key.
- `document\bson\bson_is_power_of_two`
- `document\bson\bson_mem_set_vtable`
- `document\bson\bson_next_power_of_two` — Determines the next larger power of two for the value of @v in a constant number of operations.
- `document\bson\bson_set_error`
- `document\bson\bson_value_destroy`
- `document\bson\bson_vector_binary_view_impl_as_const`
- `document\bson\bson_vector_float32_view_as_const`
- `document\bson\bson_vector_int8_view_as_const`
- `document\bson\bson_vector_packed_bit_view_as_const`

<a id="example-capi_198a741c0cd2d423"></a>
#### Example: `document\bson\bson_get_major_version`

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

[LMX example](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx#L58)

<a id="purpose-iteration"></a>
## Field iteration and lookup

An iterator points to one document field. Initialize it and move to a field before checking its type and reading its value; recursive traversal enters a nested document or array.

### Advancing, finding and visiting fields

- `document\bson\bson_iter_find`
- `document\bson\bson_iter_find_case`
- `document\bson\bson_iter_find_descendant`
- `document\bson\bson_iter_find_w_len`
- `document\bson\bson_iter_key`
- `document\bson\bson_iter_key_len`
- `document\bson\bson_iter_key_unsafe` — Similar to bson_iter_key() but performs no integrity checking.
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
- `document\bson\bson_iter_type_unsafe` — Similar to bson_iter_type() but performs no integrity checking.
- `document\bson\bson_iter_visit_all`

### Reading a typed value

- `document\bson\bson_iter_array`
- `document\bson\bson_iter_as_bool`
- `document\bson\bson_iter_as_double`
- `document\bson\bson_iter_as_int64`
- `document\bson\bson_iter_binary`
- `document\bson\bson_iter_binary_equal`
- `document\bson\bson_iter_binary_subtype`
- `document\bson\bson_iter_bool`
- `document\bson\bson_iter_bool_unsafe` — Similar to bson_iter_bool() but performs no integrity checking.
- `document\bson\bson_iter_code`
- `document\bson\bson_iter_code_unsafe` — Like bson_iter_code() but performs no integrity checks.
- `document\bson\bson_iter_codewscope`
- `document\bson\bson_iter_date_time`
- `document\bson\bson_iter_dbpointer`
- `document\bson\bson_iter_decimal128`
- `document\bson\bson_iter_decimal128_unsafe` — Similar to bson_iter_decimal128() but performs no integrity checks.
- `document\bson\bson_iter_document`
- `document\bson\bson_iter_double`
- `document\bson\bson_iter_double_unsafe` — Similar to bson_iter_double() but does not perform an integrity checking.
- `document\bson\bson_iter_dup_utf8`
- `document\bson\bson_iter_int32`
- `document\bson\bson_iter_int32_unsafe` — Similar to bson_iter_int32() but with no integrity checking.
- `document\bson\bson_iter_int64`
- `document\bson\bson_iter_int64_unsafe` — Similar to bson_iter_int64() but without integrity checking.
- `document\bson\bson_iter_oid`
- `document\bson\bson_iter_oid_unsafe` — Similar to bson_iter_oid() but performs no integrity checks.
- `document\bson\bson_iter_regex`
- `document\bson\bson_iter_symbol`
- `document\bson\bson_iter_time_t`
- `document\bson\bson_iter_time_t_unsafe` — Similar to bson_iter_time_t() but performs no integrity checking.
- `document\bson\bson_iter_timestamp`
- `document\bson\bson_iter_timeval`
- `document\bson\bson_iter_timeval_unsafe` — Similar to bson_iter_timeval() but performs no integrity checking.
- `document\bson\bson_iter_utf8`
- `document\bson\bson_iter_utf8_len_unsafe` — Returns the length of a string currently pointed to by @iter.
- `document\bson\bson_iter_utf8_unsafe` — Similar to bson_iter_utf8() but performs no integrity checking.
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
## Validation and comparison

BSON validation detects format violations and can report an error position. Document comparison and key counting are separate operations, not substitutes for validation.

- `document\bson\bson_check_version`
- `document\bson\bson_compare` — Compares @bson to @other in a qsort() style comparison.
- `document\bson\bson_count_keys` — Counts the number of elements found in @bson.
- `document\bson\bson_equal` — Checks to see if @bson and @other are equal.
- `document\bson\bson_validate` — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- `document\bson\bson_validate_with_error` — Validates a BSON document by walking through the document and inspecting the fields for valid content.
- `document\bson\bson_validate_with_error_and_offset` — Validates a BSON document by walking through the document and inspecting the fields for valid content.

<a id="purpose-io"></a>
## Reading and writing

A reader consumes BSON documents sequentially from its source. Vector views separately read and write packed-array elements within the range represented by the view.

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
## Memory and contexts

Creation, copying and destruction determine ownership of a document and its memory. A view over external bytes depends on that buffer; allocated strings and documents have their own release functions.

### Documents and contexts

- `document\bson\bson_bcon_magic`
- `document\bson\bson_bcone_magic`
- `document\bson\bson_context_destroy` — Destroy and free a bson_context_t created by bson_context_new()
- `document\bson\bson_destroy` — Frees the resources associated with @bson.
- `document\bson\bson_destroy_with_steal` — Destroys @bson similar to calling bson_destroy() except that the underlying buffer will be returned and ownership transferred to the caller if @steal is non-zero.
- `document\bson\bson_realloc`
- `document\bson\bson_realloc_ctx`
- `document\bson\bson_reserve_buffer`
- `document\bson\bson_steal`

### Vector-data views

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

### Memory and strings

- `document\bson\bson_aligned_alloc`
- `document\bson\bson_aligned_alloc0`
- `document\bson\bson_array_alloc`
- `document\bson\bson_array_alloc0`
- `document\bson\bson_ascii_strtoll`
- `document\bson\bson_error_clear` — Reset the content of a bson_error_t to indicate no error.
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

[All operator groups](../operators.en.md)
