# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-read"></a>
## Decoding and reading

Decoding advances through input bytes and checks the expected type. MPack expect variants can also check bounds or an exact value; QCBOR can enter a container and select a map field by label.

### Containers and map fields

- `document\binary\QCBORDecode_EnterArray` — Enter an array for decoding in bounded mode.
- `document\binary\QCBORDecode_EnterArrayFromMapN`
- `document\binary\QCBORDecode_EnterArrayFromMapSZ`
- `document\binary\QCBORDecode_EnterBstrWrapped` — Decode some byte-string wrapped CBOR.
- `document\binary\QCBORDecode_EnterBstrWrappedFromMapN`
- `document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`
- `document\binary\QCBORDecode_EnterMap` — Enter a map for decoding and searching.
- `document\binary\QCBORDecode_EnterMapFromMapN`
- `document\binary\QCBORDecode_EnterMapFromMapSZ`
- `document\binary\QCBORDecode_ExitArray` — Exit an array that has been enetered.
- `document\binary\QCBORDecode_ExitBstrWrapped` — Exit some bstr-wrapped CBOR has been enetered.
- `document\binary\QCBORDecode_ExitMap` — Exit a map that has been enetered.
- `document\binary\QCBORDecode_GetArrayFromMapN`
- `document\binary\QCBORDecode_GetArrayFromMapSZ`
- `document\binary\QCBORDecode_GetB64InMapN`
- `document\binary\QCBORDecode_GetB64InMapSZ`
- `document\binary\QCBORDecode_GetB64URLInMapN`
- `document\binary\QCBORDecode_GetB64URLInMapSZ`
- `document\binary\QCBORDecode_GetBigFloatBigInMapN`
- `document\binary\QCBORDecode_GetBigFloatBigInMapSZ`
- `document\binary\QCBORDecode_GetBigFloatInMapN`
- `document\binary\QCBORDecode_GetBigFloatInMapSZ`
- `document\binary\QCBORDecode_GetBignumInMapN`
- `document\binary\QCBORDecode_GetBignumInMapSZ`
- `document\binary\QCBORDecode_GetBinaryUUIDInMapN`
- `document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`
- `document\binary\QCBORDecode_GetBoolInMapN`
- `document\binary\QCBORDecode_GetBoolInMapSZ`
- `document\binary\QCBORDecode_GetByteStringInMapN`
- `document\binary\QCBORDecode_GetByteStringInMapSZ`
- `document\binary\QCBORDecode_GetDateStringInMapN`
- `document\binary\QCBORDecode_GetDateStringInMapSZ`
- `document\binary\QCBORDecode_GetDaysStringInMapN`
- `document\binary\QCBORDecode_GetDaysStringInMapSZ`
- `document\binary\QCBORDecode_GetDecimalFractionBigInMapN`
- `document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`
- `document\binary\QCBORDecode_GetDecimalFractionInMapN`
- `document\binary\QCBORDecode_GetDecimalFractionInMapSZ`
- `document\binary\QCBORDecode_GetDoubleConvertAllInMapN`
- `document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`
- `document\binary\QCBORDecode_GetDoubleConvertInMapN`
- `document\binary\QCBORDecode_GetDoubleConvertInMapSZ`
- `document\binary\QCBORDecode_GetDoubleInMapN`
- `document\binary\QCBORDecode_GetDoubleInMapSZ`
- `document\binary\QCBORDecode_GetEpochDateInMapN`
- `document\binary\QCBORDecode_GetEpochDateInMapSZ`
- `document\binary\QCBORDecode_GetEpochDaysInMapN`
- `document\binary\QCBORDecode_GetEpochDaysInMapSZ`
- `document\binary\QCBORDecode_GetInt64ConvertAllInMapN`
- `document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`
- `document\binary\QCBORDecode_GetInt64ConvertInMapN`
- `document\binary\QCBORDecode_GetInt64ConvertInMapSZ`
- `document\binary\QCBORDecode_GetInt64InMapN`
- `document\binary\QCBORDecode_GetInt64InMapSZ`
- `document\binary\QCBORDecode_GetItemInMapN` — Get an item in map by label and type.
- `document\binary\QCBORDecode_GetItemInMapSZ`
- `document\binary\QCBORDecode_GetItemsInMap` — Get multiple labeled items from a CBOR map efficiently.
- `document\binary\QCBORDecode_GetItemsInMapWithCallback` — Get a group of labeled items all at once from a map with a callback.
- `document\binary\QCBORDecode_GetMIMEMessageInMapN`
- `document\binary\QCBORDecode_GetMIMEMessageInMapSZ`
- `document\binary\QCBORDecode_GetMapFromMapN`
- `document\binary\QCBORDecode_GetMapFromMapSZ`
- `document\binary\QCBORDecode_GetNullInMapN`
- `document\binary\QCBORDecode_GetNullInMapSZ`
- `document\binary\QCBORDecode_GetRegexInMapN`
- `document\binary\QCBORDecode_GetRegexInMapSZ`
- `document\binary\QCBORDecode_GetSimpleInMapN`
- `document\binary\QCBORDecode_GetSimpleInMapSZ`
- `document\binary\QCBORDecode_GetTextStringInMapN`
- `document\binary\QCBORDecode_GetTextStringInMapSZ`
- `document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`
- `document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`
- `document\binary\QCBORDecode_GetUInt64ConvertInMapN`
- `document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`
- `document\binary\QCBORDecode_GetUInt64InMapN`
- `document\binary\QCBORDecode_GetUInt64InMapSZ`
- `document\binary\QCBORDecode_GetURIInMapN`
- `document\binary\QCBORDecode_GetURIInMapSZ`
- `document\binary\QCBORDecode_GetUndefinedInMapN`
- `document\binary\QCBORDecode_GetUndefinedInMapSZ`
- `document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`
- `document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`
- `document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`
- `document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`
- `document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`
- `document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`
- `document\binary\QCBORDecode_Private_GetTaggedStringInMapN`
- `document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`
- `document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`
- `document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`
- `document\binary\cmp_read_array`
- `document\binary\cmp_read_map`
- `document\binary\mpack_expect_array` — Reads the start of an array, returning its element count.
- `document\binary\mpack_expect_array_alloc_impl`
- `document\binary\mpack_expect_array_match` — Reads the start of an array of the exact size given.
- `document\binary\mpack_expect_array_max` — Reads the start of an array with a number of elements at most max_count, returning its element count.
- `document\binary\mpack_expect_array_max_or_nil` — Read nil or the start of an array of at most max_count elements; return whether an array was read and place its element count in count.
- `document\binary\mpack_expect_array_or_nil` — Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.
- `document\binary\mpack_expect_array_range` — Reads the start of an array with a number of elements in the given range, returning its element count.

