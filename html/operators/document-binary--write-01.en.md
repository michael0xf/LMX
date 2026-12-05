# Encoding and writing — 1

Encoding and writing — the Apache APR, Apache APR-util, CMP, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `szLabel`, `nLabel` | A map-field label: szLabel is textual and nLabel is an integer. FromMap/InMap/ToMap variants use it to identify the field. |
| `Bytes`, `dNum`, `fNum`, `nNum`, `uNum`, `b`, `Text`, `szString` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `uAmount` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uTagRequirement`, `uMajorType` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |
| `parentEncoder`, `containerEncoder` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6143)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6157)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6184)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6198)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6241)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6257)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6273)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6288)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6316)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6330)
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6357)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6371)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6385)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6425)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6439)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6453)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6467)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6481)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6508)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6522)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6549)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6563)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6606)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6622)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6638)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6653)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6694)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6708)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6722)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6736)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6750)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6764)
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6791)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6805)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6819)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6859)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6873)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6887)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6901)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6915)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6929)
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6956)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6970)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6984)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7011)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7025)
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7051)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7064)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7077)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7103)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7117)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7144)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7158)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7185)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7199)
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7226)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7240)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7254)
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7281)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7295)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7309)
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7337)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7352)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7381)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7396)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7442)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7459)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7476)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7492)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7522)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7537)
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7566)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7581)
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7610)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7625)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7654)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7669)
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7698)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7713)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7759)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7776)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7793)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7809)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7839)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7854)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7883)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7898)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7927)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7942)
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7971)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7986)
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8015)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8030)
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8071)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8085)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8099)
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8126)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8140)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8154)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8181)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8195)
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8221)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8234)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8247)
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8272)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8285)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8298)
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8323) — Close an open array.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8335) — Close an open indefinite length array.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8347)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8360) — Close a wrapping bstr.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8374) — Close out a byte string written directly to encoded output.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8387) — Close an open map.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8399) — Close an open indefinite length map.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8489) — Indicates that the next items added are in an array.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8501)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8514)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8527)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8540) — Indicates that the next items added are in an indefinite length array.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8552)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8565)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8578)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8591) — Set up to write a byte string value directly to encoded output.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8604)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8618)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8632) — Indicates that the next items added are in a map.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8644)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8657)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8670)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8683) — Indicates that the next items added are in an indefinite length map.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8695)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8708)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8721)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8820)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8833)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8846)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8859)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1042)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1055)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2841)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2854)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2867)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `uPos` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uTagRequirement` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6212)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6226)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6344) — Add a standard Boolean.
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6577)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6591)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6668) — Add a double-precision floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6681) — Add a double-precision floating-point number without preferred encoding.
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6833) — Add a single-precision floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6846) — Add a single-precision floating-point number without preferred encoding.
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6943) — Add a signed 64-bit integer to the encoded output.
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7090)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7131)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7411) — Add a big floating-point number to the encoded output.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7426) — Add a big floating-point number with a big number mantissa to the encoded output.
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7728) — Add a decimal fraction to the encoded output.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7743) — Add a decimal fraction with a big number mantissa to the encoded output.
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7869) — Add a negative big number to the encoded output.
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7913) — Add a positive big number to the encoded output.
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8113) — Add an unsigned 64-bit integer to the encoded output.
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8765)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8778)
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9589) — Append a double to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9602) — Append a float to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9628) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9641) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9654) — Append an integer to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9783) — Insert a double into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9797) — Insert a float into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9825) — Insert a 16-bit integer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9839) — Insert a 32-bit integer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9853) — Insert a 64-bit integer into the UsefulOutBuf.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L819)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L846)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L859)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L872)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L885)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L899)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L912)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L925)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1017)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2988)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3001)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3014)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `uTagRequirement`, `uTag`, `tag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6130)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6171)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6303)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6399) — Add a byte string to the encoded output.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6412)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6495)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6536)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6998)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7039) — Add a NULL to the encoded output.
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7213) — Add a UTF-8 text string to the encoded output.
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7268) — Add a simple value.
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7323) — Add Base64-encoded text to encoded output.
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7367) — Add base64url encoded data to encoded output.
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7508) — Add a binary UUID to the encoded output.
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7552) — Add an epoch-based date.
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7596) — Add an RFC 3339 date string
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7640) — Add an epoch-based day-count date.
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7684) — Add a date-only string.
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7825) — MIME encoded data to the encoded output.
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8001) — Add a text URI to the encoded output.
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8045) — Add a tag number.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8058) — Add a UTF-8 text string to the encoded output.
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8168)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8260) — Indicate start of encoded CBOR to be wrapped in a bstr.
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8311) — Cancel byte string wrapping.
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8477) — Indicate whether the output storage buffer is NULL.
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8884) — Get a substring of encoded CBOR for cryptographic hash
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9562) — Append a byte to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9615) — Append a NULL-terminated string to the UsefulOutBuf
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9754) — Insert a byte into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9811) — Insert a NULL-terminated string into the UsefulOutBuf.
- [`document\binary\apr_base64_encode_binary`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2896) — Encode binary data as Base64.
- [`document\binary\apr_decode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5817) — Convert base16 (hex) to binary data.
- [`document\binary\apr_decode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5849) — Convert base32 or base32hex with or without padding to binary data.
- [`document\binary\apr_decode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5881) — Convert base64 or base64url with or without padding to binary data.
- [`document\binary\apr_encode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6060) — Convert binary data to base16 (hex).
- [`document\binary\apr_encode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6092) — Convert binary data to base32.
- [`document\binary\apr_encode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6124) — Convert binary data to base64.
- [`document\binary\apr_pdecode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8417) — Convert base16 (hex) to binary data, and return the results from a pool.
- [`document\binary\apr_pdecode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8449) — Convert base32 or base32hex with or without padding to binary data, and return the results from a pool.
- [`document\binary\apr_pdecode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8481) — Convert base64 or base64url with or without padding to binary data, and return the results from a pool.
- [`document\binary\apr_pencode_base16_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8513) — Convert binary data to base16 (hex), and return the results from a pool.
- [`document\binary\apr_pencode_base32_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8545) — Convert binary data to base32, and return the results from a pool.
- [`document\binary\apr_pencode_base64_binary`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8577) — Convert binary data to base64, and return the results from a pool.
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L832)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L938)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L964)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L977)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L990)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1004)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1030)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1109)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1327)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2880)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2894)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2908)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2921)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2935)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2948)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2962)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2975)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3027)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3042)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3057)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3071)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3086)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3100)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3115)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3129)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3168)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3182)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `Bytes` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uMajorType`, `uTagRequirement`, `uTag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L6778) — Add some already-encoded CBOR bytes.
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7172)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L7957) — Add Perl Compatible Regular Expression.
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8209) — Add an "undef" to the encoded output.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8411) — Encode the head of a CBOR data item.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8426) — Get the encoded result.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8439) — Get the encoded CBOR size and error status.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8452) — Get the encoding error state.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8464)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8734)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8748)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8791)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8805)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8872) — Retrieve the storage buffer passed in to QCBOREncode_Init().
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L8897) — Returns current end of encoded data.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9575) — Append bytes to the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9667) — Append a UsefulBuf into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9680) — Returns whether any data has been added to the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9768) — Insert a data buffer into the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9867) — Inserts bytes into the UsefulOutBuf.
- [`document\binary\apr_base64_encode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2882) — Encode a text string using base64encoding.
- [`document\binary\apr_base64_encode_len`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2910) — Given the length of an un-encoded string, get the length of the encoded string.
- [`document\binary\apr_decode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5801) — Convert base16 (hex) to text data.
- [`document\binary\apr_decode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5833) — Convert base32 or base32hex with or without padding to text data.
- [`document\binary\apr_decode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5865) — Convert base64 or base64url with or without padding to text data.
- [`document\binary\apr_encode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6044) — Convert text data to base16 (hex).
- [`document\binary\apr_encode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6076) — Convert text data to base32.
- [`document\binary\apr_encode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6108) — Convert text data to base64.
- [`document\binary\apr_pdecode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8401) — Convert base16 (hex) and return the results from a pool.
- [`document\binary\apr_pdecode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8433) — Convert base32 or base32hex with or without padding to text data, and return the results from a pool.
- [`document\binary\apr_pdecode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8465) — Convert base64 or base64url with or without padding to text data, and return the results from a pool.
- [`document\binary\apr_pencode_base16`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8497) — Convert text data to base16 (hex), and return the results from a pool.
- [`document\binary\apr_pencode_base32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8529) — Convert text data to base32, and return the results from a pool.
- [`document\binary\apr_pencode_base64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8561) — Convert text data to base64, and return the results from a pool.
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L950)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1068)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1082)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1096)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1121)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1136)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3143)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3155)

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
