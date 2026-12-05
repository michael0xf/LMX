# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `node`, `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | A scalar used to build a tag, or a number whose bytes are swapped. For SDL_Swap*, arg1 is the number itself, not an array address. |

- [`document\binary\SDL_Swap16`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56197)
- [`document\binary\SDL_Swap32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56209)
- [`document\binary\SDL_Swap64`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56221)
- [`document\binary\SDL_SwapFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41851) — Byte-swap a floating point number.
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1626)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1662)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1674)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1686)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1698)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1734)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1806)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1592)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1618)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1645)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1658)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1710)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1749)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1762)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1825)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1849)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1873)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1885)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1945)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1981)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1993)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5256)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5411)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5423)
- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5512)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5524)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5536)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5548)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5560)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5572)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5584)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5633)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5660)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5711)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5724)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5778)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5791)
- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5841)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5853)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5867)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5881)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5894)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5906)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5918)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6026)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6038)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6050)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6062)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6074)
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6724) — Performs a manual shortening conversion on the raw 64-bit representation of a double.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7031)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7043) — Gets the boolean value of a bool-type tag.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7110)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7183)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7195)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7207) — Gets the signed integer value of an int-type tag.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7243) — Generates a bool tag.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7279) — Generates a signed int tag.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7314) — Generates a double tag from a raw uint64_t.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7326) — Generates a float tag from a raw uint32_t.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7361) — Generates an unsigned int tag.
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7408)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7420)
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7479)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7491) — Gets the unsigned integer value of a uint-type tag.

### Arrays, maps and node traversal

| Arguments | Meaning and use |
| --- | --- |
| `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1193)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1205)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1314)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1614)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1650)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1722)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1830)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1843)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1920)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1933)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1566)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1684)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1801)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1909)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5207)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5220)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5232)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5244)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5268) — Checks that the given node contains a valid UTF-8 string.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5280) — Checks that the given node contains a valid UTF-8 string with no NUL bytes.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5292)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5305) — Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5319) — Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5333) — Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5347) — Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5361) — Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5374)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5386) — Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5399)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5435) — Searches the given string array for a string matching the given node and returns its index.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5449) — Searches the given string array for a string matching the given node, returning its index or count if no strings match.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5463)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5475)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5487) — Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5499) — Places the node's tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5596)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5608)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5620)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5646)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5673)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5685)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5698)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5737)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5750)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5764)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5804)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5817) — Checks that the given node indicates a missing node, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5829) — Checks that the given node is of nil type, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5930)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5942)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5954)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5966)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5978)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5990)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6002) — Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6014)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6086) — Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6983)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6995) — Gets the number of elements in an array tag.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7219) — Generates an array tag.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7291) — Generates a map tag.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7373)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7385) — Gets the number of key-value pairs in a map tag.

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

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `type`, `exttype`, `string`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1229)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1241)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1254)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1269)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1284)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1299)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1638)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1782)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1881)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1893)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1947)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1579)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1631)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1723)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1813)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1861)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1957)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2029)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2044)
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7007)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7019) — Gets the length in bytes of a bin-type tag.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7055) — Gets the length in bytes of a str-, bin- or ext-type tag.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7135)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7148) — Gets the extension type (exttype) of an ext-type tag.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7160) — Gets the length in bytes of an ext-type tag.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7231) — Generates a bin tag.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7255) — Generates an ext tag.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7338) — Generates a str tag.
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7432)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7444) — Gets the length in bytes of a str-type tag.
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7949) — Converts an MPack type to a string.

### Types, tags and empty values

| Arguments | Meaning and use |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `obj`, `value`, `it`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9164) — Check if a UsefulBuf is empty or not.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9176) — Check if a UsefulBufC is empty or not.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9188) — Check if a UsefulBuf is NULLUsefulBuf or not.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9200) — Check if a UsefulBufC is NULLUsefulBufC or not.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9212) — Check if a UsefulBuf is NULLUsefulBuf or empty.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9224) — Check if a UsefulBufC is NULLUsefulBufC or empty.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9236) — Find first byte that is not a particular byte value.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9881) — Returns 1 if buffer given to UsefulOutBuf_Init() was NULL.
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1217)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1710)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1746)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1758)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1770)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1794)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1818)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1857)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1869)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1907)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1962)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1975)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1605)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1671)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1697)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1736)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1775)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1788)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1837)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1897)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1921)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1933)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1969)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2005)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2017)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2766)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2779)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2792)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2806)
- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5194)
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7067) — Compares two tags with an arbitrary fixed ordering.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7080) — Generates a debug string description of the given tag into the given buffer.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7094) — Generates a json-like debug description of the given tag into the given buffer.
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7122) — Compares two tags for equality.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7172)
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7268) — Generates a bool tag with value false.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7303) — Generates a nil tag.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7350) — Generates a bool tag with value true.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7397)
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7456)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7467) — Gets the type of a tag.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7824)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7836)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