### Numbers and booleans

- `document\binary\QCBORDecode_GetBigFloat` — Decode the next item as a big float.
- `document\binary\QCBORDecode_GetBigFloatBig` — Decode the next item as a big float with a big number mantissa.
- `document\binary\QCBORDecode_GetBignum` — Decode the next item as a big number.
- `document\binary\QCBORDecode_GetBool` — Decode the next item as a Boolean.
- `document\binary\QCBORDecode_GetDecimalFraction` — Decode the next item as a decimal fraction.
- `document\binary\QCBORDecode_GetDecimalFractionBig` — Decode the next item as a decimal fraction with a big number mantissa.
- `document\binary\QCBORDecode_GetDouble` — Decode next item into a double floating-point value.
- `document\binary\QCBORDecode_GetDoubleConvert` — Decode next item into a double floating-point with basic conversion.
- `document\binary\QCBORDecode_GetDoubleConvertAll` — Decode next item as a double floating-point value with conversion.
- `document\binary\QCBORDecode_GetInt64` — Decode next item into a signed 64-bit integer.
- `document\binary\QCBORDecode_GetInt64Convert` — Decode next item into a signed 64-bit integer with basic conversions.
- `document\binary\QCBORDecode_GetInt64ConvertAll` — Decode next item into a signed 64-bit integer with conversions.
- `document\binary\QCBORDecode_GetUInt64` — Decode next item into an unsigned 64-bit integer.
- `document\binary\QCBORDecode_GetUInt64Convert` — Decode next item as an unsigned 64-bit integer with basic conversions.
- `document\binary\QCBORDecode_GetUInt64ConvertAll` — Decode next item into an unsigned 64-bit integer with conversions
- `document\binary\QCBORDecode_Private_GetDoubleConvert`
- `document\binary\QCBORDecode_Private_GetInt64Convert`
- `document\binary\QCBORDecode_Private_GetUInt64Convert`
- `document\binary\QCBOR_Int64ToInt16`
- `document\binary\QCBOR_Int64ToInt32` — Convert int64_t to smaller integers safely.
- `document\binary\QCBOR_Int64ToInt8`
- `document\binary\QCBOR_Int64ToUInt16`
- `document\binary\QCBOR_Int64ToUInt32`
- `document\binary\QCBOR_Int64ToUInt64`
- `document\binary\QCBOR_Int64ToUInt8`
- `document\binary\UsefulInputBuf_GetDouble` — Get a double out of the input buffer.
- `document\binary\UsefulInputBuf_GetFloat` — Get a float out of the input buffer.
- `document\binary\UsefulInputBuf_GetUint16` — Get a uint16_t out of the input buffer.
- `document\binary\UsefulInputBuf_GetUint32` — Get a uint32_t out of the input buffer.
- `document\binary\UsefulInputBuf_GetUint64` — Get a uint64_t out of the input buffer.
- `document\binary\cbor_value_get_boolean`
- `document\binary\cbor_value_get_double`
- `document\binary\cbor_value_get_float`
- `document\binary\cbor_value_get_half_float`
- `document\binary\cbor_value_get_half_float_as_float`
- `document\binary\cbor_value_get_int`
- `document\binary\cbor_value_get_int64`
- `document\binary\cbor_value_get_int64_checked`
- `document\binary\cbor_value_get_int_checked`
- `document\binary\cbor_value_get_raw_integer`
- `document\binary\cbor_value_get_uint64`
- `document\binary\cmp_read_bool`
- `document\binary\cmp_read_bool_as_u8`
- `document\binary\cmp_read_decimal`
- `document\binary\cmp_read_double`
- `document\binary\cmp_read_float`
- `document\binary\cmp_read_int`
- `document\binary\cmp_read_integer`
- `document\binary\cmp_read_s16`
- `document\binary\cmp_read_s32`
- `document\binary\cmp_read_s64`
- `document\binary\cmp_read_s8`
- `document\binary\cmp_read_u16`
- `document\binary\cmp_read_u32`
- `document\binary\cmp_read_u64`
- `document\binary\cmp_read_u8`
- `document\binary\cmp_read_uint`
- `document\binary\cmp_read_uinteger`
- `document\binary\mpack_expect_bool`
- `document\binary\mpack_expect_double` — Reads a number, returning the value as a double.
- `document\binary\mpack_expect_double_range` — Reads a number, ensuring that it falls within the given range and returning the value as a double.
- `document\binary\mpack_expect_double_strict`
- `document\binary\mpack_expect_float` — Reads a number, returning the value as a float.
- `document\binary\mpack_expect_float_range` — Reads a number, ensuring that it falls within the given range and returning the value as a float.
- `document\binary\mpack_expect_float_strict`

