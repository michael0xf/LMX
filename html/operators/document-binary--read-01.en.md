# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L542) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3549) | MessagePack readers, writers, tags and trees. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L417) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L11788) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L20812) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-read"></a>
## Decoding and reading

Decoding advances through input bytes and checks the expected type. MPack expect variants can also check bounds or an exact value; QCBOR can enter a container and select a map field by label.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `reader`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `szLabel`, `nLabel` | A map-field label: szLabel is textual and nLabel is an integer. FromMap/InMap/ToMap variants use it to identify the field. |
| `pItem`, `pnValue`, `puValue`, `pdValue`, `pItemList`, `pValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pEncodedCBOR`, `pDateString`, `MantissaBuffer`, `pBstr`, `pMantissa`, `pBytes`, `pText`, `pString` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `uConvertTypes`, `max_count`, `count`, `min_count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L22461) — Enter an array for decoding in bounded mode.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22462)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22463)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L22464) — Decode some byte-string wrapped CBOR.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22465)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22466)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L22467) — Enter a map for decoding and searching.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22468)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22469)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L22470) — Exit an array that has been enetered.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L22471) — Exit some bstr-wrapped CBOR has been enetered.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L22472) — Exit a map that has been enetered.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22476)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22477)
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L22479)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22480)
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L22482)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22483)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L22486)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22487)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L22488)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22489)
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L22491)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22492)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L22494)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22495)
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L22497)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22498)
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22500)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22501)
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22503)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22504)
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22506)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22507)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L22510)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22511)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L22512)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22513)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L22517)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22518)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22519)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22520)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L22521)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22522)
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L22524)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22525)
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L22527)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22528)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L22533)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22534)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22535)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22536)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L22537)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22538)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L22539) — Get an item in map by label and type.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22540)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L22541) — Get multiple labeled items from a CBOR map efficiently.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L22542) — Get a group of labeled items all at once from a map with a callback.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L22544)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22545)
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L22547)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22548)
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L22554)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22555)
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L22557)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22558)
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L22560)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22561)
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22563)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22564)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L22568)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22569)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22570)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22571)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L22572)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22573)
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L22575)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22576)
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L22578)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22579)
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22586)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22587)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22590)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22591)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22593)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22594)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L22597)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22598)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L22600)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22601)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L23037)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L23067)
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L23195) — Reads the start of an array, returning its element count.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L23196)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L23197) — Reads the start of an array of the exact size given.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L23198) — Reads the start of an array with a number of elements at most max_count, returning its element count.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23199) — Read nil or the start of an array of at most max_count elements; return whether an array was read and place its element count in count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23200) — Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L23201) — Reads the start of an array with a number of elements in the given range, returning its element count.

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pMantissa`, `MantissaBuffer` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L22484) — Decode the next item as a big float.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L22485) — Decode the next item as a big float with a big number mantissa.
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L22490) — Decode the next item as a big number.
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L22496) — Decode the next item as a Boolean.
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L22508) — Decode the next item as a decimal fraction.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L22509) — Decode the next item as a decimal fraction with a big number mantissa.
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L22514) — Decode next item into a double floating-point value.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L22515) — Decode next item into a double floating-point with basic conversion.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L22516) — Decode next item as a double floating-point value with conversion.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L22530) — Decode next item into a signed 64-bit integer.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22531) — Decode next item into a signed 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L22532) — Decode next item into a signed 64-bit integer with conversions.
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L22565) — Decode next item into an unsigned 64-bit integer.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22566) — Decode next item as an unsigned 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L22567) — Decode next item into an unsigned 64-bit integer with conversions
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L22589)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22592)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L22599)
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L22813)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L22814) — Convert int64_t to smaller integers safely.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L22815)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L22816)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L22817)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L22818)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L22819)
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L22854) — Get a double out of the input buffer.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L22856) — Get a float out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L22857) — Get a uint16_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L22858) — Get a uint32_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L22859) — Get a uint64_t out of the input buffer.
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L22946)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L22948)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L22949)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L22950)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L22951)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L22952)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L22953)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L22954)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L22955)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L22958)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L22965)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L23040)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L23041)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L23043)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L23044)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L23063)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L23064)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L23065)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L23072)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L23073)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L23074)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L23075)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L23080)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L23081)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L23082)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L23083)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L23086)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23087)
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L23208)
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L23212) — Reads a number, returning the value as a double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L23213) — Reads a number, ensuring that it falls within the given range and returning the value as a double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L23214)
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L23223) — Reads a number, returning the value as a float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L23224) — Reads a number, ensuring that it falls within the given range and returning the value as a float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L23225)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pDecodedItem`, `value`, `pItem`, `result` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size`, `data`, `maxsize`, `buf`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L22493) — Decode the next item as a UUID.
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L22499) — Decode the next item as a byte string
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L22502) — Decode the next item as a date string.
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L22505) — Decode the next item as a date-only string.
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L22523) — Decode the next item as an epoch date.
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L22526) — Decode the next item as an days-count epoch date.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L22543) — Decode the next item as a MIME message.
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L22549) — Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L22550)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L22551) — Returns the tag numbers for an item.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L22552) — Returns the tag numbers for last-decoded item.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L22553) — Decode the next item as a null.
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L22559) — Decode the next item as a CBOR simple value.
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L22562) — Decode the next item as a text string.
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L22574) — Decode the next item as a URI.
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L22577) — Decode the next item as a CBOR "undefined" item.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L22582)
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L22585) — Get the next data item without consuming it without use of internal error state.
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L22595)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L22596)
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L22605)
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L22610)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L22611) — Get the next item, fully consuming it if it is a map or array.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L22612) — Get the next data item without consuming it.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L22852) — Get a byte out of the input buffer.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L22853) — Get pointer to bytes out of the input buffer.
- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L22901) — Decode Base64 into binary data.
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L22947)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L22957)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L22959)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L22960)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L22961)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L22962)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L22963)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L23038)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L23039)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L23045)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L23046)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23047)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L23048)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L23049)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L23050)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23051)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L23052)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L23053)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L23054)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23055)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L23056)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L23057)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L23058)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L23059)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L23060)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L23061)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23062)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L23069)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L23078)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L23079)
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L23189) — Finishes reading a binary data blob.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L23190) — Finishes reading an extended type binary data blob.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L23192) — Finishes reading a string.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L23202) — Reads the start of a binary blob, returning its size in bytes.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L23203) — Reads a binary blob with the given total maximum size, allocating storage for it.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L23204) — Reads a binary blob into the given buffer, returning its size in bytes.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L23205) — Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L23206) — Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L23207) — Reads a binary blob with the exact given size into the given buffer.
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L23209) — Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L23210) — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L23211) — Reads a string, ensuring it exactly matches the given null-terminated string.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L23217) — Reads the start of an extension blob, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L23218) — Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L23219) — Reads an extension blob into the given buffer, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L23220) — Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L23221) — Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into type.

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Example: `document\binary\QCBORDecode_GetNthTag`

