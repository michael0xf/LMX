# Encoding and writing — 1

Encoding and writing — the Apache APR, Apache APR-util, CMP, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L479) | Read and write MessagePack through caller-supplied I/O callbacks. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L28) | Converting binary data to Base64 and other text representations. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L366) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10507) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L18650) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-write"></a>
## Encoding and writing

An encoder writes values and container boundaries in sequence. Close each array or map, then finish encoding and obtain the actual output byte range.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `szLabel`, `nLabel` | A map-field label: szLabel is textual and nLabel is an integer. FromMap/InMap/ToMap variants use it to identify the field. |
| `Bytes`, `dNum`, `fNum`, `nNum`, `uNum`, `b`, `Text`, `szString` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `uAmount` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uTagRequirement`, `uMajorType` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |
| `parentEncoder`, `containerEncoder` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L12259)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11033)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L12264)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11038)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L12407)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11166)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L12246)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L11020)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L12293)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L11067)
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L12128)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L10901)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12133)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L12298)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L11072)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L12303)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L11077)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12308)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L12202)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L10957)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L14588)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11289)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11152)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12393)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L12233)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L11007)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L12146)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L10914)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12151)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L12156)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L10919)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12161)
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L12320)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L11089)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12325)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L12174)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L10944)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12179)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L12184)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L10932)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12189)
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L12214)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L10969)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12219)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L12337)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L11101)
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L14397)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L10836)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14402)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L12276)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11050)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L12281)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11055)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L12349)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L11113)
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L14600)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11301)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14605)
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L12628)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L11444)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12633)
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11514)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12813)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11519)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12818)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11653)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12777)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L11500)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12689)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L11550)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12849)
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L11458)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12647)
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11794)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13029)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L11471)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12660)
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L11799)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L13034)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11638)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12762)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L11486)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12675)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L11563)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12862)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11532)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12831)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L11537)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12836)
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L11576)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12875)
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L11589)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12888)
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L12361)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L11125)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12366)
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L12610)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L11431)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12615)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L12378)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L11137)
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L14407)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L10841)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14412)
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L14417)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L10846)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14422)
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14073) — Close an open array.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14078) — Close an open indefinite length array.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14305)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L10694) — Close a wrapping bstr.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13046) — Close out a byte string written directly to encoded output.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14083) — Close an open map.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14088) — Close an open indefinite length map.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14103) — Indicates that the next items added are in an array.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L14427)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L10851)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14432)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14108) — Indicates that the next items added are in an indefinite length array.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L14437)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L10856)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14442)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L14248) — Set up to write a byte string value directly to encoded output.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L11205)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14504)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14113) — Indicates that the next items added are in a map.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L14447)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L10861)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14452)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14118) — Indicates that the next items added are in an indefinite length map.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L14457)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L10866)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L14462)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13380)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13385)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13390)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13395)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L19070)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L19075)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L920)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L882)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L925)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `uPos` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uTagRequirement` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L10993)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L12076)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L10681) — Add a standard Boolean.
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L10981)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L12063)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L10706) — Add a double-precision floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L10711) — Add a double-precision floating-point number without preferred encoding.
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L10758) — Add a single-precision floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L10763) — Add a single-precision floating-point number without preferred encoding.
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L10877) — Add a signed 64-bit integer to the encoded output.
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11889)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11894)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13480) — Add a big floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13604) — Add a big floating-point number with a big number mantissa to the encoded output.
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13467) — Add a decimal fraction to the encoded output.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13590) — Add a decimal fraction with a big number mantissa to the encoded output.
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13522) — Add a negative big number to the encoded output.
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13527) — Add a positive big number to the encoded output.
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13317) — Add an unsigned 64-bit integer to the encoded output.
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L10722)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L10774)
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L10733) — Append a double to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L10785) — Append a float to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13164) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13200) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13339) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L10746) — Insert a double into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L10798) — Insert a float into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13177) — Insert a 16-bit integer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13305) — Insert a 32-bit integer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13368) — Insert a 64-bit integer into the UsefulOutBuf.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L18671)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L18683)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L18695)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L18700)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L18738)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L18957)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L18712)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L18858)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L18880)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L486)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L498)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L503)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `uTagRequirement`, `uTag`, `tag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11873)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11878)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11905)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11910) — Add a byte string to the encoded output.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11915)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L10810)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L14371)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11937)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14053) — Add a NULL to the encoded output.
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L14616) — Add a UTF-8 text string to the encoded output.
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L13406) — Add a simple value.
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13505) — Add Base64-encoded text to encoded output.
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13510) — Add base64url encoded data to encoded output.
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13539) — Add a binary UUID to the encoded output.
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13441) — Add an epoch-based date.
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13744) — Add an RFC 3339 date string
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13453) — Add an epoch-based day-count date.
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13749) — Add a date-only string.
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13551) — MIME encoded data to the encoded output.
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13575) — Add a text URI to the encoded output.
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13328) — Add a tag number.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11970) — Add a UTF-8 text string to the encoded output.
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11981)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14063) — Indicate start of encoded CBOR to be wrapped in a bstr.
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14068) — Cancel byte string wrapping.
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14098) — Indicate whether the output storage buffer is NULL.
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L13057) — Get a substring of encoded CBOR for cryptographic hash
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13428) — Append a byte to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L14770) — Append a NULL-terminated string to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13832) — Insert a byte into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L12460) — Insert a NULL-terminated string into the UsefulOutBuf.
- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L390) — Encode binary data as Base64.
- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L43) — Convert base16 (hex) to binary data.
- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L53) — Convert base32 or base32hex with or without padding to binary data.
- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L63) — Convert base64 or base64url with or without padding to binary data.
- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L73) — Convert binary data to base16 (hex).
- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L83) — Convert binary data to base32.
- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L93) — Convert binary data to base64.
- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L112) — Convert base16 (hex) to binary data, and return the results from a pool.
- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L122) — Convert base32 or base32hex with or without padding to binary data, and return the results from a pool.
- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L132) — Convert base64 or base64url with or without padding to binary data, and return the results from a pool.
- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L142) — Convert binary data to base16 (hex), and return the results from a pool.
- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L152) — Convert binary data to base32, and return the results from a pool.
- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L162) — Convert binary data to base64, and return the results from a pool.
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L18776)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L18914)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L18892)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L18869)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L18781)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L18946)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L18919)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L18924)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L19090)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L804)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L786)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L887)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L809)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L930)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L849)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L1027)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L935)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L707)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L675)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L661)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L712)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L688)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L739)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L725)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L693)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L628)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L633)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `Bytes` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uMajorType`, `uTagRequirement`, `uTag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11926) — Add some already-encoded CBOR bytes.
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11948)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13563) — Add Perl Compatible Regular Expression.
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14058) — Add an "undef" to the encoded output.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L10669) — Encode the head of a CBOR data item.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L14193) — Get the encoded result.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L14627) — Get the encoded CBOR size and error status.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14093) — Get the encoding error state.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11959)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13493)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13355)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L13845)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L13859)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14123) — Retrieve the storage buffer passed in to QCBOREncode_Init().
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14128) — Returns current end of encoded data.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L12448) — Append bytes to the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L12025) — Append a UsefulBuf into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14719) — Returns whether any data has been added to the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L12474) — Insert a data buffer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L12115) — Inserts bytes into the UsefulOutBuf.
- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L385) — Encode a text string using base64encoding.
- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L372) — Given the length of an un-encoded string, get the length of the encoded string.
- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L38) — Convert base16 (hex) to text data.
- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L48) — Convert base32 or base32hex with or without padding to text data.
- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L58) — Convert base64 or base64url with or without padding to text data.
- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L68) — Convert text data to base16 (hex).
- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L78) — Convert text data to base32.
- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L88) — Convert text data to base64.
- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L107) — Convert base16 (hex) and return the results from a pool.
- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L117) — Convert base32 or base32hex with or without padding to text data, and return the results from a pool.
- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127) — Convert base64 or base64url with or without padding to text data, and return the results from a pool.
- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L137) — Convert text data to base16 (hex), and return the results from a pool.
- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L147) — Convert text data to base32, and return the results from a pool.
- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L157) — Convert text data to base64, and return the results from a pool.
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L18764)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L18793)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L18805)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L18935)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L18819)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L18725)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L1088)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L1032)

<a id="example-capi_4995926417c4fdcd"></a>
#### Example: `document\binary\base64_encode_len`

Calculate the destination capacity needed to Base64-encode three input bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\apr_util\prepared\base64_encode_len(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_len` | `3` — Input byte length, excluding any source NUL terminator. |

Conditions of this example:

- The result includes the destination NUL: three bytes produce four Base64 characters plus one terminator.

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx#L63)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Example: `document\binary\cbor_encoder_get_buffer_size`

Encode unsigned integer 24 and measure the resulting two-byte CBOR representation.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\tinycbor\prepared\cbor_encoder_get_buffer_size(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx#L76)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