### Strings, bytes and special values

- `document\binary\QCBORDecode_GetBinaryUUID` — Decode the next item as a UUID.
- `document\binary\QCBORDecode_GetByteString` — Decode the next item as a byte string
- `document\binary\QCBORDecode_GetDateString` — Decode the next item as a date string.
- `document\binary\QCBORDecode_GetDaysString` — Decode the next item as a date-only string.
- `document\binary\QCBORDecode_GetEpochDate` — Decode the next item as an epoch date.
- `document\binary\QCBORDecode_GetEpochDays` — Decode the next item as an days-count epoch date.
- `document\binary\QCBORDecode_GetMIMEMessage` — Decode the next item as a MIME message.
- `document\binary\QCBORDecode_GetNext` — Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.
- `document\binary\QCBORDecode_GetNextWithTags`
- `document\binary\QCBORDecode_GetNthTag` — Returns the tag numbers for an item.
- `document\binary\QCBORDecode_GetNthTagOfLast` — Returns the tag numbers for last-decoded item.
- `document\binary\QCBORDecode_GetNull` — Decode the next item as a null.
- `document\binary\QCBORDecode_GetSimple` — Decode the next item as a CBOR simple value.
- `document\binary\QCBORDecode_GetTextString` — Decode the next item as a text string.
- `document\binary\QCBORDecode_GetURI` — Decode the next item as a URI.
- `document\binary\QCBORDecode_GetUndefined` — Decode the next item as a CBOR "undefined" item.
- `document\binary\QCBORDecode_IsTagged`
- `document\binary\QCBORDecode_PeekNext` — Get the next data item without consuming it without use of internal error state.
- `document\binary\QCBORDecode_Private_GetMIME`
- `document\binary\QCBORDecode_Private_GetTaggedString`
- `document\binary\QCBORDecode_SetCallerConfiguredTagList`
- `document\binary\QCBORDecode_VGetNext`
- `document\binary\QCBORDecode_VGetNextConsume` — Get the next item, fully consuming it if it is a map or array.
- `document\binary\QCBORDecode_VPeekNext` — Get the next data item without consuming it.
- `document\binary\UsefulInputBuf_GetByte` — Get a byte out of the input buffer.
- `document\binary\UsefulInputBuf_GetBytes` — Get pointer to bytes out of the input buffer.
- `document\binary\apr_base64_decode_binary` — Decode Base64 into binary data.
- `document\binary\cbor_value_get_byte_string_chunk`
- `document\binary\cbor_value_get_next_byte`
- `document\binary\cbor_value_get_simple_type`
- `document\binary\cbor_value_get_string_chunk_size`
- `document\binary\cbor_value_get_string_length`
- `document\binary\cbor_value_get_tag`
- `document\binary\cbor_value_get_text_string_chunk`
- `document\binary\cmp_read_bin`
- `document\binary\cmp_read_bin_size`
- `document\binary\cmp_read_ext`
- `document\binary\cmp_read_ext16`
- `document\binary\cmp_read_ext16_marker`
- `document\binary\cmp_read_ext32`
- `document\binary\cmp_read_ext32_marker`
- `document\binary\cmp_read_ext8`
- `document\binary\cmp_read_ext8_marker`
- `document\binary\cmp_read_ext_marker`
- `document\binary\cmp_read_fixext1`
- `document\binary\cmp_read_fixext16`
- `document\binary\cmp_read_fixext16_marker`
- `document\binary\cmp_read_fixext1_marker`
- `document\binary\cmp_read_fixext2`
- `document\binary\cmp_read_fixext2_marker`
- `document\binary\cmp_read_fixext4`
- `document\binary\cmp_read_fixext4_marker`
- `document\binary\cmp_read_fixext8`
- `document\binary\cmp_read_fixext8_marker`
- `document\binary\cmp_read_nil`
- `document\binary\cmp_read_str`
- `document\binary\cmp_read_str_size`
- `document\binary\mpack_done_bin` — Finishes reading a binary data blob.
- `document\binary\mpack_done_ext` — Finishes reading an extended type binary data blob.
- `document\binary\mpack_done_str` — Finishes reading a string.
- `document\binary\mpack_expect_bin` — Reads the start of a binary blob, returning its size in bytes.
- `document\binary\mpack_expect_bin_alloc` — Reads a binary blob with the given total maximum size, allocating storage for it.
- `document\binary\mpack_expect_bin_buf` — Reads a binary blob into the given buffer, returning its size in bytes.
- `document\binary\mpack_expect_bin_max` — Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.
- `document\binary\mpack_expect_bin_size` — Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.
- `document\binary\mpack_expect_bin_size_buf` — Reads a binary blob with the exact given size into the given buffer.
- `document\binary\mpack_expect_cstr` — Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.
- `document\binary\mpack_expect_cstr_alloc` — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end.
- `document\binary\mpack_expect_cstr_match` — Reads a string, ensuring it exactly matches the given null-terminated string.
- `document\binary\mpack_expect_ext` — Reads the start of an extension blob, returning its size in bytes and placing the type into type.
- `document\binary\mpack_expect_ext_alloc` — Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into type.
- `document\binary\mpack_expect_ext_buf` — Reads an extension blob into the given buffer, returning its size in bytes and placing the type into type.
- `document\binary\mpack_expect_ext_max` — Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into type.
- `document\binary\mpack_expect_ext_size` — Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into type.

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Example: `document\binary\QCBORDecode_GetNthTag`

