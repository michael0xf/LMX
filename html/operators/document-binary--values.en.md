# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Byte swapping for fixed-width numeric values. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-values"></a>
## Types and values

A value has a type and the corresponding payload. Inspect the type before reading a number, string or container size; a MessagePack array tag is distinct from the array contents.

### Numeric values and byte order

- `document\binary\SDL_Swap16`
- `document\binary\SDL_Swap32`
- `document\binary\SDL_Swap64`
- `document\binary\SDL_SwapFloat` — Byte-swap a floating point number.
- `document\binary\cbor_value_is_boolean`
- `document\binary\cbor_value_is_double`
- `document\binary\cbor_value_is_float`
- `document\binary\cbor_value_is_half_float`
- `document\binary\cbor_value_is_integer`
- `document\binary\cbor_value_is_negative_integer`
- `document\binary\cbor_value_is_unsigned_integer`
- `document\binary\cmp_object_as_bool`
- `document\binary\cmp_object_as_double`
- `document\binary\cmp_object_as_float`
- `document\binary\cmp_object_as_int`
- `document\binary\cmp_object_as_sinteger`
- `document\binary\cmp_object_as_uint`
- `document\binary\cmp_object_as_uinteger`
- `document\binary\cmp_object_is_bool`
- `document\binary\cmp_object_is_double`
- `document\binary\cmp_object_is_float`
- `document\binary\cmp_object_is_int`
- `document\binary\cmp_object_is_sinteger`
- `document\binary\cmp_object_is_uint`
- `document\binary\cmp_object_is_uinteger`
- `document\binary\mpack_node_bool`
- `document\binary\mpack_node_double`
- `document\binary\mpack_node_double_strict`
- `document\binary\mpack_node_float`
- `document\binary\mpack_node_float_strict`
- `document\binary\mpack_node_i16`
- `document\binary\mpack_node_i32`
- `document\binary\mpack_node_i64`
- `document\binary\mpack_node_i8`
- `document\binary\mpack_node_int`
- `document\binary\mpack_node_map_contains_int`
- `document\binary\mpack_node_map_contains_uint`
- `document\binary\mpack_node_map_int`
- `document\binary\mpack_node_map_int_optional`
- `document\binary\mpack_node_map_uint`
- `document\binary\mpack_node_map_uint_optional`
- `document\binary\mpack_node_print`
- `document\binary\mpack_node_print_to_buffer`
- `document\binary\mpack_node_print_to_callback`
- `document\binary\mpack_node_print_to_file`
- `document\binary\mpack_node_print_to_stdout`
- `document\binary\mpack_node_raw_double`
- `document\binary\mpack_node_raw_float`
- `document\binary\mpack_node_u16`
- `document\binary\mpack_node_u32`
- `document\binary\mpack_node_u64`
- `document\binary\mpack_node_u8`
- `document\binary\mpack_node_uint`
- `document\binary\mpack_shorten_raw_double_to_float` — Performs a manual shortening conversion on the raw 64-bit representation of a double.
- `document\binary\mpack_tag_bool`
- `document\binary\mpack_tag_bool_value` — Gets the boolean value of a bool-type tag.
- `document\binary\mpack_tag_double`
- `document\binary\mpack_tag_float`
- `document\binary\mpack_tag_int`
- `document\binary\mpack_tag_int_value` — Gets the signed integer value of an int-type tag.
- `document\binary\mpack_tag_make_bool` — Generates a bool tag.
- `document\binary\mpack_tag_make_int` — Generates a signed int tag.
- `document\binary\mpack_tag_make_raw_double` — Generates a double tag from a raw uint64_t.
- `document\binary\mpack_tag_make_raw_float` — Generates a float tag from a raw uint32_t.
- `document\binary\mpack_tag_make_uint` — Generates an unsigned int tag.
- `document\binary\mpack_tag_raw_double_value`
- `document\binary\mpack_tag_raw_float_value`
- `document\binary\mpack_tag_uint`
- `document\binary\mpack_tag_uint_value` — Gets the unsigned integer value of a uint-type tag.

### Arrays, maps and node traversal

