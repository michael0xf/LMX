# Encoding and writing — 1

Encoding and writing — the Apache APR, Apache APR-util, CMP, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | Read and write MessagePack through caller-supplied I/O callbacks. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Converting binary data to Base64 and other text representations. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-write"></a>
## Encoding and writing

An encoder writes values and container boundaries in sequence. Close each array or map, then finish encoding and obtain the actual output byte range.

### Containers and map fields

- `document\binary\QCBOREncode_AddB64TextToMap`
- `document\binary\QCBOREncode_AddB64TextToMapN`
- `document\binary\QCBOREncode_AddB64URLTextToMap`
- `document\binary\QCBOREncode_AddB64URLTextToMapN`
- `document\binary\QCBOREncode_AddBigFloatBigNumToMap`
- `document\binary\QCBOREncode_AddBigFloatBigNumToMapN`
- `document\binary\QCBOREncode_AddBigFloatToMap`
- `document\binary\QCBOREncode_AddBigFloatToMapN`
- `document\binary\QCBOREncode_AddBinaryUUIDToMap`
- `document\binary\QCBOREncode_AddBinaryUUIDToMapN`
- `document\binary\QCBOREncode_AddBoolToMap`
- `document\binary\QCBOREncode_AddBoolToMapN`
- `document\binary\QCBOREncode_AddBoolToMapSZ`
- `document\binary\QCBOREncode_AddBytesLenOnlyToMap`
- `document\binary\QCBOREncode_AddBytesLenOnlyToMapN`
- `document\binary\QCBOREncode_AddBytesToMap`
- `document\binary\QCBOREncode_AddBytesToMapN`
- `document\binary\QCBOREncode_AddBytesToMapSZ`
- `document\binary\QCBOREncode_AddDateEpochToMap`
- `document\binary\QCBOREncode_AddDateEpochToMapN`
- `document\binary\QCBOREncode_AddDateStringToMap`
- `document\binary\QCBOREncode_AddDateStringToMapN`
- `document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`
- `document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`
- `document\binary\QCBOREncode_AddDecimalFractionToMap`
- `document\binary\QCBOREncode_AddDecimalFractionToMapN`
- `document\binary\QCBOREncode_AddDoubleNoPreferredToMap`
- `document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`
- `document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`
- `document\binary\QCBOREncode_AddDoubleToMap`
- `document\binary\QCBOREncode_AddDoubleToMapN`
- `document\binary\QCBOREncode_AddDoubleToMapSZ`
- `document\binary\QCBOREncode_AddEncodedToMap`
- `document\binary\QCBOREncode_AddEncodedToMapN`
- `document\binary\QCBOREncode_AddEncodedToMapSZ`
- `document\binary\QCBOREncode_AddFloatNoPreferredToMap`
- `document\binary\QCBOREncode_AddFloatNoPreferredToMapN`
- `document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`
- `document\binary\QCBOREncode_AddFloatToMap`
- `document\binary\QCBOREncode_AddFloatToMapN`
- `document\binary\QCBOREncode_AddFloatToMapSZ`
- `document\binary\QCBOREncode_AddInt64ToMap`
- `document\binary\QCBOREncode_AddInt64ToMapN`
- `document\binary\QCBOREncode_AddInt64ToMapSZ`
- `document\binary\QCBOREncode_AddMIMEDataToMap`
- `document\binary\QCBOREncode_AddMIMEDataToMapN`
- `document\binary\QCBOREncode_AddNULLToMap`
- `document\binary\QCBOREncode_AddNULLToMapN`
- `document\binary\QCBOREncode_AddNULLToMapSZ`
- `document\binary\QCBOREncode_AddNegativeBignumToMap`
- `document\binary\QCBOREncode_AddNegativeBignumToMapN`
- `document\binary\QCBOREncode_AddPositiveBignumToMap`
- `document\binary\QCBOREncode_AddPositiveBignumToMapN`
- `document\binary\QCBOREncode_AddRegexToMap`
- `document\binary\QCBOREncode_AddRegexToMapN`
- `document\binary\QCBOREncode_AddSZStringToMap`
- `document\binary\QCBOREncode_AddSZStringToMapN`
- `document\binary\QCBOREncode_AddSZStringToMapSZ`
- `document\binary\QCBOREncode_AddSimpleToMap`
- `document\binary\QCBOREncode_AddSimpleToMapN`
- `document\binary\QCBOREncode_AddSimpleToMapSZ`
- `document\binary\QCBOREncode_AddTB64TextToMapN`
- `document\binary\QCBOREncode_AddTB64TextToMapSZ`
- `document\binary\QCBOREncode_AddTB64URLTextToMapN`
- `document\binary\QCBOREncode_AddTB64URLTextToMapSZ`
- `document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`
- `document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`
- `document\binary\QCBOREncode_AddTBigFloatToMapN`
- `document\binary\QCBOREncode_AddTBigFloatToMapSZ`
- `document\binary\QCBOREncode_AddTBinaryUUIDToMapN`
- `document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`
- `document\binary\QCBOREncode_AddTDateEpochToMapN`
- `document\binary\QCBOREncode_AddTDateEpochToMapSZ`
- `document\binary\QCBOREncode_AddTDateStringToMapN`
- `document\binary\QCBOREncode_AddTDateStringToMapSZ`
- `document\binary\QCBOREncode_AddTDaysEpochToMapN`
- `document\binary\QCBOREncode_AddTDaysEpochToMapSZ`
- `document\binary\QCBOREncode_AddTDaysStringToMapN`
- `document\binary\QCBOREncode_AddTDaysStringToMapSZ`
- `document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`
- `document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`
- `document\binary\QCBOREncode_AddTDecimalFractionToMapN`
- `document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`
- `document\binary\QCBOREncode_AddTMIMEDataToMapN`
- `document\binary\QCBOREncode_AddTMIMEDataToMapSZ`
- `document\binary\QCBOREncode_AddTNegativeBignumToMapN`
- `document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`
- `document\binary\QCBOREncode_AddTPositiveBignumToMapN`
- `document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`
- `document\binary\QCBOREncode_AddTRegexToMapN`
- `document\binary\QCBOREncode_AddTRegexToMapSZ`
- `document\binary\QCBOREncode_AddTURIToMapN`
- `document\binary\QCBOREncode_AddTURIToMapSZ`
- `document\binary\QCBOREncode_AddTextToMap`
- `document\binary\QCBOREncode_AddTextToMapN`
- `document\binary\QCBOREncode_AddTextToMapSZ`
- `document\binary\QCBOREncode_AddUInt64ToMap`
- `document\binary\QCBOREncode_AddUInt64ToMapN`
- `document\binary\QCBOREncode_AddUInt64ToMapSZ`
- `document\binary\QCBOREncode_AddURIToMap`
- `document\binary\QCBOREncode_AddURIToMapN`
- `document\binary\QCBOREncode_AddUndefToMap`
- `document\binary\QCBOREncode_AddUndefToMapN`
- `document\binary\QCBOREncode_AddUndefToMapSZ`
- `document\binary\QCBOREncode_BstrWrapInMap`
- `document\binary\QCBOREncode_BstrWrapInMapN`
- `document\binary\QCBOREncode_BstrWrapInMapSZ`
- `document\binary\QCBOREncode_CloseArray` — Close an open array.
- `document\binary\QCBOREncode_CloseArrayIndefiniteLength` — Close an open indefinite length array.
- `document\binary\QCBOREncode_CloseBstrWrap`
- `document\binary\QCBOREncode_CloseBstrWrap2` — Close a wrapping bstr.
- `document\binary\QCBOREncode_CloseBytes` — Close out a byte string written directly to encoded output.
- `document\binary\QCBOREncode_CloseMap` — Close an open map.
- `document\binary\QCBOREncode_CloseMapIndefiniteLength` — Close an open indefinite length map.
- `document\binary\QCBOREncode_OpenArray` — Indicates that the next items added are in an array.
- `document\binary\QCBOREncode_OpenArrayInMap`
- `document\binary\QCBOREncode_OpenArrayInMapN`
- `document\binary\QCBOREncode_OpenArrayInMapSZ`
- `document\binary\QCBOREncode_OpenArrayIndefiniteLength` — Indicates that the next items added are in an indefinite length array.
- `document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`
- `document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`
- `document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`
- `document\binary\QCBOREncode_OpenBytes` — Set up to write a byte string value directly to encoded output.
- `document\binary\QCBOREncode_OpenBytesInMapN`
- `document\binary\QCBOREncode_OpenBytesInMapSZ`
- `document\binary\QCBOREncode_OpenMap` — Indicates that the next items added are in a map.
- `document\binary\QCBOREncode_OpenMapInMap`
- `document\binary\QCBOREncode_OpenMapInMapN`
- `document\binary\QCBOREncode_OpenMapInMapSZ`
- `document\binary\QCBOREncode_OpenMapIndefiniteLength` — Indicates that the next items added are in an indefinite length map.
- `document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`
- `document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`
- `document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`
- `document\binary\QCBOREncode_Private_CloseMapOrArray`
- `document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`
- `document\binary\QCBOREncode_Private_OpenMapOrArray`
- `document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`
- `document\binary\cbor_encoder_close_container`
- `document\binary\cbor_encoder_close_container_checked`
- `document\binary\cmp_write_array`
- `document\binary\cmp_write_array16`
- `document\binary\cmp_write_array32`