Decode CBOR bytes D9 03 E8 01 and recover tag number 1000 from the integer item 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_qcbor\capi_d5ae757195ca7bc1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_pCtx` | A live QCBORDecodeContext initialized for normal decoding over bytes 0xd9,0x03,0xe8,0x01, after one successful QCBORDecode_GetNext. |
| `arg_pItem` | The successfully decoded QCBORItem carrying integer value 1 and its unprocessed tag. |
| `arg_uIndex` | `0` — Index of the innermost retained tag. |

Conditions of this example:

- Tag support must be enabled; do not compile this test with QCBOR_DISABLE_TAGS.
- Keep the decode context and decoded item paired; large tag values can be mapped through context-owned state.
- The fixture owns the context, item and encoded bytes. Finish decoding and release any configured string allocator after the assertion.

The example check expects: `1000`.

[LMX example](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L70)

### State, buffers and completion

- `document\binary\QCBORDecode_EndCheck` — Tell whether cursor is at end of the input.
- `document\binary\QCBORDecode_GetAndResetError` — Get and reset the decoding error.
- `document\binary\QCBORDecode_GetArray` — Get the encoded bytes that make up an array.
- `document\binary\QCBORDecode_GetB64` — Decode the next item as base64 encoded text.
- `document\binary\QCBORDecode_GetB64URL` — Decode the next item as base64URL encoded text.
- `document\binary\QCBORDecode_GetError` — Get the decoding error.
- `document\binary\QCBORDecode_GetMap` — Get the bytes that make up a map.
- `document\binary\QCBORDecode_GetRegex` — Decode the next item as a regular expression.
- `document\binary\QCBORDecode_Init` — Initialize the CBOR decoder context.
- `document\binary\QCBORDecode_IsNotWellFormedError` — Whether an error indicates non-well-formed CBOR.
- `document\binary\QCBORDecode_IsUnrecoverableError` — Whether a decoding error is recoverable.
- `document\binary\QCBORDecode_Private_GetArrayOrMap`
- `document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`
- `document\binary\QCBORDecode_RetrieveUndecodedInput` — Retrieve the undecoded input buffer.
- `document\binary\QCBORDecode_Rewind` — Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.
- `document\binary\QCBORDecode_SetError` — Manually set error condition, or set user-defined error.
- `document\binary\QCBORDecode_SetMemPool` — Set up the MemPool string allocator for indefinite-length strings.
- `document\binary\QCBORDecode_SetUpAllocator` — Sets up a custom string allocator for indefinite-length strings
- `document\binary\QCBORDecode_Tell` — Get the current traversal cursort offset in the input CBOR.
- `document\binary\UsefulInputBuf_GetBufferLength` — Gets the input buffer length.
- `document\binary\UsefulInputBuf_GetError` — Get the error status.
- `document\binary\UsefulInputBuf_GetUsefulBuf` — Get UsefulBuf out of the input buffer.
- `document\binary\UsefulInputBuf_RetrieveUndecodedInput` — Retrieve the undecoded input buffer.
- `document\binary\UsefulOutBuf_GetEndPosition` — Returns position of end of data in the UsefulOutBuf.
- `document\binary\UsefulOutBuf_GetError` — Returns the current error status.
- `document\binary\UsefulOutBuf_GetOutPlace` — Returns pointer and length of the output buffer not yet used.
- `document\binary\apr_base64_decode` — Decode a string to plain text
- `document\binary\apr_base64_decode_len` — Determine the maximum buffer length required to decode the plain text string given the encoded string.
- `document\binary\cbor_parser_init_reader`
- `document\binary\cbor_value_get_array_length`
- `document\binary\cbor_value_get_map_length`
- `document\binary\cbor_value_get_type`
- `document\binary\cmp_read_char`
- `document\binary\cmp_read_long`
- `document\binary\cmp_read_nfix`
- `document\binary\cmp_read_object`
- `document\binary\cmp_read_pfix`
- `document\binary\cmp_read_sfix`
- `document\binary\cmp_read_short`
- `document\binary\cmp_read_uchar`
- `document\binary\cmp_read_ufix`
- `document\binary\cmp_read_ulong`
- `document\binary\cmp_read_ushort`
- `document\binary\mpack_discard` — Reads and discards the next object.
- `document\binary\mpack_done_array` — Finishes reading an array.
- `document\binary\mpack_done_map` — Finishes reading a map.
- `document\binary\mpack_done_type` — Finishes reading the given type.
- `document\binary\mpack_expect_enum` — Expects a string matching one of the strings in the given array, returning its array index.
- `document\binary\mpack_expect_enum_optional` — Expects a string matching one of the strings in the given array returning its array index, or count if no strings match.
- `document\binary\mpack_expect_false` — Reads a boolean, raising mpack_error_type if its value is not false.
- `document\binary\mpack_expect_i16` — Reads a 16-bit signed integer.
- `document\binary\mpack_expect_i16_max` — Reads a 16-bit signed integer, ensuring that it is at least zero and at most max_value.
- `document\binary\mpack_expect_i16_range` — Reads a 16-bit signed integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_i32` — Reads a 32-bit signed integer.
- `document\binary\mpack_expect_i32_max` — Reads a 32-bit signed integer, ensuring that it is at least zero and at most max_value.
- `document\binary\mpack_expect_i32_range` — Reads a 32-bit signed integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_i64` — Reads a 64-bit signed integer.
- `document\binary\mpack_expect_i64_max` — Reads a 64-bit signed integer, ensuring that it is at least zero and at most max_value.
- `document\binary\mpack_expect_i64_range` — Reads a 64-bit signed integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_i8` — Reads an 8-bit signed integer.
- `document\binary\mpack_expect_i8_max` — Reads an 8-bit signed integer, ensuring that it is at least zero and at most max_value.
- `document\binary\mpack_expect_i8_range` — Reads an 8-bit signed integer, ensuring that it falls within the given range.
- `document\binary\QCBORDecode_Finish` — Check that a decode completed successfully.
- `document\binary\QCBORDecode_PartialFinish` — Return number of bytes consumed so far.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
