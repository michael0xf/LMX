# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L542) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3549) | MessagePack readers, writers, tags and trees. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L20745) | Byte swapping for fixed-width numeric values. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L11788) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L20812) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-values"></a>
## Types and values

A value has a type and the corresponding payload. Inspect the type before reading a number, string or container size; a MessagePack array tag is distinct from the array contents.

### Numeric values and byte order

| Arguments | Meaning and use |
| --- | --- |
| `node`, `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | A scalar used to build a tag, or a number whose bytes are swapped. For SDL_Swap*, arg1 is the number itself, not an array address. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L22820)
- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L22821)
- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L22822)
- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L22823) — Byte-swap a floating point number.
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L22967)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L22970)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L22971)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L22972)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L22973)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L22976)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L22982)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L23000)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L23002)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L23004)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L23005)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L23009)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L23012)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23013)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L23018)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L23020)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L23022)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L23023)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L23028)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L23031)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23032)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L23306)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L23318)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L23319)
- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L23326)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L23327)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L23328)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L23329)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L23330)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L23331)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L23332)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L23336)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L23338)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L23342)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L23343)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L23347)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L23348)
- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L23352)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L23353)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L23354)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L23355)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L23356)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L23357)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L23358)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L23367)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L23368)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L23369)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L23370)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L23371)
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L23420) — Performs a manual shortening conversion on the raw 64-bit representation of a double.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L23444)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L23445) — Gets the boolean value of a bool-type tag.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L23450)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L23456)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L23457)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L23458) — Gets the signed integer value of an int-type tag.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L23461) — Generates a bool tag.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L23464) — Generates a signed int tag.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/document.lm2#L23467) — Generates a double tag from a raw uint64_t.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/document.lm2#L23468) — Generates a float tag from a raw uint32_t.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L23471) — Generates an unsigned int tag.
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/document.lm2#L23475)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/document.lm2#L23476)
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L23481)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L23482) — Gets the unsigned integer value of a uint-type tag.

### Arrays, maps and node traversal

| Arguments | Meaning and use |
| --- | --- |
| `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L22934)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L22935)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L22943)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L22966)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L22969)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L22975)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L22984)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L22985)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L22991)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L22992)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L22998)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L23007)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L23016)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L23025)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L23302)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L23303)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L23304)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L23305)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L23307) — Checks that the given node contains a valid UTF-8 string.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L23308) — Checks that the given node contains a valid UTF-8 string with no NUL bytes.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L23309)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L23310) — Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L23311) — Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L23312) — Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L23313) — Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L23314) — Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L23315)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L23316) — Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L23317)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L23320) — Searches the given string array for a string matching the given node and returns its index.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L23321) — Searches the given string array for a string matching the given node, returning its index or count if no strings match.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L23322)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L23323)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L23324) — Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L23325) — Places the node's tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L23333)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L23334)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L23335)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L23337)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L23339)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L23340)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L23341)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L23344)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L23345)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L23346)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L23349)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L23350) — Checks that the given node indicates a missing node, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L23351) — Checks that the given node is of nil type, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L23359)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L23360)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L23361)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L23362)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L23363)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L23364)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L23365) — Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L23366)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L23372) — Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L23440)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L23441) — Gets the number of elements in an array tag.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L23459) — Generates an array tag.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L23465) — Generates a map tag.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L23472)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L23473) — Gets the number of key-value pairs in a map tag.

<a id="example-capi_16462462601c975c"></a>
#### Example: `document\binary\mpack_tag_array_count`

Read the element count from a valid array tag.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\mpack\prepared\mpack_tag_array_count(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `tag` | An mpack_tag_t made by mpack_tag_array(3), with type mpack_type_array. |

Conditions of this example:

- Admit the exact tag layout; the function asserts the array tag kind, so a different tag kind is not a valid fixture.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L62)

### Strings and binary values

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `type`, `exttype`, `string`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L22937)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L22938)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22939)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L22940)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22941)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L22942)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22968)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L22980)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L22988)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L22989)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L22993)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L22999)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L23003)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L23010)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L23017)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L23021)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L23029)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L23035)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L23036)
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L23442)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L23443) — Gets the length in bytes of a bin-type tag.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L23446) — Gets the length in bytes of a str-, bin- or ext-type tag.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L23452)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L23453) — Gets the extension type (exttype) of an ext-type tag.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L23454) — Gets the length in bytes of an ext-type tag.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L23460) — Generates a bin tag.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L23462) — Generates an ext tag.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L23469) — Generates a str tag.
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L23477)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L23478) — Gets the length in bytes of a str-type tag.
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L23517) — Converts an MPack type to a string.

### Types, tags and empty values

| Arguments | Meaning and use |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `obj`, `value`, `it`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L22837) — Check if a UsefulBuf is empty or not.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L22838) — Check if a UsefulBufC is empty or not.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L22839) — Check if a UsefulBuf is NULLUsefulBuf or not.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L22840) — Check if a UsefulBufC is NULLUsefulBufC or not.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L22841) — Check if a UsefulBuf is NULLUsefulBuf or empty.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L22842) — Check if a UsefulBufC is NULLUsefulBufC or empty.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L22843) — Find first byte that is not a particular byte value.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L22893) — Returns 1 if buffer given to UsefulOutBuf_Init() was NULL.
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L22936)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L22974)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L22977)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L22978)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L22979)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L22981)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L22983)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L22986)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L22987)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L22990)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L22994)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L22995)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L23001)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L23006)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L23008)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L23011)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L23014)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L23015)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L23019)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L23024)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L23026)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L23027)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L23030)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L23033)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L23034)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L23090)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L23091)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L23092)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L23093)
- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L23301)
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L23447) — Compares two tags with an arbitrary fixed ordering.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L23448) — Generates a debug string description of the given tag into the given buffer.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L23449) — Generates a json-like debug description of the given tag into the given buffer.
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L23451) — Compares two tags for equality.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L23455)
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L23463) — Generates a bool tag with value false.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L23466) — Generates a nil tag.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L23470) — Generates a bool tag with value true.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L23474)
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L23479)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L23480) — Gets the type of a tag.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L23507)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L23508)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
