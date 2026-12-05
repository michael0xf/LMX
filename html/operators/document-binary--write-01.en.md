# Encoding and writing — 1

Encoding and writing — the Apache APR, Apache APR-util, CMP, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L542) | Read and write MessagePack through caller-supplied I/O callbacks. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L31) | Converting binary data to Base64 and other text representations. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L417) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L11788) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L20812) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L22614)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22615)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L22617)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22618)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L22621)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22622)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L22623)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L22624)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L22626)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L22627)
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L22629)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L22630)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22631)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L22634)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L22635)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L22636)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L22637)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22638)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L22640)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L22641)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L22643)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22644)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22647)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22648)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L22649)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L22650)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L22653)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L22654)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22655)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L22656)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L22657)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22658)
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L22660)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L22661)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22662)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L22665)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L22666)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22667)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L22668)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L22669)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22670)
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L22672)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L22673)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22674)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L22676)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L22677)
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L22679)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L22680)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22681)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L22683)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22684)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L22686)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22687)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L22689)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L22690)
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L22692)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22693)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22694)
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L22696)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L22697)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22698)
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22700)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22701)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22703)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22704)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22707)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22708)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L22709)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22710)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L22712)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22713)
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L22715)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22716)
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22718)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22719)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L22721)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22722)
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L22724)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22725)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22728)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22729)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L22730)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22731)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L22733)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22734)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22736)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22737)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L22739)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22740)
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L22742)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22743)
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L22745)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22746)
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L22749)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L22750)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22751)
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L22753)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L22754)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22755)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L22757)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L22758)
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L22760)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L22761)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22762)
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L22764)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L22765)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22766)
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L22768) — Close an open array.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22769) — Close an open indefinite length array.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L22770)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L22771) — Close a wrapping bstr.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L22772) — Close out a byte string written directly to encoded output.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L22773) — Close an open map.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22774) — Close an open indefinite length map.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L22781) — Indicates that the next items added are in an array.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L22782)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L22783)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22784)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22785) — Indicates that the next items added are in an indefinite length array.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L22786)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L22787)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22788)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L22789) — Set up to write a byte string value directly to encoded output.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L22790)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22791)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L22792) — Indicates that the next items added are in a map.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L22793)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L22794)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22795)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22796) — Indicates that the next items added are in an indefinite length map.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L22797)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L22798)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L22799)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22806)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22807)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L22808)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L22809)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L22923)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L22924)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L23096)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L23097)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L23098)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `uPos` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uTagRequirement` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L22619)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L22620)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L22628) — Add a standard Boolean.
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L22645)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L22646)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L22651) — Add a double-precision floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L22652) — Add a double-precision floating-point number without preferred encoding.
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L22663) — Add a single-precision floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L22664) — Add a single-precision floating-point number without preferred encoding.
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L22671) — Add a signed 64-bit integer to the encoded output.
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L22682)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L22685)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L22705) — Add a big floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L22706) — Add a big floating-point number with a big number mantissa to the encoded output.
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L22726) — Add a decimal fraction to the encoded output.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L22727) — Add a decimal fraction with a big number mantissa to the encoded output.
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L22735) — Add a negative big number to the encoded output.
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L22738) — Add a positive big number to the encoded output.
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L22752) — Add an unsigned 64-bit integer to the encoded output.
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L22802)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L22803)
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L22871) — Append a double to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L22872) — Append a float to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L22874) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L22875) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L22876) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L22886) — Insert a double into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L22887) — Insert a float into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L22889) — Insert a 16-bit integer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L22890) — Insert a 32-bit integer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L22891) — Insert a 64-bit integer into the UsefulOutBuf.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L22906)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L22908)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L22909)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L22910)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L22911)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L22912)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L22913)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L22914)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L22921)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L23107)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L23108)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L23109)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `uTagRequirement`, `uTag`, `tag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L22613)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L22616)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L22625)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L22632) — Add a byte string to the encoded output.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L22633)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L22639)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L22642)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L22675)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L22678) — Add a NULL to the encoded output.
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L22691) — Add a UTF-8 text string to the encoded output.
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L22695) — Add a simple value.
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L22699) — Add Base64-encoded text to encoded output.
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L22702) — Add base64url encoded data to encoded output.
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L22711) — Add a binary UUID to the encoded output.
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L22714) — Add an epoch-based date.
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L22717) — Add an RFC 3339 date string
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L22720) — Add an epoch-based day-count date.
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L22723) — Add a date-only string.
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L22732) — MIME encoded data to the encoded output.
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L22744) — Add a text URI to the encoded output.
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L22747) — Add a tag number.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L22748) — Add a UTF-8 text string to the encoded output.
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L22756)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L22763) — Indicate start of encoded CBOR to be wrapped in a bstr.
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L22767) — Cancel byte string wrapping.
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L22780) — Indicate whether the output storage buffer is NULL.
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L22811) — Get a substring of encoded CBOR for cryptographic hash
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L22869) — Append a byte to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L22873) — Append a NULL-terminated string to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L22884) — Insert a byte into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L22888) — Insert a NULL-terminated string into the UsefulOutBuf.
- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L22904) — Encode binary data as Base64.
- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23167) — Convert base16 (hex) to binary data.
- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23169) — Convert base32 or base32hex with or without padding to binary data.
- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23171) — Convert base64 or base64url with or without padding to binary data.
- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23173) — Convert binary data to base16 (hex).
- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23175) — Convert binary data to base32.
- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23177) — Convert binary data to base64.
- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23618) — Convert base16 (hex) to binary data, and return the results from a pool.
- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23620) — Convert base32 or base32hex with or without padding to binary data, and return the results from a pool.
- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23622) — Convert base64 or base64url with or without padding to binary data, and return the results from a pool.
- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L23624) — Convert binary data to base16 (hex), and return the results from a pool.
- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L23626) — Convert binary data to base32, and return the results from a pool.
- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L23628) — Convert binary data to base64, and return the results from a pool.
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22907)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L22915)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L22917)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L22918)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L22919)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L22920)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L22922)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L22928)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L22944)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L23099)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L23100)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L23101)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L23102)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L23103)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L23104)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L23105)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L23106)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L23110)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L23111)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23112)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L23113)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L23114)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L23115)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23116)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L23117)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L23120)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L23121)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `Bytes` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uMajorType`, `uTagRequirement`, `uTag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L22659) — Add some already-encoded CBOR bytes.
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L22688)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L22741) — Add Perl Compatible Regular Expression.
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L22759) — Add an "undef" to the encoded output.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L22775) — Encode the head of a CBOR data item.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L22776) — Get the encoded result.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L22777) — Get the encoded CBOR size and error status.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L22778) — Get the encoding error state.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L22779)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L22800)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L22801)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L22804)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L22805)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L22810) — Retrieve the storage buffer passed in to QCBOREncode_Init().
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L22812) — Returns current end of encoded data.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L22870) — Append bytes to the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L22877) — Append a UsefulBuf into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L22878) — Returns whether any data has been added to the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L22885) — Insert a data buffer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L22892) — Inserts bytes into the UsefulOutBuf.
- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L22903) — Encode a text string using base64encoding.
- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L22905) — Given the length of an un-encoded string, get the length of the encoded string.
- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L23166) — Convert base16 (hex) to text data.
- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L23168) — Convert base32 or base32hex with or without padding to text data.
- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L23170) — Convert base64 or base64url with or without padding to text data.
- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L23172) — Convert text data to base16 (hex).
- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L23174) — Convert text data to base32.
- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L23176) — Convert text data to base64.
- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L23617) — Convert base16 (hex) and return the results from a pool.
- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L23619) — Convert base32 or base32hex with or without padding to text data, and return the results from a pool.
- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L23621) — Convert base64 or base64url with or without padding to text data, and return the results from a pool.
- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L23623) — Convert text data to base16 (hex), and return the results from a pool.
- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L23625) — Convert text data to base32, and return the results from a pool.
- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L23627) — Convert text data to base64, and return the results from a pool.
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L22916)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L22925)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L22926)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L22927)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L22929)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L22930)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L23118)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L23119)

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
