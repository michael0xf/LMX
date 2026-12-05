# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L479) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3146) | MessagePack readers, writers, tags and trees. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L366) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10507) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L18650) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L14204) — Enter an array for decoding in bounded mode.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10888)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14638)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13655) — Decode some byte-string wrapped CBOR.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L11698)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12933)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L14209) — Enter a map for decoding and searching.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10821)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14382)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13998) — Exit an array that has been enetered.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L14003) — Exit some bstr-wrapped CBOR has been enetered.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L14008) — Exit a map that has been enetered.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L11315)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14487)
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L11680)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12915)
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L11685)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12920)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L11606)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12794)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L11842)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12732)
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L11828)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12718)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L11755)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12990)
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L11229)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14528)
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11193)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14474)
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11711)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12946)
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11716)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12951)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L11622)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12799)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L11847)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12746)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L11334)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12544)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11339)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12549)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L11241)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14540)
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L11781)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13016)
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L11768)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13003)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L11352)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12562)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11357)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12567)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L11253)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14552)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L11667) — Get an item in map by label and type.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12902)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L14220) — Get multiple labeled items from a CBOR map efficiently.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L12421) — Get a group of labeled items all at once from a map with a callback.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L11814)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12704)
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L11320)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14492)
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L10826)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14387)
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L11729)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12964)
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L11265)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14564)
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11217)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14516)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L11370)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12580)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11375)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12585)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L11277)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14576)
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L11742)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12977)
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L10831)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14392)
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13761)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13417)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11390)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12502)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11404)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12516)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L11180)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12435)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L11418)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12530)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1324)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1334)
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L5740) — Reads the start of an array, returning its element count.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4940)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L5010) — Reads the start of an array of the exact size given.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L5036) — Reads the start of an array with a number of elements at most max_count, returning its element count.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5129) — Read nil or the start of an array of at most max_count elements; return whether an array was read and place its element count in count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5922) — Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L5147) — Reads the start of an array with a number of elements in the given range, returning its element count.

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pMantissa`, `MantissaBuffer` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13801) — Decode the next item as a big float.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L13620) — Decode the next item as a big float with a big number mantissa.
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L13788) — Decode the next item as a big number.
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L14316) — Decode the next item as a Boolean.
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13806) — Decode the next item as a decimal fraction.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L13625) — Decode the next item as a decimal fraction with a big number mantissa.
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14294) — Decode next item into a double floating-point value.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L13213) — Decode next item into a double floating-point with basic conversion.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L13218) — Decode next item as a double floating-point value with conversion.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L14327) — Decode next item into a signed 64-bit integer.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13230) — Decode next item into a signed 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L13235) — Decode next item into a signed 64-bit integer with conversions.
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L14360) — Decode next item into an unsigned 64-bit integer.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13247) — Decode next item as an unsigned 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L13252) — Decode next item into an unsigned 64-bit integer with conversions
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L13266)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13279)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L13292)
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L10536)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L10541) — Convert int64_t to smaller integers safely.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L10546)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L10551)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L10556)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L10561)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L10566)
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14663) — Get a double out of the input buffer.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14673) — Get a float out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14678) — Get a uint16_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14683) — Get a uint32_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14688) — Get a uint64_t out of the input buffer.
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L19279)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L19284)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L19289)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L19294)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L19299)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L19304)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L19309)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L19314)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L19319)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L19324)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L19339)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1109)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1114)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1171)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1176)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1214)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1225)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1181)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1298)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1230)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1251)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1140)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1308)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1235)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1256)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1150)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1240)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1468)
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L5750)
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L5755) — Reads a number, returning the value as a double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3613) — Reads a number, ensuring that it falls within the given range and returning the value as a double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5760)
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L5770) — Reads a number, returning the value as a float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3649) — Reads a number, ensuring that it falls within the given range and returning the value as a float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5775)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pDecodedItem`, `value`, `pItem`, `result` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size`, `data`, `maxsize`, `buf`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13708) — Decode the next item as a UUID.
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L14139) — Decode the next item as a byte string
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L13667) — Decode the next item as a date string.
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L13672) — Decode the next item as a date-only string.
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L13732) — Decode the next item as an epoch date.
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L13720) — Decode the next item as an days-count epoch date.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L13775) — Decode the next item as a MIME message.
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L14150) — Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L14182)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L12487) — Returns the tag numbers for an item.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13189) — Returns the tag numbers for last-decoded item.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14028) — Decode the next item as a null.
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L14349) — Decode the next item as a CBOR simple value.
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L14283) — Decode the next item as a text string.
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L13696) — Decode the next item as a URI.
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14033) — Decode the next item as a CBOR "undefined" item.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L12598)
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L14155) — Get the next data item without consuming it without use of internal error state.
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13873)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L12102)
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L14259)
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L14160)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L14165) — Get the next item, fully consuming it if it is a map or array.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L14170) — Get the next data item without consuming it.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14658) — Get a byte out of the input buffer.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13090) — Get pointer to bytes out of the input buffer.
- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L417) — Decode Base64 into binary data.
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L19226)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L18982)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L19329)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L19242)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L19268)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L19334)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L19231)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1198)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1329)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1442)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1447)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1414)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1452)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1419)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1457)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1424)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1429)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1382)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1387)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1350)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1355)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1392)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1360)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1397)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1365)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1402)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1370)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L1073)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1203)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1339)
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L5720) — Finishes reading a binary data blob.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L5725) — Finishes reading an extended type binary data blob.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L5735) — Finishes reading a string.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L5745) — Reads the start of a binary blob, returning its size in bytes.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4886) — Reads a binary blob with the given total maximum size, allocating storage for it.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4406) — Reads a binary blob into the given buffer, returning its size in bytes.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L5063) — Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5015) — Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4654) — Reads a binary blob with the exact given size into the given buffer.
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4411) — Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4786) — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L5938) — Reads a string, ensuring it exactly matches the given null-terminated string.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L5976) — Reads the start of an extension blob, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4594) — Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4352) — Reads an extension blob into the given buffer, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4678) — Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4666) — Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into type.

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

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13993) — Tell whether cursor is at end of the input.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L14018) — Get and reset the decoding error.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L14232) — Get the encoded bytes that make up an array.
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L13638) — Decode the next item as base64 encoded text.
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L13643) — Decode the next item as base64URL encoded text.
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L14023) — Get the decoding error.
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L14237) — Get the bytes that make up a map.
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L13684) — Decode the next item as a regular expression.
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L12089) — Initialize the CBOR decoder context.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L13972) — Whether an error indicates non-well-formed CBOR.
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L13977) — Whether a decoding error is recoverable.
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L13819)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L14272)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14038) — Retrieve the undecoded input buffer.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14043) — Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L11992) — Manually set error condition, or set user-defined error.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L12049) — Set up the MemPool string allocator for indefinite-length strings.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L11861) — Sets up a custom string allocator for indefinite-length strings
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14048) — Get the current traversal cursort offset in the input CBOR.
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14653) — Gets the input buffer length.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14668) — Get the error status.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13095) — Get UsefulBuf out of the input buffer.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14693) — Retrieve the undecoded input buffer.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14724) — Returns position of end of data in the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14729) — Returns the current error status.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14734) — Returns pointer and length of the output buffer not yet used.
- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L412) — Decode a string to plain text
- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L401) — Determine the maximum buffer length required to decode the plain text string given the encoded string.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L19043)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L19258)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L19263)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L19095)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1125)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1186)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1130)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1267)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1135)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1145)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1303)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1155)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1160)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1473)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1313)
- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L5710) — Reads and discards the next object.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L5715) — Finishes reading an array.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L5730) — Finishes reading a map.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4163) — Finishes reading the given type.
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L4114) — Expects a string matching one of the strings in the given array, returning its array index.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L4119) — Expects a string matching one of the strings in the given array returning its array index, or count if no strings match.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L5765) — Reads a boolean, raising mpack_error_type if its value is not false.
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L5780) — Reads a 16-bit signed integer.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3672) — Reads a 16-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3696) — Reads a 16-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L5785) — Reads a 32-bit signed integer.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3719) — Reads a 32-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3743) — Reads a 32-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L5790) — Reads a 64-bit signed integer.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3766) — Reads a 64-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3817) — Reads a 64-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L5795) — Reads an 8-bit signed integer.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3853) — Reads an 8-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3882) — Reads an 8-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L14013) — Check that a decode completed successfully.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L14338) — Return number of bytes consumed so far.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