### Numbers and booleans

- `document\binary\QCBOREncode_AddBigFloat`
- `document\binary\QCBOREncode_AddBigFloatBigNum`
- `document\binary\QCBOREncode_AddBool` — Add a standard Boolean.
- `document\binary\QCBOREncode_AddDecimalFraction`
- `document\binary\QCBOREncode_AddDecimalFractionBigNum`
- `document\binary\QCBOREncode_AddDouble` — Add a double-precision floating-point number to the encoded output.
- `document\binary\QCBOREncode_AddDoubleNoPreferred` — Add a double-precision floating-point number without preferred encoding.
- `document\binary\QCBOREncode_AddFloat` — Add a single-precision floating-point number to the encoded output.
- `document\binary\QCBOREncode_AddFloatNoPreferred` — Add a single-precision floating-point number without preferred encoding.
- `document\binary\QCBOREncode_AddInt64` — Add a signed 64-bit integer to the encoded output.
- `document\binary\QCBOREncode_AddNegativeBignum`
- `document\binary\QCBOREncode_AddPositiveBignum`
- `document\binary\QCBOREncode_AddTBigFloat` — Add a big floating-point number to the encoded output.
- `document\binary\QCBOREncode_AddTBigFloatBigNum` — Add a big floating-point number with a big number mantissa to the encoded output.
- `document\binary\QCBOREncode_AddTDecimalFraction` — Add a decimal fraction to the encoded output.
- `document\binary\QCBOREncode_AddTDecimalFractionBigNum` — Add a decimal fraction with a big number mantissa to the encoded output.
- `document\binary\QCBOREncode_AddTNegativeBignum` — Add a negative big number to the encoded output.
- `document\binary\QCBOREncode_AddTPositiveBignum` — Add a positive big number to the encoded output.
- `document\binary\QCBOREncode_AddUInt64` — Add an unsigned 64-bit integer to the encoded output.
- `document\binary\QCBOREncode_Private_AddPreferredDouble`
- `document\binary\QCBOREncode_Private_AddPreferredFloat`
- `document\binary\UsefulOutBuf_AppendDouble` — Append a double to the UsefulOutBuf
- `document\binary\UsefulOutBuf_AppendFloat` — Append a float to the UsefulOutBuf
- `document\binary\UsefulOutBuf_AppendUint16` — Append an integer to the UsefulOutBuf
- `document\binary\UsefulOutBuf_AppendUint32` — Append an integer to the UsefulOutBuf
- `document\binary\UsefulOutBuf_AppendUint64` — Append an integer to the UsefulOutBuf
- `document\binary\UsefulOutBuf_InsertDouble` — Insert a double into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertFloat` — Insert a float into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUint16` — Insert a 16-bit integer into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUint32` — Insert a 32-bit integer into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUint64` — Insert a 64-bit integer into the UsefulOutBuf.
- `document\binary\cbor_encode_boolean`
- `document\binary\cbor_encode_double`
- `document\binary\cbor_encode_float`
- `document\binary\cbor_encode_float_as_half_float`
- `document\binary\cbor_encode_floating_point`
- `document\binary\cbor_encode_half_float`
- `document\binary\cbor_encode_int`
- `document\binary\cbor_encode_negative_int`
- `document\binary\cbor_encode_uint`
- `document\binary\cmp_write_bool`
- `document\binary\cmp_write_decimal`
- `document\binary\cmp_write_double`

