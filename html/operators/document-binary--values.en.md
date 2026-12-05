# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx) |

<a id="purpose-values"></a>
## Types and values

- [`document\binary\SDL_Swap16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6053)
- [`document\binary\SDL_Swap32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6057)
- [`document\binary\SDL_Swap64`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6061)
- [`document\binary\SDL_SwapFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6064) — Byte-swap a floating point number.
- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L481) — Check if a UsefulBuf is empty or not.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L482) — Check if a UsefulBufC is empty or not.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L483) — Check if a UsefulBuf is NULLUsefulBuf or not.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L484) — Check if a UsefulBufC is NULLUsefulBufC or not.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L485) — Check if a UsefulBuf is NULLUsefulBuf or empty.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L486) — Check if a UsefulBufC is NULLUsefulBufC or empty.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L487) — Find first byte that is not a particular byte value.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L538) — Returns 1 if buffer given to UsefulOutBuf_Init() was NULL.
- [`document\binary\cbor_value_advance`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L88)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L89)
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L90)
- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L91)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L92)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L93)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L94)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L95)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L96)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L97)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L120)
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L121)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L122)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L123)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L124)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L125)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L126)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L127)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L128)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L129)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L130)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L131)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L132)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L133)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L134)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L135)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L136)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L137)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L138)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L139)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L140)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L141)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L142)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L143)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L144)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L145)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L146)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L147)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L148)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L149)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/catalog/archives_cmp.lmx#L51)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/catalog/archives_cmp.lmx#L52)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/catalog/archives_cmp.lmx#L53)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/catalog/archives_cmp.lmx#L54)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/catalog/archives_cmp.lmx#L55)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/catalog/archives_cmp.lmx#L56)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/catalog/archives_cmp.lmx#L57)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/catalog/archives_cmp.lmx#L58)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/catalog/archives_cmp.lmx#L59)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/catalog/archives_cmp.lmx#L60)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/catalog/archives_cmp.lmx#L61)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L62)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/catalog/archives_cmp.lmx#L63)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/catalog/archives_cmp.lmx#L64)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/catalog/archives_cmp.lmx#L65)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L66)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/catalog/archives_cmp.lmx#L67)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/catalog/archives_cmp.lmx#L68)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/catalog/archives_cmp.lmx#L69)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/catalog/archives_cmp.lmx#L70)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/catalog/archives_cmp.lmx#L71)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/catalog/archives_cmp.lmx#L72)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/catalog/archives_cmp.lmx#L73)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/catalog/archives_cmp.lmx#L74)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/catalog/archives_cmp.lmx#L75)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/catalog/archives_cmp.lmx#L76)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/catalog/archives_cmp.lmx#L77)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/catalog/archives_cmp.lmx#L78)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/catalog/archives_cmp.lmx#L79)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/catalog/archives_cmp.lmx#L80)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L81)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/catalog/archives_cmp.lmx#L82)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/catalog/archives_cmp.lmx#L83)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/catalog/archives_cmp.lmx#L84)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L85)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/catalog/archives_cmp.lmx#L86)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/catalog/archives_cmp.lmx#L87)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/catalog/archives_cmp.lmx#L88)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/catalog/archives_cmp.lmx#L89)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/catalog/archives_cmp.lmx#L145)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/catalog/archives_cmp.lmx#L146)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/catalog/archives_cmp.lmx#L147)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/catalog/archives_cmp.lmx#L148)
- [`document\binary\mpack_node`](../../docs/core_catalog/catalog/archives_mpack.lmx#L225)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/catalog/archives_mpack.lmx#L226)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/catalog/archives_mpack.lmx#L227)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L228)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L229)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L230)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L231) — Checks that the given node contains a valid UTF-8 string.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L232) — Checks that the given node contains a valid UTF-8 string with no NUL bytes.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/catalog/archives_mpack.lmx#L233)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L234) — Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L235) — Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L236) — Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L237) — Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L238) — Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L239)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L240) — Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/catalog/archives_mpack.lmx#L241)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L242)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/catalog/archives_mpack.lmx#L243)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/catalog/archives_mpack.lmx#L244) — Searches the given string array for a string matching the given node and returns its index.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L245) — Searches the given string array for a string matching the given node, returning its index or count if no strings match.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L246)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/catalog/archives_mpack.lmx#L247)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/catalog/archives_mpack.lmx#L248) — Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L249) — Places the node's tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_node_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L250)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/catalog/archives_mpack.lmx#L251)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L252)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L253)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L254)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L255)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L256)
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/catalog/archives_mpack.lmx#L257)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L258)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L259)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L260)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L261)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L262)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/catalog/archives_mpack.lmx#L263)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L264)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L265)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L266)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L267)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/catalog/archives_mpack.lmx#L268)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L269)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L270)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L271)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L272)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/catalog/archives_mpack.lmx#L273)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/catalog/archives_mpack.lmx#L274) — Checks that the given node indicates a missing node, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L275) — Checks that the given node is of nil type, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_print`](../../docs/core_catalog/catalog/archives_mpack.lmx#L276)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/catalog/archives_mpack.lmx#L277)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L278)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L279)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/catalog/archives_mpack.lmx#L280)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L281)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L282)
- [`document\binary\mpack_node_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L283)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/catalog/archives_mpack.lmx#L284)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L285)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L286)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/catalog/archives_mpack.lmx#L287)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/catalog/archives_mpack.lmx#L288)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/catalog/archives_mpack.lmx#L289) — Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/catalog/archives_mpack.lmx#L290)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L291)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L292)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L293)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L294)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L295)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L296) — Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L352) — Performs a manual shortening conversion on the raw 64-bit representation of a double.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L372)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/catalog/archives_mpack.lmx#L373) — Gets the number of elements in an array tag.
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L374)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/catalog/archives_mpack.lmx#L375) — Gets the length in bytes of a bin-type tag.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L376)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/catalog/archives_mpack.lmx#L377) — Gets the boolean value of a bool-type tag.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L378) — Gets the length in bytes of a str-, bin- or ext-type tag.
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L379) — Compares two tags with an arbitrary fixed ordering.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/catalog/archives_mpack.lmx#L380) — Generates a debug string description of the given tag into the given buffer.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/catalog/archives_mpack.lmx#L381) — Generates a json-like debug description of the given tag into the given buffer.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L382)
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/catalog/archives_mpack.lmx#L383) — Compares two tags for equality.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L384)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/catalog/archives_mpack.lmx#L385) — Gets the extension type (exttype) of an ext-type tag.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/catalog/archives_mpack.lmx#L386) — Gets the length in bytes of an ext-type tag.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/catalog/archives_mpack.lmx#L387)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L388)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L389)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/catalog/archives_mpack.lmx#L390) — Gets the signed integer value of an int-type tag.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L391) — Generates an array tag.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L392) — Generates a bin tag.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L393) — Generates a bool tag.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L394) — Generates an ext tag.
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/catalog/archives_mpack.lmx#L395) — Generates a bool tag with value false.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L396) — Generates a signed int tag.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L397) — Generates a map tag.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L398) — Generates a nil tag.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L399) — Generates a double tag from a raw uint64_t.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L400) — Generates a float tag from a raw uint32_t.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L401) — Generates a str tag.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/catalog/archives_mpack.lmx#L402) — Generates a bool tag with value true.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L403) — Generates an unsigned int tag.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L404)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/catalog/archives_mpack.lmx#L405) — Gets the number of key-value pairs in a map tag.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L406)
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/catalog/archives_mpack.lmx#L407)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/catalog/archives_mpack.lmx#L408)
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L409)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/catalog/archives_mpack.lmx#L410) — Gets the length in bytes of a str-type tag.
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/catalog/archives_mpack.lmx#L411)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/catalog/archives_mpack.lmx#L412) — Gets the type of a tag.
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L413)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/catalog/archives_mpack.lmx#L414) — Gets the unsigned integer value of a uint-type tag.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/catalog/archives_mpack.lmx#L440)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/catalog/archives_mpack.lmx#L441)
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/catalog/archives_mpack.lmx#L452) — Converts an MPack type to a string.

<a id="example-capi_16462462601c975c"></a>
### Example: `document\binary\mpack_tag_array_count`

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

[Example and result check](../../docs/core_catalog/bindings/archives_mpack.help.lmx)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