Decode CBOR bytes D9 03 E8 01 and recover tag number 1000 from the integer item 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\qcbor\prepared\QCBORDecode_GetNthTag(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx#L71)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pItem`, `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pEncodedCBOR` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L22460) — Tell whether cursor is at end of the input.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L22474) — Get and reset the decoding error.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L22475) — Get the encoded bytes that make up an array.
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L22478) — Decode the next item as base64 encoded text.
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L22481) — Decode the next item as base64URL encoded text.
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L22529) — Get the decoding error.
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L22546) — Get the bytes that make up a map.
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L22556) — Decode the next item as a regular expression.
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L22580) — Initialize the CBOR decoder context.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L22581) — Whether an error indicates non-well-formed CBOR.
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L22583) — Whether a decoding error is recoverable.
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L22588)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L22602)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L22603) — Retrieve the undecoded input buffer.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L22604) — Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L22606) — Manually set error condition, or set user-defined error.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L22607) — Set up the MemPool string allocator for indefinite-length strings.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L22608) — Sets up a custom string allocator for indefinite-length strings
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L22609) — Get the current traversal cursort offset in the input CBOR.
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L22851) — Gets the input buffer length.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L22855) — Get the error status.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L22860) — Get UsefulBuf out of the input buffer.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L22864) — Retrieve the undecoded input buffer.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L22880) — Returns position of end of data in the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L22881) — Returns the current error status.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L22882) — Returns pointer and length of the output buffer not yet used.
- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L22900) — Decode a string to plain text
- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L22902) — Determine the maximum buffer length required to decode the plain text string given the encoded string.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L22933)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L22945)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L22956)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L22964)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L23042)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L23066)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L23068)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L23070)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L23071)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L23076)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L23077)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L23084)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L23085)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L23088)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L23089)
- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L23187) — Reads and discards the next object.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L23188) — Finishes reading an array.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L23191) — Finishes reading a map.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L23193) — Finishes reading the given type.
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L23215) — Expects a string matching one of the strings in the given array, returning its array index.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L23216) — Expects a string matching one of the strings in the given array returning its array index, or count if no strings match.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L23222) — Reads a boolean, raising mpack_error_type if its value is not false.
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L23226) — Reads a 16-bit signed integer.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L23227) — Reads a 16-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L23228) — Reads a 16-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L23229) — Reads a 32-bit signed integer.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L23230) — Reads a 32-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L23231) — Reads a 32-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L23232) — Reads a 64-bit signed integer.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L23233) — Reads a 64-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L23234) — Reads a 64-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L23235) — Reads an 8-bit signed integer.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L23236) — Reads an 8-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L23237) — Reads an 8-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L22473) — Check that a decode completed successfully.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L22584) — Return number of bytes consumed so far.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