### Strings, bytes and special values

- `document\binary\QCBOREncode_AddB64Text`
- `document\binary\QCBOREncode_AddB64URLText`
- `document\binary\QCBOREncode_AddBinaryUUID`
- `document\binary\QCBOREncode_AddBytes` — Add a byte string to the encoded output.
- `document\binary\QCBOREncode_AddBytesLenOnly`
- `document\binary\QCBOREncode_AddDateEpoch`
- `document\binary\QCBOREncode_AddDateString`
- `document\binary\QCBOREncode_AddMIMEData`
- `document\binary\QCBOREncode_AddNULL` — Add a NULL to the encoded output.
- `document\binary\QCBOREncode_AddSZString` — Add a UTF-8 text string to the encoded output.
- `document\binary\QCBOREncode_AddSimple` — Add a simple value.
- `document\binary\QCBOREncode_AddTB64Text` — Add Base64-encoded text to encoded output.
- `document\binary\QCBOREncode_AddTB64URLText` — Add base64url encoded data to encoded output.
- `document\binary\QCBOREncode_AddTBinaryUUID` — Add a binary UUID to the encoded output.
- `document\binary\QCBOREncode_AddTDateEpoch` — Add an epoch-based date.
- `document\binary\QCBOREncode_AddTDateString` — Add an RFC 3339 date string
- `document\binary\QCBOREncode_AddTDaysEpoch` — Add an epoch-based day-count date.
- `document\binary\QCBOREncode_AddTDaysString` — Add a date-only string.
- `document\binary\QCBOREncode_AddTMIMEData` — MIME encoded data to the encoded output.
- `document\binary\QCBOREncode_AddTURI` — Add a text URI to the encoded output.
- `document\binary\QCBOREncode_AddTag` — Add a tag number.
- `document\binary\QCBOREncode_AddText` — Add a UTF-8 text string to the encoded output.
- `document\binary\QCBOREncode_AddURI`
- `document\binary\QCBOREncode_BstrWrap` — Indicate start of encoded CBOR to be wrapped in a bstr.
- `document\binary\QCBOREncode_CancelBstrWrap` — Cancel byte string wrapping.
- `document\binary\QCBOREncode_IsBufferNULL` — Indicate whether the output storage buffer is NULL.
- `document\binary\QCBOREncode_SubString` — Get a substring of encoded CBOR for cryptographic hash
- `document\binary\UsefulOutBuf_AppendByte` — Append a byte to the UsefulOutBuf
- `document\binary\UsefulOutBuf_AppendString` — Append a NULL-terminated string to the UsefulOutBuf
- `document\binary\UsefulOutBuf_InsertByte` — Insert a byte into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertString` — Insert a NULL-terminated string into the UsefulOutBuf.
- `document\binary\apr_base64_encode_binary` — Encode binary data as Base64.
- `document\binary\apr_decode_base16_binary` — Convert base16 (hex) to binary data.
- `document\binary\apr_decode_base32_binary` — Convert base32 or base32hex with or without padding to binary data.
- `document\binary\apr_decode_base64_binary` — Convert base64 or base64url with or without padding to binary data.
- `document\binary\apr_encode_base16_binary` — Convert binary data to base16 (hex).
- `document\binary\apr_encode_base32_binary` — Convert binary data to base32.
- `document\binary\apr_encode_base64_binary` — Convert binary data to base64.
- `document\binary\apr_pdecode_base16_binary` — Convert base16 (hex) to binary data, and return the results from a pool.
- `document\binary\apr_pdecode_base32_binary` — Convert base32 or base32hex with or without padding to binary data, and return the results from a pool.
- `document\binary\apr_pdecode_base64_binary` — Convert base64 or base64url with or without padding to binary data, and return the results from a pool.
- `document\binary\apr_pencode_base16_binary` — Convert binary data to base16 (hex), and return the results from a pool.
- `document\binary\apr_pencode_base32_binary` — Convert binary data to base32, and return the results from a pool.
- `document\binary\apr_pencode_base64_binary` — Convert binary data to base64, and return the results from a pool.
- `document\binary\cbor_encode_byte_string`
- `document\binary\cbor_encode_null`
- `document\binary\cbor_encode_simple_value`
- `document\binary\cbor_encode_tag`
- `document\binary\cbor_encode_text_string`
- `document\binary\cbor_encode_text_stringz`
- `document\binary\cbor_encode_undefined`
- `document\binary\cbor_encoder_get_extra_bytes_needed`
- `document\binary\cbor_value_finish_string_iteration`
- `document\binary\cmp_write_bin`
- `document\binary\cmp_write_bin16`
- `document\binary\cmp_write_bin16_marker`
- `document\binary\cmp_write_bin32`
- `document\binary\cmp_write_bin32_marker`
- `document\binary\cmp_write_bin8`
- `document\binary\cmp_write_bin8_marker`
- `document\binary\cmp_write_bin_marker`
- `document\binary\cmp_write_ext`
- `document\binary\cmp_write_ext16`
- `document\binary\cmp_write_ext16_marker`
- `document\binary\cmp_write_ext32`
- `document\binary\cmp_write_ext32_marker`
- `document\binary\cmp_write_ext8`
- `document\binary\cmp_write_ext8_marker`
- `document\binary\cmp_write_ext_marker`
- `document\binary\cmp_write_fixext1`
- `document\binary\cmp_write_fixext16`

### State, buffers and completion

- `document\binary\QCBOREncode_AddEncoded` — Add some already-encoded CBOR bytes.
- `document\binary\QCBOREncode_AddRegex`
- `document\binary\QCBOREncode_AddTRegex` — Add Perl Compatible Regular Expression.
- `document\binary\QCBOREncode_AddUndef` — Add an "undef" to the encoded output.
- `document\binary\QCBOREncode_EncodeHead` — Encode the head of a CBOR data item.
- `document\binary\QCBOREncode_Finish` — Get the encoded result.
- `document\binary\QCBOREncode_FinishGetSize` — Get the encoded CBOR size and error status.
- `document\binary\QCBOREncode_GetErrorState` — Get the encoding error state.
- `document\binary\QCBOREncode_Init`
- `document\binary\QCBOREncode_Private_AddBuffer`
- `document\binary\QCBOREncode_Private_AddExpMantissa`
- `document\binary\QCBOREncode_Private_AddType7`
- `document\binary\QCBOREncode_Private_AppendCBORHead`
- `document\binary\QCBOREncode_RetrieveOutputStorage` — Retrieve the storage buffer passed in to QCBOREncode_Init().
- `document\binary\QCBOREncode_Tell` — Returns current end of encoded data.
- `document\binary\UsefulOutBuf_AppendData` — Append bytes to the UsefulOutBuf.
- `document\binary\UsefulOutBuf_AppendUsefulBuf` — Append a UsefulBuf into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_AtStart` — Returns whether any data has been added to the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertData` — Insert a data buffer into the UsefulOutBuf.
- `document\binary\UsefulOutBuf_InsertUsefulBuf` — Inserts bytes into the UsefulOutBuf.
- `document\binary\apr_base64_encode` — Encode a text string using base64encoding.
- `document\binary\apr_base64_encode_len` — Given the length of an un-encoded string, get the length of the encoded string.
- `document\binary\apr_decode_base16` — Convert base16 (hex) to text data.
- `document\binary\apr_decode_base32` — Convert base32 or base32hex with or without padding to text data.
- `document\binary\apr_decode_base64` — Convert base64 or base64url with or without padding to text data.
- `document\binary\apr_encode_base16` — Convert text data to base16 (hex).
- `document\binary\apr_encode_base32` — Convert text data to base32.
- `document\binary\apr_encode_base64` — Convert text data to base64.
- `document\binary\apr_pdecode_base16` — Convert base16 (hex) and return the results from a pool.
- `document\binary\apr_pdecode_base32` — Convert base32 or base32hex with or without padding to text data, and return the results from a pool.
- `document\binary\apr_pdecode_base64` — Convert base64 or base64url with or without padding to text data, and return the results from a pool.
- `document\binary\apr_pencode_base16` — Convert text data to base16 (hex), and return the results from a pool.
- `document\binary\apr_pencode_base32` — Convert text data to base32, and return the results from a pool.
- `document\binary\apr_pencode_base64` — Convert text data to base64, and return the results from a pool.
- `document\binary\cbor_encode_raw`
- `document\binary\cbor_encoder_create_array`
- `document\binary\cbor_encoder_create_map`
- `document\binary\cbor_encoder_get_buffer_size`
- `document\binary\cbor_encoder_init`
- `document\binary\cbor_encoder_init_writer`
- `document\binary\cmp_write_false`
- `document\binary\cmp_write_fixarray`

<a id="example-capi_4995926417c4fdcd"></a>
#### Example: `document\binary\apr_base64_encode_len`

Calculate the destination capacity needed to Base64-encode three input bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr_util\capi_4995926417c4fdcd(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_len` | `3` — Input byte length, excluding any source NUL terminator. |

Conditions of this example:

- The result includes the destination NUL: three bytes produce four Base64 characters plus one terminator.

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L62)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Example: `document\binary\cbor_encoder_get_buffer_size`

Encode unsigned integer 24 and measure the resulting two-byte CBOR representation.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_tinycbor\capi_b4614a8ac8da2f6c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_encoder` | A CborEncoder initialized with an eight-byte destination and flags=0, after a successful cbor_encode_uint of 24. |
| `arg_buffer` | The same original buffer pointer passed to cbor_encoder_init. |

Conditions of this example:

- Check cbor_encode_uint returned CborNoError before querying the buffer size; the destination must not have overflowed.
- The buffer remains caller-owned. The encoder and original buffer pointer must refer to the same live allocation.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L75)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
