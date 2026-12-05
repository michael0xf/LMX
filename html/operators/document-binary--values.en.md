# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L479) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3146) | MessagePack readers, writers, tags and trees. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L18590) | Byte swapping for fixed-width numeric values. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10507) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L18650) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-values"></a>
## Types and values

A value has a type and the corresponding payload. Inspect the type before reading a number, string or container size; a MessagePack array tag is distinct from the array contents.

### Numeric values and byte order

| Arguments | Meaning and use |
| --- | --- |
| `node`, `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | A scalar used to build a tag, or a number whose bytes are swapped. For SDL_Swap*, arg1 is the number itself, not an array address. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L18596)
- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L18601)
- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L18606)
- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L18616) — Byte-swap a floating point number.
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L19105)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L19115)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L19120)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L19125)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L19130)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L19145)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L19175)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L1584)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L1611)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L1632)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L1643)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L1621)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L1648)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1713)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L1493)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L1503)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L1513)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L1518)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L1543)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L1558)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1563)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5397)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5422)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5427)
- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5447)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5452)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5457)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5462)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5467)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5472)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5477)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3262)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3498)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3267)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3272)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3503)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3508)
- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L5507)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3349)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3285)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3336)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L5512)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5517)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5522)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L5567)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L5572)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L5577)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L5582)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L5587)
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L6375) — Performs a manual shortening conversion on the raw 64-bit representation of a double.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L3152)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6006) — Gets the boolean value of a bool-type tag.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L3168)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L3179)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L3221)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6026) — Gets the signed integer value of an int-type tag.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L3157) — Generates a bool tag.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L3226) — Generates a signed int tag.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6385) — Generates a double tag from a raw uint64_t.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6364) — Generates a float tag from a raw uint32_t.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L6390) — Generates an unsigned int tag.
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/document.lm2#L6036)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/document.lm2#L6041)
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L6395)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6056) — Gets the unsigned integer value of a uint-type tag.

### Arrays, maps and node traversal

| Arguments | Meaning and use |
| --- | --- |
| `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L18967)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L18972)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L19013)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L19100)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L18987)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L19140)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L19018)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L19030)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L19059)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L18751)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L1675)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L1685)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L1483)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L1528)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3455)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5382)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5387)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5392)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L5402) — Checks that the given node contains a valid UTF-8 string.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5407) — Checks that the given node contains a valid UTF-8 string with no NUL bytes.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3444)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3378) — Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3361) — Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3366) — Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3383) — Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3476) — Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5412)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3481) — Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L5417)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3298) — Searches the given string array for a string matching the given node and returns its index.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3303) — Searches the given string array for a string matching the given node, returning its index or count if no strings match.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5432)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5437)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L5442) — Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5598) — Places the node's tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5482)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5487)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3315)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3395)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L5492)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3320)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3325)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3460)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3400)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3405)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3465)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L5497) — Checks that the given node indicates a missing node, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L5502) — Checks that the given node is of nil type, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5527)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L5532)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5537)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5542)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L5547)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5552)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L5557) — Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5562)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3486) — Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L3190)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L5996) — Gets the number of elements in an array tag.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L6334) — Generates an array tag.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L6339) — Generates a map tag.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L3195)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6031) — Gets the number of key-value pairs in a map tag.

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

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L19085)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L19253)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L19198)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L19203)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L19208)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L19213)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L19110)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L19165)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L19185)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L19351)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L18659)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L1680)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L1702)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L1690)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L1488)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L1508)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L1548)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L753)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L758)
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L3205)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6001) — Gets the length in bytes of a bin-type tag.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6011) — Gets the length in bytes of a str-, bin- or ext-type tag.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3238)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6016) — Gets the extension type (exttype) of an ext-type tag.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6021) — Gets the length in bytes of an ext-type tag.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L6349) — Generates a bin tag.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3250) — Generates an ext tag.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L6354) — Generates a str tag.
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L3210)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6046) — Gets the length in bytes of a str-type tag.
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L5608) — Converts an MPack type to a string.

### Types, tags and empty values

| Arguments | Meaning and use |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `obj`, `value`, `it`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L13911) — Check if a UsefulBuf is empty or not.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L13916) — Check if a UsefulBufC is empty or not.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L13921) — Check if a UsefulBuf is NULLUsefulBuf or not.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L13926) — Check if a UsefulBufC is NULLUsefulBufC or not.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L13931) — Check if a UsefulBuf is NULLUsefulBuf or empty.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L13936) — Check if a UsefulBufC is NULLUsefulBufC or empty.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L10644) — Find first byte that is not a particular byte value.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14739) — Returns 1 if buffer given to UsefulOutBuf_Init() was NULL.
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L18977)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L19135)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L19150)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L19155)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L19160)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L19170)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L19180)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L18992)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L18997)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L19054)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L18846)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L19002)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L1595)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L1616)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L1659)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L1600)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L1718)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L1664)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L1498)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L1523)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L1533)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L1538)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L1553)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L1568)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L1573)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1272)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1277)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L836)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L1078)
- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L6148)
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L5367) — Compares two tags with an arbitrary fixed ordering.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3417) — Generates a debug string description of the given tag into the given buffer.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3432) — Generates a json-like debug description of the given tag into the given buffer.
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L5372) — Compares two tags for equality.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L5320)
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L5325) — Generates a bool tag with value false.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L5330) — Generates a nil tag.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L5335) — Generates a bool tag with value true.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L5340)
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L5345)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6051) — Gets the type of a tag.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6101)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6106)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