- `document\binary\cbor_value_advance`
- `document\binary\cbor_value_advance_fixed`
- `document\binary\cbor_value_enter_container`
- `document\binary\cbor_value_is_array`
- `document\binary\cbor_value_is_container`
- `document\binary\cbor_value_is_map`
- `document\binary\cbor_value_leave_container`
- `document\binary\cbor_value_map_find_value`
- `document\binary\cbor_value_to_pretty_advance`
- `document\binary\cbor_value_to_pretty_advance_flags`
- `document\binary\cmp_object_as_array`
- `document\binary\cmp_object_as_map`
- `document\binary\cmp_object_is_array`
- `document\binary\cmp_object_is_map`
- `document\binary\mpack_node_array_at`
- `document\binary\mpack_node_array_length`
- `document\binary\mpack_node_bin_data`
- `document\binary\mpack_node_bin_size`
- `document\binary\mpack_node_check_utf8` — Checks that the given node contains a valid UTF-8 string.
- `document\binary\mpack_node_check_utf8_cstr` — Checks that the given node contains a valid UTF-8 string with no NUL bytes.
- `document\binary\mpack_node_child`
- `document\binary\mpack_node_copy_cstr` — Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- `document\binary\mpack_node_copy_data` — Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.
- `document\binary\mpack_node_copy_utf8` — Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.
- `document\binary\mpack_node_copy_utf8_cstr` — Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- `document\binary\mpack_node_cstr_alloc` — Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.
- `document\binary\mpack_node_data`
- `document\binary\mpack_node_data_alloc` — Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.
- `document\binary\mpack_node_data_len`
- `document\binary\mpack_node_enum` — Searches the given string array for a string matching the given node and returns its index.
- `document\binary\mpack_node_enum_optional` — Searches the given string array for a string matching the given node, returning its index or count if no strings match.
- `document\binary\mpack_node_error`
- `document\binary\mpack_node_exttype`
- `document\binary\mpack_node_false` — Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.
- `document\binary\mpack_node_flag_error` — Places the node's tree in the given error state, calling the error callback if one is set.
- `document\binary\mpack_node_is_missing`
- `document\binary\mpack_node_is_nil`
- `document\binary\mpack_node_map_contains_cstr`
- `document\binary\mpack_node_map_contains_str`
- `document\binary\mpack_node_map_count`
- `document\binary\mpack_node_map_cstr`
- `document\binary\mpack_node_map_cstr_optional`
- `document\binary\mpack_node_map_key_at`
- `document\binary\mpack_node_map_str`
- `document\binary\mpack_node_map_str_optional`
- `document\binary\mpack_node_map_value_at`
- `document\binary\mpack_node_missing` — Checks that the given node indicates a missing node, raising mpack_error_type otherwise.
- `document\binary\mpack_node_nil` — Checks that the given node is of nil type, raising mpack_error_type otherwise.
- `document\binary\mpack_node_str`
- `document\binary\mpack_node_strlen`
- `document\binary\mpack_node_tag`
- `document\binary\mpack_node_timestamp`
- `document\binary\mpack_node_timestamp_nanoseconds`
- `document\binary\mpack_node_timestamp_seconds`
- `document\binary\mpack_node_true` — Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.
- `document\binary\mpack_node_type`
- `document\binary\mpack_node_utf8_cstr_alloc` — Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.
- `document\binary\mpack_tag_array`
- `document\binary\mpack_tag_array_count` — Gets the number of elements in an array tag.
- `document\binary\mpack_tag_make_array` — Generates an array tag.
- `document\binary\mpack_tag_make_map` — Generates a map tag.
- `document\binary\mpack_tag_map`
- `document\binary\mpack_tag_map_count` — Gets the number of key-value pairs in a map tag.

<a id="example-capi_16462462601c975c"></a>
#### Example: `document\binary\mpack_tag_array_count`

Read the element count from a valid array tag.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_mpack\capi_16462462601c975c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `tag` | An mpack_tag_t made by mpack_tag_array(3), with type mpack_type_array. |

Conditions of this example:

- Admit the exact tag layout; the function asserts the array tag kind, so a different tag kind is not a valid fixture.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L61)

### Strings and binary values

