# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `reader`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `szLabel`, `nLabel` | A map-field label: szLabel is textual and nLabel is an integer. FromMap/InMap/ToMap variants use it to identify the field. |
| `pItem`, `pnValue`, `puValue`, `pdValue`, `pItemList`, `pValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pEncodedCBOR`, `pDateString`, `MantissaBuffer`, `pBstr`, `pMantissa`, `pBytes`, `pText`, `pString` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `uConvertTypes`, `max_count`, `count`, `min_count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3954) — Enter an array for decoding in bounded mode.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3967)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3980)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3993) — Decode some byte-string wrapped CBOR.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4007)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4022)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4037) — Enter a map for decoding and searching.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4050)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4063)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4076) — Exit an array that has been enetered.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4088) — Exit some bstr-wrapped CBOR has been enetered.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4100) — Exit a map that has been enetered.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4150)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4165)
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4194)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4209)
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4238)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4253)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4300)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4318)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4336)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4352)
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4383)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4399)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4429)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4444)
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4472)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4486)
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4513)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4527)
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4555)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4570)
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4599)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4614)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4661)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4679)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4697)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4713)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4770)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4785)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4800)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4815)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4830)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4844)
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4872)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4887)
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4916)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4931)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4999)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5014)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5029)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5044)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5059)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5073)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5087) — Get an item in map by label and type.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5102)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5117) — Get multiple labeled items from a CBOR map efficiently.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5130) — Get a group of labeled items all at once from a map with a callback.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5160)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5176)
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5206)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5221)
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5302)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5315)
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5342)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5357)
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5385)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5399)
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5426)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5440)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5495)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5510)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5525)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5540)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5555)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5569)
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5597)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5612)
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5639)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5652)
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5743)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5757)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5800)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5816)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5847)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5863)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5908)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5923)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5953)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5969)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2059)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2467)
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3815) — Reads the start of an array, returning its element count.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3827)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3843) — Reads the start of an array of the exact size given.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3856) — Reads the start of an array with a number of elements at most max_count, returning its element count.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3869) — Read nil or the start of an array of at most max_count elements; return whether an array was read and place its element count in count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3883) — Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3896) — Reads the start of an array with a number of elements in the given range, returning its element count.

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pMantissa`, `MantissaBuffer` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4268) — Decode the next item as a big float.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4283) — Decode the next item as a big float with a big number mantissa.
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4368) — Decode the next item as a big number.
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4459) — Decode the next item as a Boolean.
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4629) — Decode the next item as a decimal fraction.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4644) — Decode the next item as a decimal fraction with a big number mantissa.
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4729) — Decode next item into a double floating-point value.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4742) — Decode next item into a double floating-point with basic conversion.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4756) — Decode next item as a double floating-point value with conversion.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4958) — Decode next item into a signed 64-bit integer.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4971) — Decode next item into a signed 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4985) — Decode next item into a signed 64-bit integer with conversions.
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5454) — Decode next item into an unsigned 64-bit integer.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5467) — Decode next item as an unsigned 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5481) — Decode next item into an unsigned 64-bit integer with conversions
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5785)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5832)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5938)
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8909)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8922) — Convert int64_t to smaller integers safely.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8935)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8948)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8961)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8974)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8987)
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9375) — Get a double out of the input buffer.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9399) — Get a float out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9411) — Get a uint16_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9423) — Get a uint32_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9435) — Get a uint64_t out of the input buffer.
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1352)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1380)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1393)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1406)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1419)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1432)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1445)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1458)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1471)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1509)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1601)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2099)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2112)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2138)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2151)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2415)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2428)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2441)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2531)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2544)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2557)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2570)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2636)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2649)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2662)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2675)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2714)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2727)
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3990)
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4042) — Reads a number, returning the value as a double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4054) — Reads a number, ensuring that it falls within the given range and returning the value as a double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4068)
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4191) — Reads a number, returning the value as a float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4203) — Reads a number, ensuring that it falls within the given range and returning the value as a float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4217)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pDecodedItem`, `value`, `pItem`, `result` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size`, `data`, `maxsize`, `buf`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4415) — Decode the next item as a UUID.
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4500) — Decode the next item as a byte string
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4541) — Decode the next item as a date string.
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4585) — Decode the next item as a date-only string.
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4858) — Decode the next item as an epoch date.
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4902) — Decode the next item as an days-count epoch date.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5145) — Decode the next item as a MIME message.
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5236) — Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5249)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5263) — Returns the tag numbers for an item.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5277) — Returns the tag numbers for last-decoded item.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5290) — Decode the next item as a null.
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5372) — Decode the next item as a CBOR simple value.
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5413) — Decode the next item as a text string.
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5583) — Decode the next item as a URI.
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5627) — Decode the next item as a CBOR "undefined" item.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5691)
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5730) — Get the next data item without consuming it without use of internal error state.
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5879)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5894)
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6024)
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6091)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6104) — Get the next item, fully consuming it if it is a map or array.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6117) — Get the next data item without consuming it.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9350) — Get a byte out of the input buffer.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9362) — Get pointer to bytes out of the input buffer.
- [`document\binary\apr_base64_decode_binary`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2857) — Decode Base64 into binary data.
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1365)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1497)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1522)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1535)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1548)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1561)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1574)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2072)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2086)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2164)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2179)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2194)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2208)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2223)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2237)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2252)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2266)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2280)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2294)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2308)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2321)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2334)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2348)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2361)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2375)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2388)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2402)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2493)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2609)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2623)
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3742) — Finishes reading a binary data blob.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3754) — Finishes reading an extended type binary data blob.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3778) — Finishes reading a string.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3910) — Reads the start of a binary blob, returning its size in bytes.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3922) — Reads a binary blob with the given total maximum size, allocating storage for it.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3936) — Reads a binary blob into the given buffer, returning its size in bytes.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3950) — Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3963) — Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3976) — Reads a binary blob with the exact given size into the given buffer.
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4002) — Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4016) — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4029) — Reads a string, ensuring it exactly matches the given null-terminated string.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4108) — Reads the start of an extension blob, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4121) — Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4136) — Reads an extension blob into the given buffer, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4151) — Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4165) — Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into type.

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

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pItem`, `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pEncodedCBOR` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L3942) — Tell whether cursor is at end of the input.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4124) — Get and reset the decoding error.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4136) — Get the encoded bytes that make up an array.
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4180) — Decode the next item as base64 encoded text.
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4224) — Decode the next item as base64URL encoded text.
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4946) — Get the decoding error.
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5192) — Get the bytes that make up a map.
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5328) — Decode the next item as a regular expression.
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5665) — Initialize the CBOR decoder context.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5679) — Whether an error indicates non-well-formed CBOR.
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5705) — Whether a decoding error is recoverable.
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5770)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5985)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6000) — Retrieve the undecoded input buffer.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6012) — Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6037) — Manually set error condition, or set user-defined error.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6050) — Set up the MemPool string allocator for indefinite-length strings.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6064) — Sets up a custom string allocator for indefinite-length strings
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6079) — Get the current traversal cursort offset in the input CBOR.
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9338) — Gets the input buffer length.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9387) — Get the error status.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9447) — Get UsefulBuf out of the input buffer.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9499) — Retrieve the undecoded input buffer.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9705) — Returns position of end of data in the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9717) — Returns the current error status.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9729) — Returns pointer and length of the output buffer not yet used.
- [`document\binary\apr_base64_decode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2844) — Decode a string to plain text
- [`document\binary\apr_base64_decode_len`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2870) — Determine the maximum buffer length required to decode the plain text string given the encoded string.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1178)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1339)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1484)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1589)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2125)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2454)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2480)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2505)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2518)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2583)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2596)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2688)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2701)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2740)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2753)
- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3718) — Reads and discards the next object.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3730) — Finishes reading an array.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3766) — Finishes reading a map.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3790) — Finishes reading the given type.
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4080) — Expects a string matching one of the strings in the given array, returning its array index.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4094) — Expects a string matching one of the strings in the given array returning its array index, or count if no strings match.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4179) — Reads a boolean, raising mpack_error_type if its value is not false.
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4229) — Reads a 16-bit signed integer.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4241) — Reads a 16-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4254) — Reads a 16-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4268) — Reads a 32-bit signed integer.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4280) — Reads a 32-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4293) — Reads a 32-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4307) — Reads a 64-bit signed integer.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4319) — Reads a 64-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4332) — Reads a 64-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4346) — Reads an 8-bit signed integer.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4358) — Reads an 8-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4371) — Reads an 8-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L4112) — Check that a decode completed successfully.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L5717) — Return number of bytes consumed so far.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