- `document\binary\cbor_value_begin_string_iteration`
- `document\binary\cbor_value_calculate_string_length`
- `document\binary\cbor_value_copy_byte_string`
- `document\binary\cbor_value_copy_text_string`
- `document\binary\cbor_value_dup_byte_string`
- `document\binary\cbor_value_dup_text_string`
- `document\binary\cbor_value_is_byte_string`
- `document\binary\cbor_value_is_text_string`
- `document\binary\cbor_value_string_iteration_at_end`
- `document\binary\cbor_value_text_string_equals`
- `document\binary\cbor_value_to_pretty_stream`
- `document\binary\cmp_object_as_bin`
- `document\binary\cmp_object_as_ext`
- `document\binary\cmp_object_as_str`
- `document\binary\cmp_object_is_bin`
- `document\binary\cmp_object_is_ext`
- `document\binary\cmp_object_is_str`
- `document\binary\cmp_object_to_bin`
- `document\binary\cmp_object_to_str`
- `document\binary\mpack_tag_bin`
- `document\binary\mpack_tag_bin_length` — Gets the length in bytes of a bin-type tag.
- `document\binary\mpack_tag_bytes` — Gets the length in bytes of a str-, bin- or ext-type tag.
- `document\binary\mpack_tag_ext`
- `document\binary\mpack_tag_ext_exttype` — Gets the extension type (exttype) of an ext-type tag.
- `document\binary\mpack_tag_ext_length` — Gets the length in bytes of an ext-type tag.
- `document\binary\mpack_tag_make_bin` — Generates a bin tag.
- `document\binary\mpack_tag_make_ext` — Generates an ext tag.
- `document\binary\mpack_tag_make_str` — Generates a str tag.
- `document\binary\mpack_tag_str`
- `document\binary\mpack_tag_str_length` — Gets the length in bytes of a str-type tag.
- `document\binary\mpack_type_to_string` — Converts an MPack type to a string.

### Types, tags and empty values

- `document\binary\UsefulBuf_IsEmpty` — Check if a UsefulBuf is empty or not.
- `document\binary\UsefulBuf_IsEmptyC` — Check if a UsefulBufC is empty or not.
- `document\binary\UsefulBuf_IsNULL` — Check if a UsefulBuf is NULLUsefulBuf or not.
- `document\binary\UsefulBuf_IsNULLC` — Check if a UsefulBufC is NULLUsefulBufC or not.
- `document\binary\UsefulBuf_IsNULLOrEmpty` — Check if a UsefulBuf is NULLUsefulBuf or empty.
- `document\binary\UsefulBuf_IsNULLOrEmptyC` — Check if a UsefulBufC is NULLUsefulBufC or empty.
- `document\binary\UsefulBuf_IsValue` — Find first byte that is not a particular byte value.
- `document\binary\UsefulOutBuf_IsBufferNULL` — Returns 1 if buffer given to UsefulOutBuf_Init() was NULL.
- `document\binary\cbor_value_at_end`
- `document\binary\cbor_value_is_length_known`
- `document\binary\cbor_value_is_null`
- `document\binary\cbor_value_is_simple_type`
- `document\binary\cbor_value_is_tag`
- `document\binary\cbor_value_is_undefined`
- `document\binary\cbor_value_is_valid`
- `document\binary\cbor_value_reparse`
- `document\binary\cbor_value_skip_tag`
- `document\binary\cbor_value_to_pretty`
- `document\binary\cbor_value_validate`
- `document\binary\cbor_value_validate_basic`
- `document\binary\cmp_object_as_char`
- `document\binary\cmp_object_as_long`
- `document\binary\cmp_object_as_short`
- `document\binary\cmp_object_as_uchar`
- `document\binary\cmp_object_as_ulong`
- `document\binary\cmp_object_as_ushort`
- `document\binary\cmp_object_is_char`
- `document\binary\cmp_object_is_long`
- `document\binary\cmp_object_is_nil`
- `document\binary\cmp_object_is_short`
- `document\binary\cmp_object_is_uchar`
- `document\binary\cmp_object_is_ulong`
- `document\binary\cmp_object_is_ushort`
- `document\binary\cmp_skip_object`
- `document\binary\cmp_skip_object_flat`
- `document\binary\cmp_skip_object_limit`
- `document\binary\cmp_skip_object_no_limit`
- `document\binary\mpack_node`
- `document\binary\mpack_tag_cmp` — Compares two tags with an arbitrary fixed ordering.
- `document\binary\mpack_tag_debug_describe` — Generates a debug string description of the given tag into the given buffer.
- `document\binary\mpack_tag_debug_pseudo_json` — Generates a json-like debug description of the given tag into the given buffer.
- `document\binary\mpack_tag_equal` — Compares two tags for equality.
- `document\binary\mpack_tag_false`
- `document\binary\mpack_tag_make_false` — Generates a bool tag with value false.
- `document\binary\mpack_tag_make_nil` — Generates a nil tag.
- `document\binary\mpack_tag_make_true` — Generates a bool tag with value true.
- `document\binary\mpack_tag_nil`
- `document\binary\mpack_tag_true`
- `document\binary\mpack_tag_type` — Gets the type of a tag.
- `document\binary\mpack_tree_missing_node`
- `document\binary\mpack_tree_nil_node`

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
