# Encoding and writing — 1

Encoding and writing — the Apache APR, Apache APR-util, CMP, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_cmp.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L644) | Read and write MessagePack through caller-supplied I/O callbacks. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L38) | Converting binary data to Base64 and other text representations. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L547) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8525) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15331) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11478)

  Use QCBOREncode_AddTB64TextToMapSZ() instead

  **Call shape [`QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11478):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3756) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469)

  Source: [qcbor_encode.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2426) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469) · [qcbor_encode.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2428) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7ba1112261d1cc6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2428 (qcbor: QCBOREncode_AddB64TextToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2428) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469)

- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12387)

  Use QCBOREncode_AddTB64TextToMapN() instead

  **Call shape [`QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12387):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3764) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378)

  Source: [qcbor_encode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2430) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378) · [qcbor_encode.h:2432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2432) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b823661a0dadfe3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2432 (qcbor: QCBOREncode_AddB64TextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2432) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378)

- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11486)

  Use QCBOREncode_AddTB64URLTextToMapSZ() instead

  **Call shape [`QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11486):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3811) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469)

  Source: [qcbor_encode.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2438) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469) · [qcbor_encode.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2440) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_121a34921b0888d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2440 (qcbor: QCBOREncode_AddB64URLTextToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2440) · [LMX adapter: document.lm2:11469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11469)

- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12395)

  Use QCBOREncode_AddTB64URLTextToMapN() instead

  **Call shape [`QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12395):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3822) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378)

  Source: [qcbor_encode.h:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2444) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378) · [qcbor_encode.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2446) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1c1b9df43a2c9bf8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2446 (qcbor: QCBOREncode_AddB64URLTextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2446) · [LMX adapter: document.lm2:12378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12378)

- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11656)

  Use QCBOREncode_AddTBigFloatBigNumToMapSZ() instead

  **Call shape [`QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11656):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3632) · [LMX adapter: document.lm2:11643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11643)

  Source: [qcbor_encode.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2393) · [LMX adapter: document.lm2:11643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11643) · [qcbor_encode.h:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2395) · [LMX adapter: document.lm2:11643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11643)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_37ca9dadc56ab263).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2395 (qcbor: QCBOREncode_AddBigFloatBigNumToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2395) · [LMX adapter: document.lm2:11643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11643)

- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12541)

  Use QCBOREncode_AddTBigFloatBigNumToMapN() instead

  **Call shape [`QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12541):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3647) · [LMX adapter: document.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12528)

  Source: [qcbor_encode.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2401) · [LMX adapter: document.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12528) · [qcbor_encode.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2403) · [LMX adapter: document.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12528)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8cc94a0cb03f6ac6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2403 (qcbor: QCBOREncode_AddBigFloatBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2403) · [LMX adapter: document.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12528)

- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11848)

  Use QCBOREncode_AddTBigFloatToMapSZ() instead

  **Call shape [`QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11848):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3538) · [LMX adapter: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11837)

  Source: [qcbor_encode.h:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2372) · [LMX adapter: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11837) · [qcbor_encode.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2374) · [LMX adapter: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11837)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_27d3ed680c38701d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2374 (qcbor: QCBOREncode_AddBigFloatToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2374) · [LMX adapter: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11837)

- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12695)

  Use QCBOREncode_AddTBigFloatToMapN() instead

  **Call shape [`QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12695):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3551) · [LMX adapter: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12684)

  Source: [qcbor_encode.h:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2379) · [LMX adapter: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12684) · [qcbor_encode.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2381) · [LMX adapter: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12684)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2ddc351002304c94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2381 (qcbor: QCBOREncode_AddBigFloatToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2381) · [LMX adapter: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12684)

- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11520)

  Use QCBOREncode_AddTBinaryUUIDToMapSZ() instead

  **Call shape [`QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11520):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3155) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  Source: [qcbor_encode.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2284) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511) · [qcbor_encode.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2286) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f96b159b6b25f8b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2286 (qcbor: QCBOREncode_AddBinaryUUIDToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2286) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12429)

  Use QCBOREncode_AddTBinaryUUIDToMapN() instead

  **Call shape [`QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12429):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3163) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

  Source: [qcbor_encode.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2288) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420) · [qcbor_encode.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2290) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fdfa761053be03b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2290 (qcbor: QCBOREncode_AddBinaryUUIDToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2290) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L11862)

  Use QCBOREncode_AddBoolToMapSZ() instead

  **Call shape [`QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L11862):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
  ```

  **Implementation in header:** [qcbor_encode.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4085) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853)

  Source: [qcbor_encode.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2498) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853) · [qcbor_encode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2500) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0ed7036221e72333).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2500 (qcbor: QCBOREncode_AddBoolToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2500) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853)

- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12708)

  **Call shape [`QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12708):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
  ```

  **Implementation in header:** [qcbor_encode.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4091) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

  Source: [qcbor_encode.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1557) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5a9877ad6416b160).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1557 (qcbor: QCBOREncode_AddBoolToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1557) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12700)

- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11869)

  **Call shape [`QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11869):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
  ```

  **Implementation in header:** [qcbor_encode.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4078) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853)

  Source: [qcbor_encode.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1554) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0053932039d23dda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1554 (qcbor: QCBOREncode_AddBoolToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1554) · [LMX adapter: document.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11853)

- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11527)

  **Call shape [`QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11527):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3099) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  Source: [qcbor_encode.h:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2666) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8da220cfb562480a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2666 (qcbor: QCBOREncode_AddBytesLenOnlyToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2666) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12436)

  **Call shape [`QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12436):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3108) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

  Source: [qcbor_encode.h:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2671) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b2b48ccfc2b1282e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2671 (qcbor: QCBOREncode_AddBytesLenOnlyToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2671) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11535)

  Use QCBOREncode_AddBytesToMapSZ() instead

  **Call shape [`QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11535):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3058) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  Source: [qcbor_encode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2276) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511) · [qcbor_encode.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2278) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b183e9e1084f0b3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2278 (qcbor: QCBOREncode_AddBytesToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2278) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12443)

  **Call shape [`QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12443):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3064) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

  Source: [qcbor_encode.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-888) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_719be8c075a64963).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:888 (qcbor: QCBOREncode_AddBytesToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-888) · [LMX adapter: document.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12420)

- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11542)

  **Call shape [`QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11542):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3049) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  Source: [qcbor_encode.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-885) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f436095f1c2aca57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:885 (qcbor: QCBOREncode_AddBytesToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-885) · [LMX adapter: document.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11511)

- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11797)

  Use QCBOREncode_AddTDateEpochToMapSZ() instead

  **Call shape [`QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11797):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
  ```

  **Implementation in header:** [qcbor_encode.h:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2991) · [LMX adapter: document.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11788)

  Source: [qcbor_encode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2268) · [LMX adapter: document.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11788) · [qcbor_encode.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2270) · [LMX adapter: document.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11788)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_16382eae73da181b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2270 (qcbor: QCBOREncode_AddDateEpochToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2270) · [LMX adapter: document.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11788)

- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12626)

  Use QCBOREncode_AddTDateEpochToMapN() instead

  **Call shape [`QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12626):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
  ```

  **Implementation in header:** [qcbor_encode.h:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3000) · [LMX adapter: document.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12617)

  Source: [qcbor_encode.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2272) · [LMX adapter: document.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12617) · [qcbor_encode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2274) · [LMX adapter: document.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12617)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_035901e701535699).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2274 (qcbor: QCBOREncode_AddDateEpochToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2274) · [LMX adapter: document.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12617)

- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11670)

  Use QCBOREncode_AddTDateStringToMapSZ() instead

  **Call shape [`QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11670):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3978) · [LMX adapter: document.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11661)

  Source: [qcbor_encode.h:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2486) · [LMX adapter: document.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11661) · [qcbor_encode.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2488) · [LMX adapter: document.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11661)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3fc331892ef1abe2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2488 (qcbor: QCBOREncode_AddDateStringToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2488) · [LMX adapter: document.lm2:11661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11661)

- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12555)

  Use QCBOREncode_AddTDateStringToMapN instead

  **Call shape [`QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12555):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3986) · [LMX adapter: document.lm2:12546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12546)

  Source: [qcbor_encode.h:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2492) · [LMX adapter: document.lm2:12546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12546) · [qcbor_encode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2494) · [LMX adapter: document.lm2:12546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12546)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0344642129de2da8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2494 (qcbor: QCBOREncode_AddDateStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2494) · [LMX adapter: document.lm2:12546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12546)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12524)

  Use QCBOREncode_AddTDecimalFractionBigNumToMapN() instead

  **Call shape [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12524):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3466) · [LMX adapter: document.lm2:12511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12511)

  Source: [qcbor_encode.h:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2358) · [LMX adapter: document.lm2:12511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12511) · [qcbor_encode.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2360) · [LMX adapter: document.lm2:12511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12511)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3ce5209b9d31312a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2360 (qcbor: QCBOREncode_AddDecimalFractionBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2360) · [LMX adapter: document.lm2:12511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12511)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11639)

  Use QCBOREncode_AddTDecimalFractionBigNumToMapSZ() instead

  **Call shape [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11639):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3451) · [LMX adapter: document.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11626)

  Source: [qcbor_encode.h:2350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2350) · [LMX adapter: document.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11626) · [qcbor_encode.h:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2352) · [LMX adapter: document.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11626)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_44f8bfbd2287a318).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2352 (qcbor: QCBOREncode_AddDecimalFractionBigNumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2352) · [LMX adapter: document.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11626)

- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11833)

  Use QCBOREncode_AddTDecimalFractionToMapSZ() instead

  **Call shape [`QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11833):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3357) · [LMX adapter: document.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11822)

  Source: [qcbor_encode.h:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2329) · [LMX adapter: document.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11822) · [qcbor_encode.h:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2331) · [LMX adapter: document.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11822)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a7cb70cfd82e704).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2331 (qcbor: QCBOREncode_AddDecimalFractionToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2331) · [LMX adapter: document.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11822)

- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12680)

  Use QCBOREncode_AddTDecimalFractionToMapN() instead

  **Call shape [`QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12680):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3370) · [LMX adapter: document.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12669)

  Source: [qcbor_encode.h:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2336) · [LMX adapter: document.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12669) · [qcbor_encode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2338) · [LMX adapter: document.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12669)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b0ed83355d8a7fbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2338 (qcbor: QCBOREncode_AddDecimalFractionToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2338) · [LMX adapter: document.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12669)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11725)

  Use QCBOREncode_AddDoubleNoPreferredToMapSZ() instead

  **Call shape [`QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11725):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2909) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  Source: [qcbor_encode.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2255) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716) · [qcbor_encode.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2257) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a50fb9c72b6b14b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2257 (qcbor: QCBOREncode_AddDoubleNoPreferredToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2257) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12580)

  **Call shape [`QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12580):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2915) · [LMX adapter: document.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12572)

  Source: [qcbor_encode.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-720) · [LMX adapter: document.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12572)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e7c6824ddc443109).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:720 (qcbor: QCBOREncode_AddDoubleNoPreferredToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-720) · [LMX adapter: document.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12572)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11732)

  **Call shape [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11732):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2900) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  Source: [qcbor_encode.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-717) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01747b87feefaf81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:717 (qcbor: QCBOREncode_AddDoubleNoPreferredToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-717) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11740)

  Use QCBOREncode_AddDoubleToMapSZ() instead

  **Call shape [`QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11740):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2850) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  Source: [qcbor_encode.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2247) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716) · [qcbor_encode.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2249) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ad97eb14f1dd8dfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2249 (qcbor: QCBOREncode_AddDoubleToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2249) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12587)

  **Call shape [`QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12587):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2856) · [LMX adapter: document.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12572)

  Source: [qcbor_encode.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-673) · [LMX adapter: document.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12572)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_df866b18f70bbfd8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:673 (qcbor: QCBOREncode_AddDoubleToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-673) · [LMX adapter: document.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12572)

- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11747)

  **Call shape [`QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11747):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2841) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  Source: [qcbor_encode.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-670) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_de62b74a3fea9251).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:670 (qcbor: QCBOREncode_AddDoubleToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-670) · [LMX adapter: document.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11716)

- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11555)

  Use QCBOREncode_AddEncodedToMapSZ() instead

  **Call shape [`QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11555):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
  ```

  **Implementation in header:** [qcbor_encode.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4334) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546)

  Source: [qcbor_encode.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2538) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546) · [qcbor_encode.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2540) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2a8f5b6a50d16cbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2540 (qcbor: QCBOREncode_AddEncodedToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2540) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546)

- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12455)

  **Call shape [`QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12455):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
  ```

  **Implementation in header:** [qcbor_encode.h:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4340) · [LMX adapter: document.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12447)

  Source: [qcbor_encode.h:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1973) · [LMX adapter: document.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12447)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_90cfce567cc18a69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1973 (qcbor: QCBOREncode_AddEncodedToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1973) · [LMX adapter: document.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12447)

- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11562)

  **Call shape [`QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11562):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
  ```

  **Implementation in header:** [qcbor_encode.h:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4325) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546)

  Source: [qcbor_encode.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1970) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_164ad9d8effa5cb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1970 (qcbor: QCBOREncode_AddEncodedToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1970) · [LMX adapter: document.lm2:11546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11546)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11761)

  Use QCBOREncode_AddFloatNoPreferredToMapSZ() instead

  **Call shape [`QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11761):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2933) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  Source: [qcbor_encode.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2259) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752) · [qcbor_encode.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2261) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_93aa7cc12143f2de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2261 (qcbor: QCBOREncode_AddFloatNoPreferredToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2261) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12612)

  **Call shape [`QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12612):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2939) · [LMX adapter: document.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12604)

  Source: [qcbor_encode.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-744) · [LMX adapter: document.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12604)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51e6c154aa3ab369).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:744 (qcbor: QCBOREncode_AddFloatNoPreferredToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-744) · [LMX adapter: document.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12604)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11768)

  **Call shape [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11768):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2924) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  Source: [qcbor_encode.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-741) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a95d01768ccc2e78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:741 (qcbor: QCBOREncode_AddFloatNoPreferredToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-741) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11776)

  Use QCBOREncode_AddFloatToMapSZ() instead

  **Call shape [`QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11776):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2885) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  Source: [qcbor_encode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2251) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752) · [qcbor_encode.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2253) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_19607bfd5af0e6f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2253 (qcbor: QCBOREncode_AddFloatToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2253) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12600)

  **Call shape [`QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12600):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2891) · [LMX adapter: document.lm2:12592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12592)

  Source: [qcbor_encode.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-696) · [LMX adapter: document.lm2:12592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12592)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3502ecff52828ed9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:696 (qcbor: QCBOREncode_AddFloatToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-696) · [LMX adapter: document.lm2:12592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12592)

- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11783)

  **Call shape [`QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11783):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2876) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  Source: [qcbor_encode.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-693) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_344730ac5fbda747).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:693 (qcbor: QCBOREncode_AddFloatToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-693) · [LMX adapter: document.lm2:11752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11752)

- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11810)

  Use QCBOREncode_AddInt64ToMapSZ() instead

  **Call shape [`QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11810):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2693) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801)

  Source: [qcbor_encode.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2230) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801) · [qcbor_encode.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2232) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_780cfb63070e7bf0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2232 (qcbor: QCBOREncode_AddInt64ToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2232) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801)

- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12638)

  **Call shape [`QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12638):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2699) · [LMX adapter: document.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12630)

  Source: [qcbor_encode.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-536) · [LMX adapter: document.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12630)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_13ef46b2b70f4cf4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:536 (qcbor: QCBOREncode_AddInt64ToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-536) · [LMX adapter: document.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12630)

- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11817)

  **Call shape [`QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11817):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2684) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801)

  Source: [qcbor_encode.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-533) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1557746cbd4a3ba4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:533 (qcbor: QCBOREncode_AddInt64ToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-533) · [LMX adapter: document.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11801)

- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11575)

  Use QCBOREncode_AddTMIMEDataToMapSZ() instead

  **Call shape [`QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11575):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
  ```

  **Implementation in header:** [qcbor_encode.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3924) · [LMX adapter: document.lm2:11566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11566)

  Source: [qcbor_encode.h:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2470) · [LMX adapter: document.lm2:11566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11566) · [qcbor_encode.h:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2472) · [LMX adapter: document.lm2:11566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11566)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6f8cc28fcd3defb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2472 (qcbor: QCBOREncode_AddMIMEDataToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2472) · [LMX adapter: document.lm2:11566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11566)

- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12468)

  Use QCBOREncode_AddTMIMEDataToMapN() instead

  **Call shape [`QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12468):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
  ```

  **Implementation in header:** [qcbor_encode.h:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3932) · [LMX adapter: document.lm2:12459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12459)

  Source: [qcbor_encode.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2476) · [LMX adapter: document.lm2:12459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12459) · [qcbor_encode.h:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2478) · [LMX adapter: document.lm2:12459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12459)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fb5a5f99edd33a09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2478 (qcbor: QCBOREncode_AddMIMEDataToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2478) · [LMX adapter: document.lm2:12459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12459)

- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11369)

  Use QCBOREncode_AddNULLToMapSZ() instead

  **Call shape [`QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11369):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4112) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2502) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2504) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7b0023d2366f2dfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2504 (qcbor: QCBOREncode_AddNULLToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2504) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12310)

  **Call shape [`QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12310):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4118) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1579) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c981bce2b549e8e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1579 (qcbor: QCBOREncode_AddNULLToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1579) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11375)

  **Call shape [`QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11375):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4105) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1576) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2899ce3d63222ee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1576 (qcbor: QCBOREncode_AddNULLToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1576) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11499)

  Use QCBOREncode_AddTNegativeBignumToMapSZ() instead

  **Call shape [`QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11499):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3272) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490)

  Source: [qcbor_encode.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2312) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490) · [qcbor_encode.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2314) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b2b1b01655d335a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2314 (qcbor: QCBOREncode_AddNegativeBignumToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2314) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490)

- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12408)

  Use QCBOREncode_AddTNegativeBignumToMapN() instead

  **Call shape [`QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12408):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3283) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399)

  Source: [qcbor_encode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2316) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399) · [qcbor_encode.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2318) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e11bb083eaaca0cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2318 (qcbor: QCBOREncode_AddNegativeBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2318) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399)

- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11507)

  QCBOREncode_AddTPositiveBignumToMapSZ() instead

  **Call shape [`QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11507):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3212) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490)

  Source: [qcbor_encode.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2296) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490) · [qcbor_encode.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2298) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_56f5c3d79d6014ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2298 (qcbor: QCBOREncode_AddPositiveBignumToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2298) · [LMX adapter: document.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11490)

- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12416)

  Use QCBOREncode_AddTPositiveBignumToMapN() instead

  **Call shape [`QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12416):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3223) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399)

  Source: [qcbor_encode.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2302) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399) · [qcbor_encode.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2304) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec2badffec5df847).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2304 (qcbor: QCBOREncode_AddPositiveBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2304) · [LMX adapter: document.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12399)

- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11588)

  Use QCBOREncode_AddTRegexToMapSZ() instead

  **Call shape [`QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11588):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
  ```

  **Implementation in header:** [qcbor_encode.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3869) · [LMX adapter: document.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11579)

  Source: [qcbor_encode.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2454) · [LMX adapter: document.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11579) · [qcbor_encode.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2456) · [LMX adapter: document.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11579)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_327e3989f317dfc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2456 (qcbor: QCBOREncode_AddRegexToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2456) · [LMX adapter: document.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11579)

- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12481)

  Use QCBOREncode_AddTRegexToMapN() instead

  **Call shape [`QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12481):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
  ```

  **Implementation in header:** [qcbor_encode.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3877) · [LMX adapter: document.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12472)

  Source: [qcbor_encode.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2460) · [LMX adapter: document.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12472) · [qcbor_encode.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2462) · [LMX adapter: document.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12472)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a71ba1905f96956f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2462 (qcbor: QCBOREncode_AddRegexToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2462) · [LMX adapter: document.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12472)

- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11683)

  Use QCBOREncode_AddSZStringToMapSZ() instead

  **Call shape [`QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11683):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
  ```

  **Implementation in header:** [qcbor_encode.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2787) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674)

  Source: [qcbor_encode.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2242) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674) · [qcbor_encode.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2244) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_054857e7d082c95e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2244 (qcbor: QCBOREncode_AddSZStringToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2244) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674)

- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12567)

  **Call shape [`QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12567):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
  ```

  **Implementation in header:** [qcbor_encode.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2793) · [LMX adapter: document.lm2:12559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12559)

  Source: [qcbor_encode.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-626) · [LMX adapter: document.lm2:12559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12559)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2e8210011507e0c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:626 (qcbor: QCBOREncode_AddSZStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-626) · [LMX adapter: document.lm2:12559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12559)

- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11690)

  **Call shape [`QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11690):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
  ```

  **Implementation in header:** [qcbor_encode.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2778) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674)

  Source: [qcbor_encode.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-623) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_65fc61bb01abb08c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:623 (qcbor: QCBOREncode_AddSZStringToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-623) · [LMX adapter: document.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11674)

- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11704)

  Use QCBOREncode_AddSimpleToMapSZ instead

  **Call shape [`QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11704):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
  ```

  **Implementation in header:** [qcbor_encode.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4050) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695)

  Source: [qcbor_encode.h:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2510) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695) · [qcbor_encode.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2512) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_32bcf6e5b214ea13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2512 (qcbor: QCBOREncode_AddSimpleToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2512) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695)

- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12165)

  **Call shape [`QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12165):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
  ```

  **Implementation in header:** [qcbor_encode.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4058) · [LMX adapter: document.lm2:12157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12157)

  Source: [qcbor_encode.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1633) · [LMX adapter: document.lm2:12157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12157)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bc99b056ae0b42f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1633 (qcbor: QCBOREncode_AddSimpleToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1633) · [LMX adapter: document.lm2:12157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12157)

- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11711)

  **Call shape [`QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11711):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
  ```

  **Implementation in header:** [qcbor_encode.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4041) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695)

  Source: [qcbor_encode.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1628) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_251619d97d4d44b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1628 (qcbor: QCBOREncode_AddSimpleToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1628) · [LMX adapter: document.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11695)

- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12749)

  **Call shape [`QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12749):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3740) · [LMX adapter: document.lm2:12739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12739)

  Source: [qcbor_encode.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1339) · [LMX adapter: document.lm2:12739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12739)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_12c5ac79b6ced970).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1339 (qcbor: QCBOREncode_AddTB64TextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1339) · [LMX adapter: document.lm2:12739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12739)

- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11918)

  **Call shape [`QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11918):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3730) · [LMX adapter: document.lm2:11908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11908)

  Source: [qcbor_encode.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1333) · [LMX adapter: document.lm2:11908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11908)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_04a385c5d41c0474).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1333 (qcbor: QCBOREncode_AddTB64TextToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1333) · [LMX adapter: document.lm2:11908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11908)

- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12757)

  **Call shape [`QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12757):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3795) · [LMX adapter: document.lm2:12739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12739)

  Source: [qcbor_encode.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1372) · [LMX adapter: document.lm2:12739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12739)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f688b0cdb69025f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1372 (qcbor: QCBOREncode_AddTB64URLTextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1372) · [LMX adapter: document.lm2:12739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12739)

- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11926)

  **Call shape [`QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11926):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3785) · [LMX adapter: document.lm2:11908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11908)

  Source: [qcbor_encode.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1366) · [LMX adapter: document.lm2:11908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11908)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4a268222c72eb58e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1366 (qcbor: QCBOREncode_AddTB64URLTextToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1366) · [LMX adapter: document.lm2:11908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11908)

- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12872)

  **Call shape [`QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12872):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3603) · [LMX adapter: document.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12858)

  Source: [qcbor_encode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1266) · [LMX adapter: document.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12858)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9a72ba79a2b5f37e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1266 (qcbor: QCBOREncode_AddTBigFloatBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1266) · [LMX adapter: document.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12858)

- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12041)

  **Call shape [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12041):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3587) · [LMX adapter: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12027)

  Source: [qcbor_encode.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1258) · [LMX adapter: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eb006b3997d8ea59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1258 (qcbor: QCBOREncode_AddTBigFloatBigNumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1258) · [LMX adapter: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12027)

- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12957)

  **Call shape [`QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12957):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3516) · [LMX adapter: document.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12945)

  Source: [qcbor_encode.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1222) · [LMX adapter: document.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12945)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5e8829f96465394a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1222 (qcbor: QCBOREncode_AddTBigFloatToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1222) · [LMX adapter: document.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12945)

- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12126)

  **Call shape [`QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12126):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3505) · [LMX adapter: document.lm2:12114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12114)

  Source: [qcbor_encode.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1215) · [LMX adapter: document.lm2:12114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12114)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_631048c2ebae9c9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1215 (qcbor: QCBOREncode_AddTBigFloatToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1215) · [LMX adapter: document.lm2:12114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12114)

- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12793)

  **Call shape [`QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12793):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3139) · [LMX adapter: document.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12783)

  Source: [qcbor_encode.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-981) · [LMX adapter: document.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12783)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aa0be28e832b35a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:981 (qcbor: QCBOREncode_AddTBinaryUUIDToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-981) · [LMX adapter: document.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12783)

- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11962)

  **Call shape [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11962):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3129) · [LMX adapter: document.lm2:11952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11952)

  Source: [qcbor_encode.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-975) · [LMX adapter: document.lm2:11952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11952)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0fd299e8e665ce3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:975 (qcbor: QCBOREncode_AddTBinaryUUIDToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-975) · [LMX adapter: document.lm2:11952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11952)

- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12910)

  **Call shape [`QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12910):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
  ```

  **Implementation in header:** [qcbor_encode.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2974) · [LMX adapter: document.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12900)

  Source: [qcbor_encode.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-821) · [LMX adapter: document.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12900)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fc5cf2b1b9973869).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:821 (qcbor: QCBOREncode_AddTDateEpochToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-821) · [LMX adapter: document.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12900)

- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12079)

  **Call shape [`QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12079):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
  ```

  **Implementation in header:** [qcbor_encode.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2964) · [LMX adapter: document.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12069)

  Source: [qcbor_encode.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-815) · [LMX adapter: document.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12069)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8e2d4a933906cc86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:815 (qcbor: QCBOREncode_AddTDateEpochToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-815) · [LMX adapter: document.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12069)

- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12887)

  **Call shape [`QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12887):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3962) · [LMX adapter: document.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12877)

  Source: [qcbor_encode.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1491) · [LMX adapter: document.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12877)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_53f42ccb6e963166).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1491 (qcbor: QCBOREncode_AddTDateStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1491) · [LMX adapter: document.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12877)

- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12056)

  **Call shape [`QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12056):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3952) · [LMX adapter: document.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12046)

  Source: [qcbor_encode.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1485) · [LMX adapter: document.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12046)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6f25c1a7900b4275).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1485 (qcbor: QCBOREncode_AddTDateStringToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1485) · [LMX adapter: document.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12046)

- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12924)

  **Call shape [`QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12924):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
  ```

  **Implementation in header:** [qcbor_encode.h:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3031) · [LMX adapter: document.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12914)

  Source: [qcbor_encode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-860) · [LMX adapter: document.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12914)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba5fa92b55736a95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:860 (qcbor: QCBOREncode_AddTDaysEpochToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-860) · [LMX adapter: document.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12914)

- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12093)

  **Call shape [`QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12093):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
  ```

  **Implementation in header:** [qcbor_encode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3021) · [LMX adapter: document.lm2:12083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12083)

  Source: [qcbor_encode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-854) · [LMX adapter: document.lm2:12083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12083)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9e8a656d658d3f65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:854 (qcbor: QCBOREncode_AddTDaysEpochToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-854) · [LMX adapter: document.lm2:12083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12083)

- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12895)

  **Call shape [`QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12895):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4016) · [LMX adapter: document.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12877)

  Source: [qcbor_encode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1534) · [LMX adapter: document.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12877)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2c5c1eb91c14e6ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1534 (qcbor: QCBOREncode_AddTDaysStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1534) · [LMX adapter: document.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12877)

- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12064)

  **Call shape [`QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12064):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4006) · [LMX adapter: document.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12046)

  Source: [qcbor_encode.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1528) · [LMX adapter: document.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12046)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0544e969399f74e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1528 (qcbor: QCBOREncode_AddTDaysStringToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1528) · [LMX adapter: document.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12046)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12854)

  **Call shape [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12854):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3422) · [LMX adapter: document.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12840)

  Source: [qcbor_encode.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1164) · [LMX adapter: document.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12840)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0932281b956ed610).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1164 (qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1164) · [LMX adapter: document.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12840)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12023)

  **Call shape [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12023):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3406) · [LMX adapter: document.lm2:12009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12009)

  Source: [qcbor_encode.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1156) · [LMX adapter: document.lm2:12009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12009)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d48f6656486f4ed6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1156 (qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1156) · [LMX adapter: document.lm2:12009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12009)

- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12941)

  **Call shape [`QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12941):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3332) · [LMX adapter: document.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12929)

  Source: [qcbor_encode.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1121) · [LMX adapter: document.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12929)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd3164b3a6d4b966).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1121 (qcbor: QCBOREncode_AddTDecimalFractionToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1121) · [LMX adapter: document.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12929)

- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12110)

  **Call shape [`QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12110):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3318) · [LMX adapter: document.lm2:12098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12098)

  Source: [qcbor_encode.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1114) · [LMX adapter: document.lm2:12098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12098)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_00bb7e43f37c89d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1114 (qcbor: QCBOREncode_AddTDecimalFractionToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1114) · [LMX adapter: document.lm2:12098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12098)

- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12807)

  **Call shape [`QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12807):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
  ```

  **Implementation in header:** [qcbor_encode.h:3908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3908) · [LMX adapter: document.lm2:12797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12797)

  Source: [qcbor_encode.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1450) · [LMX adapter: document.lm2:12797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12797)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b9eb0d9d2734316d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1450 (qcbor: QCBOREncode_AddTMIMEDataToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1450) · [LMX adapter: document.lm2:12797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12797)

- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11976)

  **Call shape [`QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11976):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
  ```

  **Implementation in header:** [qcbor_encode.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3898) · [LMX adapter: document.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11966)

  Source: [qcbor_encode.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1444) · [LMX adapter: document.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11966)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cc7195ca69a186e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1444 (qcbor: QCBOREncode_AddTMIMEDataToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1444) · [LMX adapter: document.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11966)

- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12771)

  **Call shape [`QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12771):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3256) · [LMX adapter: document.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12761)

  Source: [qcbor_encode.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1060) · [LMX adapter: document.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12761)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_830f5bc244fe9a88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1060 (qcbor: QCBOREncode_AddTNegativeBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1060) · [LMX adapter: document.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12761)

- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11940)

  **Call shape [`QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11940):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3246) · [LMX adapter: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11930)

  Source: [qcbor_encode.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1054) · [LMX adapter: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea6b018e598b18a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1054 (qcbor: QCBOREncode_AddTNegativeBignumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1054) · [LMX adapter: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11930)

- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12779)

  **Call shape [`QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12779):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3196) · [LMX adapter: document.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12761)

  Source: [qcbor_encode.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1020) · [LMX adapter: document.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12761)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9798afdfb6834e41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1020 (qcbor: QCBOREncode_AddTPositiveBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1020) · [LMX adapter: document.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12761)

- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11948)

  **Call shape [`QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11948):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3186) · [LMX adapter: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11930)

  Source: [qcbor_encode.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1014) · [LMX adapter: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_acf9068428c074a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1014 (qcbor: QCBOREncode_AddTPositiveBignumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1014) · [LMX adapter: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11930)

- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12821)

  **Call shape [`QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12821):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
  ```

  **Implementation in header:** [qcbor_encode.h:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3853) · [LMX adapter: document.lm2:12811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12811)

  Source: [qcbor_encode.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1404) · [LMX adapter: document.lm2:12811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12811)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_61a5a3fc23665851).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1404 (qcbor: QCBOREncode_AddTRegexToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1404) · [LMX adapter: document.lm2:12811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12811)

- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11990)

  **Call shape [`QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11990):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
  ```

  **Implementation in header:** [qcbor_encode.h:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3843) · [LMX adapter: document.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11980)

  Source: [qcbor_encode.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1398) · [LMX adapter: document.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11980)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5460369e61ce1a73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1398 (qcbor: QCBOREncode_AddTRegexToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1398) · [LMX adapter: document.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11980)

- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12835)

  **Call shape [`QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12835):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
  ```

  **Implementation in header:** [qcbor_encode.h:3685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3685) · [LMX adapter: document.lm2:12825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12825)

  Source: [qcbor_encode.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1307) · [LMX adapter: document.lm2:12825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12825)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cf888e74f3f54918).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1307 (qcbor: QCBOREncode_AddTURIToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1307) · [LMX adapter: document.lm2:12825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12825)

- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12004)

  **Call shape [`QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12004):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
  ```

  **Implementation in header:** [qcbor_encode.h:3675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3675) · [LMX adapter: document.lm2:11994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11994)

  Source: [qcbor_encode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1301) · [LMX adapter: document.lm2:11994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11994)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9d8366878588873).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1301 (qcbor: QCBOREncode_AddTURIToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1301) · [LMX adapter: document.lm2:11994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11994)

- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11601)

  Use QCBOREncode_AddTextToMapSZ() instead

  **Call shape [`QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11601):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
  ```

  **Implementation in header:** [qcbor_encode.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2756) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592)

  Source: [qcbor_encode.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2238) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592) · [qcbor_encode.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2240) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c0e5a0811fc63ad3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2240 (qcbor: QCBOREncode_AddTextToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2240) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592)

- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12493)

  **Call shape [`QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12493):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
  ```

  **Implementation in header:** [qcbor_encode.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2762) · [LMX adapter: document.lm2:12485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12485)

  Source: [qcbor_encode.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-608) · [LMX adapter: document.lm2:12485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12485)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e0d69865a7ced0e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:608 (qcbor: QCBOREncode_AddTextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-608) · [LMX adapter: document.lm2:12485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12485)

- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11608)

  **Call shape [`QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11608):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
  ```

  **Implementation in header:** [qcbor_encode.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2747) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592)

  Source: [qcbor_encode.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-605) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4e8ea98c25ae7037).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:605 (qcbor: QCBOREncode_AddTextToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-605) · [LMX adapter: document.lm2:11592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11592)

- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11896)

  Use QCBOREncode_AddUInt64ToMapSZ() instead

  **Call shape [`QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11896):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2725) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887)

  Source: [qcbor_encode.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2234) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887) · [qcbor_encode.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2236) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2a7477cfbf939be3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2236 (qcbor: QCBOREncode_AddUInt64ToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2236) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887)

- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12734)

  **Call shape [`QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12734):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2731) · [LMX adapter: document.lm2:12726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12726)

  Source: [qcbor_encode.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-560) · [LMX adapter: document.lm2:12726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12726)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c53bdad16b9fc2a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:560 (qcbor: QCBOREncode_AddUInt64ToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-560) · [LMX adapter: document.lm2:12726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12726)

- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11903)

  **Call shape [`QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11903):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2716) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887)

  Source: [qcbor_encode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-557) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b096d533959ae064).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:557 (qcbor: QCBOREncode_AddUInt64ToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-557) · [LMX adapter: document.lm2:11887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11887)

- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11621)

  Use QCBOREncode_AddTURIToMapSZ() instead

  **Call shape [`QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11621):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
  ```

  **Implementation in header:** [qcbor_encode.h:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3701) · [LMX adapter: document.lm2:11612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11612)

  Source: [qcbor_encode.h:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2414) · [LMX adapter: document.lm2:11612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11612) · [qcbor_encode.h:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2416) · [LMX adapter: document.lm2:11612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11612)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_12547a8e4ecf438f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2416 (qcbor: QCBOREncode_AddURIToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2416) · [LMX adapter: document.lm2:11612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11612)

- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12506)

  Use QCBOREncode_AddTURIToMapN() instead

  **Call shape [`QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12506):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
  ```

  **Implementation in header:** [qcbor_encode.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3709) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497)

  Source: [qcbor_encode.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2418) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497) · [qcbor_encode.h:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2420) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dd9b9a85a45f2216).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2420 (qcbor: QCBOREncode_AddURIToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2420) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12497)

- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11382)

  Use QCBOREncode_AddUndefToMapSZ() instead

  **Call shape [`QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11382):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4139) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2506) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2508) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_85a1eb30673ab3bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2508 (qcbor: QCBOREncode_AddUndefToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2508) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12316)

  **Call shape [`QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12316):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4145) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1603) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ac918d3a4ad4e8a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1603 (qcbor: QCBOREncode_AddUndefToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1603) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11388)

  **Call shape [`QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11388):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4132) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1600) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_084b8200a1c96fcd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1600 (qcbor: QCBOREncode_AddUndefToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1600) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11395)

  Use QCBOREncode_BstrWrapInMapSZ() instead

  **Call shape [`QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11395):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4304) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2534) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2536) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_900b5474c33caa54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2536 (qcbor: QCBOREncode_BstrWrapInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2536) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12322)

  **Call shape [`QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12322):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4310) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1883) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f4d41619faf0b2ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1883 (qcbor: QCBOREncode_BstrWrapInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1883) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11401)

  **Call shape [`QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11401):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4297) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1880) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_256893b4f4da49a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1880 (qcbor: QCBOREncode_BstrWrapInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1880) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14180)

  Close an open array.

  **Call shape [`QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14180):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_TOO_MANY_CLOSES will be returned when QCBOREncode_Finish()
  is called.

  If this is called and it is not an array that is currently open,
  QCBOR_ERR_CLOSE_MISMATCH will be returned when
  QCBOREncode_Finish() is called.

  </details>

  **Implementation in header:** [qcbor_encode.h:4180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4180) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1681) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1703) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d33c3a9638e20e49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1703 (qcbor: QCBOREncode_CloseArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1703) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14187)

  Close an open indefinite length array.

  **Call shape [`QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14187):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4248) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1795) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1804) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7211e07611f448e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1804 (qcbor: QCBOREncode_CloseArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1804) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13057)

  **Call shape [`QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13057):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
  ```

  **Implementation in header:** [qcbor_encode.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4317) · [LMX adapter: document.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13051)

  Source: [qcbor_encode.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1925) · [LMX adapter: document.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13051)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c615c401475ca0bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1925 (qcbor: QCBOREncode_CloseBstrWrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1925) · [LMX adapter: document.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13051)

- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L12996)

  Close a wrapping bstr.

  **Call shape [`QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L12996):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
  ```

  **C implementation:** [qcbor_encode.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-926)

  Source: [qcbor_encode.h:1886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1886) · [LMX adapter: document.lm2:12975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12975) · [qcbor_encode.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1922) · [LMX adapter: document.lm2:12975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12975)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0ae4a9b3b9e4e298).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1922 (qcbor: QCBOREncode_CloseBstrWrap2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1922) · [LMX adapter: document.lm2:12975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12975)

- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13087)

  Close out a byte string written directly to encoded output.

  **Call shape [`QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13087):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
  ```

  **C implementation:** [qcbor_encode.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1019)

  Source: [qcbor_encode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-936) · [LMX adapter: document.lm2:13077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13077) · [qcbor_encode.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-951) · [LMX adapter: document.lm2:13077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13077)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_260e624667ba42cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:951 (qcbor: QCBOREncode_CloseBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-951) · [LMX adapter: document.lm2:13077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13077)

- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14196)

  Close an open map.

  **Call shape [`QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14196):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_TOO_MANY_CLOSES will be returned when
  QCBOREncode_Finish() is called.

  If this is called and it is not a map that is currently open,
  QCBOR_ERR_CLOSE_MISMATCH will be returned when
  QCBOREncode_Finish() is called.

  </details>

  **Implementation in header:** [qcbor_encode.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4213) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1749) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1770) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_87056016a159aa6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1770 (qcbor: QCBOREncode_CloseMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1770) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14203)

  Close an open indefinite length map.

  **Call shape [`QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14203):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4284) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1831) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1840) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f75c89fbe4b39e21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1840 (qcbor: QCBOREncode_CloseMapIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1840) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14210)

  Indicates that the next items added are in an array.

  **Call shape [`QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14210):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOREncode_AddXxx() functions to add the items that go into the
  array. Then call QCBOREncode_CloseArray() when all items have been
  added. The data items in the array can be of any type and can be of
  mixed types.

  Nesting of arrays and maps is allowed and supported just by calling
  QCBOREncode_OpenArray() again before calling
  QCBOREncode_CloseArray().  While CBOR has no limit on nesting, this
  implementation does in order to keep it smaller and simpler.  The
  limit is `QCBOR_MAX_ARRAY_NESTING`. This is the max number of
  times this can be called without calling
  QCBOREncode_CloseArray(). QCBOREncode_Finish() will return
  QCBOR_ERR_ARRAY_NESTING_TOO_DEEP when it is called as this
  function just sets an error state and returns no value when this
  occurs.

  If you try to add more than `QCBOR_MAX_ITEMS_IN_ARRAY` items to
  a single array or map, `QCBOR_ERR_ARRAY_TOO_LONG` will be
  returned when QCBOREncode_Finish() is called.

  An array itself must have a label if it is being added to a map.
  Note that array elements do not have labels (but map elements do).

  An array itself may be tagged by calling QCBOREncode_AddTag()
  before this call.

  </details>

  **Implementation in header:** [qcbor_encode.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4153) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1638) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1672) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b0e45de2f7f5a22f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1672 (qcbor: QCBOREncode_OpenArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1672) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  <a id="scenario-more_data_qcbor_array"></a>
  **Write and read a CBOR array with QCBOR**

  CBOR is a binary format for structured data. Encode [7, -2] into a caller-owned buffer and pass the resulting byte range to the decoder.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_qcbor.lm2"

  QcborArray:
      return: int
      run:
          [32]uint8_t: bytes
          document\binary\qcbor\UsefulBuf: storage
          storage\ptr := @bytes[0]
          storage\len := 32
          document\binary\qcbor\UsefulBufC: encoded
          document\binary\qcbor\QCBOREncodeContext: encoder
          document\binary\qcbor\QCBORDecodeContext: decoder
          int64_t: first := 0
          int64_t: second := 0
          document\binary\QCBOREncode_Init(@encoder, storage)
          document\binary\QCBOREncode_OpenArray(@encoder)
          document\binary\QCBOREncode_AddInt64(@encoder, 7)
          document\binary\QCBOREncode_AddInt64(@encoder, -2)
          document\binary\QCBOREncode_CloseArray(@encoder)
          Standard\assert(document\binary\QCBOREncode_Finish(@encoder, @encoded) = QcborNative\QCBOR_SUCCESS())
          Standard\assert(encoded\len = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
          document\binary\QCBORDecode_Init(@decoder, encoded, QcborNative\QCBOR_DECODE_MODE_NORMAL())
          document\binary\QCBORDecode_EnterArray(@decoder, 0)
          document\binary\QCBORDecode_GetInt64(@decoder, @first)
          document\binary\QCBORDecode_GetInt64(@decoder, @second)
          document\binary\QCBORDecode_ExitArray(@decoder)
          Standard\assert(document\binary\QCBORDecode_Finish(@decoder) = QcborNative\QCBOR_SUCCESS() && first = 7 && second = -2)
          Standard\puts("QCBOR array: 7, -2; 3 bytes")
          return: 0
  ```

  The canonical representation is three bytes: 82 07 21. Check both values and successful completion after leaving the array.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.lm3&lang=en&ref=main#line-1)

- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11408)

  Use QCBOREncode_OpenArrayInMapSZ() instead

  **Call shape [`QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11408):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4166) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2516) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2518) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2e086e284890ef6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2518 (qcbor: QCBOREncode_OpenArrayInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2518) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12328)

  **Call shape [`QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12328):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4173) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1678) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_23e24a24707fa930).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1678 (qcbor: QCBOREncode_OpenArrayInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1678) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11414)

  **Call shape [`QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11414):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4159) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1675) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_228fb5fe1e89db6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1675 (qcbor: QCBOREncode_OpenArrayInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1675) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14218)

  Indicates that the next items added are in an indefinite length array.

  **Call shape [`QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14218):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4219) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1773) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1784) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0c95333196e102bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1784 (qcbor: QCBOREncode_OpenArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1784) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11421)

  Use QCBOREncode_OpenArrayIndefiniteLengthInMapSZ() instead

  **Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11421):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4233) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2524) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2526) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_15d20460473dbe26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2526 (qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2526) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12334)

  **Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12334):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4240) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1791) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_608b0c7f1bef3437).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1791 (qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1791) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11427)

  **Call shape [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11427):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4225) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1787) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1f07b21e5bb87a3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1787 (qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1787) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L13019)

  Set up to write a byte string value directly to encoded output.

  **Call shape [`QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L13019):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function for opening a byte string. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-998)

  Source: [qcbor_encode.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-994) · [qcbor_encode.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-891) · [LMX adapter: document.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13001)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0b32c8334303ff3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:923 (qcbor: QCBOREncode_OpenBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-923) · [LMX adapter: document.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13001)

- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12721)

  **Call shape [`QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12721):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
  ```

  **Implementation in header:** [qcbor_encode.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3082) · [LMX adapter: document.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12713)

  Source: [qcbor_encode.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-931) · [LMX adapter: document.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12713)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d3d3fc87c4e65db8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:931 (qcbor: QCBOREncode_OpenBytesInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-931) · [LMX adapter: document.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12713)

- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11882)

  **Call shape [`QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11882):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
  ```

  **Implementation in header:** [qcbor_encode.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3073) · [LMX adapter: document.lm2:11874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11874)

  Source: [qcbor_encode.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-926) · [LMX adapter: document.lm2:11874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11874)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8a360af2297c9be3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:926 (qcbor: QCBOREncode_OpenBytesInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-926) · [LMX adapter: document.lm2:11874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11874)

- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14229)

  Indicates that the next items added are in a map.

  **Call shape [`QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14229):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  InMap for adding items to maps with string labels and one that
  ends with `InMapN` that is for adding with integer labels.

  RFC 8949 uses the term "key" instead of "label".

  If you wish to use map labels that are neither integer labels nor
  text strings, then just call the QCBOREncode_AddXxx() function
  explicitly to add the label. Then call it again to add the value.

  See the [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html)
  for a lot more information on creating maps.

  </details>

  **Implementation in header:** [qcbor_encode.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4187) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1708) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1740) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51161fbcc30cd078).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1740 (qcbor: QCBOREncode_OpenMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1740) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11434)

  Use QCBOREncode_OpenMapInMapSZ() instead

  **Call shape [`QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11434):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4200) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2520) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2522) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_869021cfab6248c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2522 (qcbor: QCBOREncode_OpenMapInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2522) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12340)

  **Call shape [`QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12340):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4206) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1746) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_57fefece97acf1b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1746 (qcbor: QCBOREncode_OpenMapInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1746) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11440)

  **Call shape [`QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11440):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4193) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1743) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fca7b389d6e51444).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1743 (qcbor: QCBOREncode_OpenMapInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1743) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14237)

  Indicates that the next items added are in an indefinite length map.

  **Call shape [`QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14237):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
  ```

  <a id="worked-capi_f5c16c4e87434922"></a>
  **LMX example · `QCBOREncode_OpenMapIndefiniteLength`**

  Call `QCBOREncode_OpenMapIndefiniteLength` only after a settings change.

  ```lm2
  if: settingsChanged
      document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(pCtx)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [qcbor_encode.h:4255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4255) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1807) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1818) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5c16c4e87434922).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1818 (qcbor: QCBOREncode_OpenMapIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1818) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11447)

  Use QCBOREncode_OpenMapIndefiniteLengthInMapSZ() instead

  **Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11447):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4269) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2529) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362) · [qcbor_encode.h:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2531) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_85f142e38ab6e7cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2531 (qcbor: QCBOREncode_OpenMapIndefiniteLengthInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2531) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12346)

  **Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12346):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4276) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  Source: [qcbor_encode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1825) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6e90be68541a1f51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1825 (qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1825) · [LMX adapter: document.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12304)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11453)

  **Call shape [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11453):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_encode.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4261) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  Source: [qcbor_encode.h:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1821) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aaadf5865a951636).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1821 (qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1821) · [LMX adapter: document.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11362)

- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13151)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13151):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
  ```

  **C implementation:** [qcbor_encode.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-915)

  Source: [qcbor_encode.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2591) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144) · [qcbor_encode.h:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2593) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6f3c03d3c34312da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2593 (qcbor: QCBOREncode_Private_CloseMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2593) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13158)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13158):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  **C implementation:** [qcbor_encode.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1042)

  Source: [qcbor_encode.h:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2597) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144) · [qcbor_encode.h:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2599) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_406f978d99005a8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2599 (qcbor: QCBOREncode_Private_CloseMapOrArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2599) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13165)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13165):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
  ```

  **C implementation:** [qcbor_encode.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-752)

  Source: [qcbor_encode.h:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2579) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144) · [qcbor_encode.h:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2581) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fd49c6f2eb2ab14c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2581 (qcbor: QCBOREncode_Private_OpenMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2581) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13172)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13172):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  **C implementation:** [qcbor_encode.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-797)

  Source: [qcbor_encode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2585) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144) · [qcbor_encode.h:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2587) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_44627be16f57cc3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2587 (qcbor: QCBOREncode_Private_OpenMapOrArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2587) · [LMX adapter: document.lm2:13144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13144)

- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15683)

  Closes the CBOR container (array or map) provided by `containerEncoder` and updates the CBOR stream provided by `encoder.` Both parameters must be the same as were passed to cbor_encoder_create_array() or cbor_encoder_create_map().

  **Call shape [`cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15683):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Since version 0.5, this function verifies that the number of items (or pairs
  of items, in the case of a map) was correct. It is no longer necessary to call
  cbor_encoder_close_container_checked() instead.

  sa: cbor_encoder_create_array(), cbor_encoder_create_map()

  </details>

  **C implementation:** [cborencoder.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-580)

  Source: [cborencoder.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-568) · [cbor.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-272) · [LMX adapter: document.lm2:15673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ff38cfdaaceea25a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:272 (tinycbor: cbor_encoder_close_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-272) · [LMX adapter: document.lm2:15673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)

- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15689)

  **Call shape [`cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15689):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated:

  Closes the CBOR container (array or map) provided by `containerEncoder` and
  updates the CBOR stream provided by `encoder.` Both parameters must be the
  same as were passed to cbor_encoder_create_array() or
  cbor_encoder_create_map().

  Prior to version 0.5, cbor_encoder_close_container() did not check the
  number of items added. Since that version, it does and now
  cbor_encoder_close_container_checked() is no longer needed.

  sa: cbor_encoder_create_array(), cbor_encoder_create_map()

  </details>

  **C implementation:** [cborencoder_close_container_checked.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=en#line-48)

  Source: [cborencoder_close_container_checked.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=en#line-34) · [cbor.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-273) · [LMX adapter: document.lm2:15673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_3be371876f420812).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:273 (tinycbor: cbor_encoder_close_container_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-273) · [LMX adapter: document.lm2:15673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)

- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1952)

  Writes an array to the backend.

  **Call shape [`cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1952):**

  ```lm2
  document\binary\cmp\cmp_write_array(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1292)

  Source: [cmp.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-220) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-221) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_798f82f9d92ebb39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:221 (cmp: cmp_write_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-221) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

  <a id="scenario-more_data_cmp_messagepack"></a>
  **Write and read a MessagePack array**

  Store an array containing integer -7 and string ok in MessagePack’s compact format. Three small callbacks connect cmp to an ordinary C file stream.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/archives_cmp.lm2"

  CmpMessagepack:
      return: int
      run:
          @Standard\File: file := Standard\tmpfile()
          document\binary\cmp\cmp_ctx_t: writer
          document\binary\cmp\cmp_ctx_t: reader
          uint32_t: count := 0
          uint32_t: capacity := 8
          int32_t: number := 0
          [8]char: text
          Standard\assert(file != 0)
          document\binary\cmp_init(@writer, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
          Standard\assert(document\binary\cmp_write_array(@writer, 2))
          Standard\assert(document\binary\cmp_write_integer(@writer, -7))
          Standard\assert(document\binary\cmp_write_str(@writer, "ok", 2))
          Standard\rewind(file)
          document\binary\cmp_init(@reader, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
          Standard\assert(document\binary\cmp_read_array(@reader, @count) && count = 2)
          Standard\assert(document\binary\cmp_read_int(@reader, @number) && number = -7)
          Standard\assert(document\binary\cmp_read_str(@reader, @text[0], @capacity) && capacity = 2 && Standard\strcmp(@text[0], "ok") = 0)
          Standard\assert(Standard\fclose(file) = 0)
          Standard\puts("MessagePack: [-7, ok]")
          return: 0
  ```

  Reading back checks the array length, integer and string. The string read accepts buffer capacity and replaces it with the actual length excluding the terminating zero.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.lm3&lang=en&ref=main#line-1)

- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1903)

  **Call shape [`cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1903):**

  ```lm2
  document\binary\cmp\cmp_write_array16(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1266)

  Source: [cmp.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-439) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_aa08e38259e058c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:439 (cmp: cmp_write_array16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-439) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1959)

  **Call shape [`cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1959):**

  ```lm2
  document\binary\cmp\cmp_write_array32(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1279)

  Source: [cmp.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-440) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c7c04a6f37dcd583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:440 (cmp: cmp_write_array32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-440) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `uPos` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uTagRequirement` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12664)

  Use QCBOREncode_AddTBigFloat() instead

  **Call shape [`QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12664):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3527) · [LMX adapter: document.lm2:12655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12655)

  Source: [qcbor_encode.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2366) · [LMX adapter: document.lm2:12655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12655) · [qcbor_encode.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2368) · [LMX adapter: document.lm2:12655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12655)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8c3310b3d1c98fb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2368 (qcbor: QCBOREncode_AddBigFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2368) · [LMX adapter: document.lm2:12655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12655)

- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11346)

  Use QCBOREncode_AddTBigFloatBigNum() instead

  **Call shape [`QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11346):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3620) · [LMX adapter: document.lm2:11335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11335)

  Source: [qcbor_encode.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2386) · [LMX adapter: document.lm2:11335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11335) · [qcbor_encode.h:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2388) · [LMX adapter: document.lm2:11335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11335)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8db36298ed9b31f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2388 (qcbor: QCBOREncode_AddBigFloatBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2388) · [LMX adapter: document.lm2:11335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11335)

- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L12970)

  Add a standard Boolean.

  **Call shape [`QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L12970):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
  ```

  **Implementation in header:** [qcbor_encode.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4068) · [LMX adapter: document.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12962)

  Source: [qcbor_encode.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1540) · [LMX adapter: document.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12962) · [qcbor_encode.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1551) · [LMX adapter: document.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12962)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8163573b9a7410f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1551 (qcbor: QCBOREncode_AddBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1551) · [LMX adapter: document.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12962)

- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12651)

  Use QCBOREncode_AddTDecimalFraction() instead

  **Call shape [`QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12651):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3346) · [LMX adapter: document.lm2:12642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12642)

  Source: [qcbor_encode.h:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2323) · [LMX adapter: document.lm2:12642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12642) · [qcbor_encode.h:2325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2325) · [LMX adapter: document.lm2:12642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12642)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_de03b68b2e90f32d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2325 (qcbor: QCBOREncode_AddDecimalFraction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2325) · [LMX adapter: document.lm2:12642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12642)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11331)

  Use QCBOREncode_AddTDecimalFractionBigNum() instead

  **Call shape [`QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11331):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Implementation in header:** [qcbor_encode.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3438) · [LMX adapter: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11320)

  Source: [qcbor_encode.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2343) · [LMX adapter: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11320) · [qcbor_encode.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2345) · [LMX adapter: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11320)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_67abd936248ab31a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2345 (qcbor: QCBOREncode_AddDecimalFractionBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2345) · [LMX adapter: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11320)

- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12255)

  Add a double-precision floating-point number to the encoded output.

  **Call shape [`QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12255):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2831) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235)

  Source: [qcbor_encode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-630) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235) · [qcbor_encode.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-667) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_22e9f0f1c56f8760).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:667 (qcbor: QCBOREncode_AddDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-667) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235)

- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12264)

  Add a double-precision floating-point number without preferred encoding.

  **Call shape [`QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12264):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2814) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235)

  Source: [qcbor_encode.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-699) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235) · [qcbor_encode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-714) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_44f541a9cdb257ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:714 (qcbor: QCBOREncode_AddDoubleNoPreferred)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-714) · [LMX adapter: document.lm2:12235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12235)

- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12279)

  Add a single-precision floating-point number to the encoded output.

  **Call shape [`QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12279):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2866) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269)

  Source: [qcbor_encode.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-676) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269) · [qcbor_encode.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-690) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_599b14a0d22fed9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:690 (qcbor: QCBOREncode_AddFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-690) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269)

- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12288)

  Add a single-precision floating-point number without preferred encoding.

  **Call shape [`QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12288):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
  ```

  **Implementation in header:** [qcbor_encode.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2822) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269)

  Source: [qcbor_encode.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-723) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269) · [qcbor_encode.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-738) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f8379f8076741be0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:738 (qcbor: QCBOREncode_AddFloatNoPreferred)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-738) · [LMX adapter: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12269)

- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12373)

  Add a signed 64-bit integer to the encoded output.

  **Call shape [`QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12373):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
  ```

  **C implementation:** [qcbor_encode.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-585)

  Source: [qcbor_encode.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-489) · [LMX adapter: document.lm2:12350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12350) · [qcbor_encode.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-530) · [LMX adapter: document.lm2:12350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12350)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7d4a38de93f55aba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:530 (qcbor: QCBOREncode_AddInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-530) · [LMX adapter: document.lm2:12350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12350)

- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11201)

  Use QCBOREncode_AddTNegativeBignum() instead

  **Call shape [`QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11201):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3266) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

  Source: [qcbor_encode.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2308) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194) · [qcbor_encode.h:2310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2310) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3ae51b14838e83af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2310 (qcbor: QCBOREncode_AddNegativeBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2310) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11208)

  Use QCBOREncode_AddTPositiveBignum() instead

  **Call shape [`QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11208):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
  ```

  **Implementation in header:** [qcbor_encode.h:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3206) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

  Source: [qcbor_encode.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2292) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194) · [qcbor_encode.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2294) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e9d11a8d13690ba7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2294 (qcbor: QCBOREncode_AddPositiveBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2294) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13452)

  Add a big floating-point number to the encoded output.

  **Call shape [`QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13452):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.
  INT64_MAX for both encoding and decoding (CBOR allows @c
  -UINT64_MAX to `UINT64_MAX`, but this implementation doesn't
  support this range to reduce code size and interface complexity a
  little).

  Preferred serialization is used when the mantissa or exponent are
  integers, thus they will be encoded in the smallest number of bytes.

  This can also be used to represent floating-point numbers in
  environments that don't support IEEE 754.

  See `expAndMantissa` for decoded representation.

  </details>

  **Implementation in header:** [qcbor_encode.h:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3485) · [LMX adapter: document.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13435)

  Source: [qcbor_encode.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1171) · [LMX adapter: document.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13435) · [qcbor_encode.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1209) · [LMX adapter: document.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13435)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b7ba66835d6933f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1209 (qcbor: QCBOREncode_AddTBigFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1209) · [LMX adapter: document.lm2:13435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13435)

- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13335)

  Add a big floating-point number with a big number mantissa to the encoded output.

  **Call shape [`QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13335):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3566) · [LMX adapter: document.lm2:13319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13319)

  Source: [qcbor_encode.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1229) · [LMX adapter: document.lm2:13319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13319) · [qcbor_encode.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1251) · [LMX adapter: document.lm2:13319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13319)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6ed93b9ce87ba9bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1251 (qcbor: QCBOREncode_AddTBigFloatBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1251) · [LMX adapter: document.lm2:13319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13319)

- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13431)

  Add a decimal fraction to the encoded output.

  **Call shape [`QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13431):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.
  INT64_MAX for both encoding and decoding (CBOR allows
  -UINT64_MAX to `UINT64_MAX`, but this implementation doesn't
  support this range to reduce code size and interface complexity a
  little).

  Preferred serialization is used when the mantissa or exponent are
  integers, thus they will be encoded in the smallest number of bytes.

  See also QCBOREncode_AddTDecimalFractionBigNum() for a decimal
  fraction with arbitrarily large precision and
  QCBOREncode_AddTBigFloat().

  There is no representation of positive or negative infinity or NaN
  (Not a Number). Use QCBOREncode_AddDouble() to encode them.

  See `expAndMantissa` for decoded representation.

  </details>

  **Implementation in header:** [qcbor_encode.h:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3298) · [LMX adapter: document.lm2:13415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13415)

  Source: [qcbor_encode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1067) · [LMX adapter: document.lm2:13415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13415) · [qcbor_encode.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1108) · [LMX adapter: document.lm2:13415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13415)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5541db1b82b5e91a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1108 (qcbor: QCBOREncode_AddTDecimalFraction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1108) · [LMX adapter: document.lm2:13415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13415)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13315)

  Add a decimal fraction with a big number mantissa to the encoded output.

  **Call shape [`QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13315):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3385) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

  Source: [qcbor_encode.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1128) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298) · [qcbor_encode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1149) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_36cba87e48d12ce3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1149 (qcbor: QCBOREncode_AddTDecimalFractionBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1149) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13298)

- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13224)

  Add a negative big number to the encoded output.

  **Call shape [`QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13224):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.
  BigNumber makes up an aribtrary precision integer in
  network/big-endian byte order.  The first byte is the most
  significant.

  It is encoded as CBOR major type 2, a binary string, possibly with
  tag `CBOR_TAG_NEG_BIGNUM`. See [RFC 8949 section 3.4.3]
  (https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). No
  processing, such as removal of leading zeros or the required offset
  of 1 for negative values, is perfomed.

  RFC 8949 preferred serialization requires big numbers that
  will fit in integers be encoded as integers. That is NOT
  performed.

  </details>

  **Implementation in header:** [qcbor_encode.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3235) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215)

  Source: [qcbor_encode.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1026) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215) · [qcbor_encode.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1049) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_469a5eb2fc0558ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1049 (qcbor: QCBOREncode_AddTNegativeBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1049) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215)

- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13232)

  Add a positive big number to the encoded output.

  **Call shape [`QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13232):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.
  BigNumber makes up an aribtrary precision integer in
  network/big-endian byte order.  The first byte is the most
  significant.

  It is encoded as CBOR major type 2, a binary string, possibly with
  tag `CBOR_TAG_POS_BIGNUM`. See [RFC 8949 section 3.4.3]
  (https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). No
  processing, such as removal of leading zeros, is perfomed.

  RFC 8949 preferred serialization requires big numbers that
  will fit in integers be encoded as integers. That is NOT
  performed.

  </details>

  **Implementation in header:** [qcbor_encode.h:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3175) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215)

  Source: [qcbor_encode.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-987) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215) · [qcbor_encode.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1009) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5c76516daae9f2c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1009 (qcbor: QCBOREncode_AddTPositiveBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1009) · [LMX adapter: document.lm2:13215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13215)

- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13100)

  Add an unsigned 64-bit integer to the encoded output.

  **Call shape [`QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13100):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  INT64_MAX and smaller than `UINT64_MAX.` Otherwise
  QCBOREncode_AddInt64() will work fine.

  Error handling is the same as for QCBOREncode_AddInt64().

  </details>

  **Implementation in header:** [qcbor_encode.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2709) · [LMX adapter: document.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13092)

  Source: [qcbor_encode.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-539) · [LMX adapter: document.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13092) · [qcbor_encode.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-554) · [LMX adapter: document.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13092)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bfb5b767ddb4cd21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:554 (qcbor: QCBOREncode_AddUInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-554) · [LMX adapter: document.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13092)

- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L12139)

  Semi-private function for adding a double with preferred encoding. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L12139):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Semi-private method to add a double using preferred encoding.

  </details>

  **C implementation:** [qcbor_encode.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-653)

  Source: [qcbor_encode.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-643) · [qcbor_encode.h:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2569) · [LMX adapter: document.lm2:12131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12131)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a8b3ab26eaa1c3a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2571 (qcbor: QCBOREncode_Private_AddPreferredDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2571) · [LMX adapter: document.lm2:12131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12131)

- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L12152)

  Semi-private function for adding a float with preferred encoding. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L12152):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Semi-private method to add a float using preferred encoding.

  </details>

  **C implementation:** [qcbor_encode.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-670)

  Source: [qcbor_encode.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-660) · [qcbor_encode.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2574) · [LMX adapter: document.lm2:12144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_26edc01e051e9057).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2576 (qcbor: QCBOREncode_Private_AddPreferredFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2576) · [LMX adapter: document.lm2:12144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12144)

- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13708)

  Append a `double` to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13708):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
  ```

  **Implementation in header:** [UsefulBuf.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2234) · [LMX adapter: document.lm2:13700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13700)

  Source: [UsefulBuf.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1235) · [LMX adapter: document.lm2:13700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13700) · [UsefulBuf.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1246) · [LMX adapter: document.lm2:13700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13700)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_43b50ed29bf0b49d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1246 (qcbor: UsefulOutBuf_AppendDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1246) · [LMX adapter: document.lm2:13700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13700)

- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13737)

  Append a `float` to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13737):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
  ```

  **Implementation in header:** [UsefulBuf.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2227) · [LMX adapter: document.lm2:13729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13729)

  Source: [UsefulBuf.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1220) · [LMX adapter: document.lm2:13729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13729) · [UsefulBuf.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1231) · [LMX adapter: document.lm2:13729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13729)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_92ff907c5b7ee3e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1231 (qcbor: UsefulOutBuf_AppendFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1231) · [LMX adapter: document.lm2:13729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13729)

- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13795)

  Append an integer to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13795):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
  ```

  **Implementation in header:** [UsefulBuf.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2206) · [LMX adapter: document.lm2:13786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13786)

  Source: [UsefulBuf.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1174) · [LMX adapter: document.lm2:13786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13786) · [UsefulBuf.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1185) · [LMX adapter: document.lm2:13786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13786)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_020a5200f25c469d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1185 (qcbor: UsefulOutBuf_AppendUint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1185) · [LMX adapter: document.lm2:13786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13786)

- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13825)

  Append an integer to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13825):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
  ```

  **Implementation in header:** [UsefulBuf.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2212) · [LMX adapter: document.lm2:13816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13816)

  Source: [UsefulBuf.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1189) · [LMX adapter: document.lm2:13816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13816) · [UsefulBuf.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1200) · [LMX adapter: document.lm2:13816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13816)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a5e96707dee58d99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1200 (qcbor: UsefulOutBuf_AppendUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1200) · [LMX adapter: document.lm2:13816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13816)

- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13855)

  Append an integer to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13855):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
  ```

  **Implementation in header:** [UsefulBuf.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2219) · [LMX adapter: document.lm2:13846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13846)

  Source: [UsefulBuf.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1204) · [LMX adapter: document.lm2:13846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13846) · [UsefulBuf.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1215) · [LMX adapter: document.lm2:13846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13846)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_43f3c6950eea39d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1215 (qcbor: UsefulOutBuf_AppendUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1215) · [LMX adapter: document.lm2:13846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13846)

- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13724)

  Insert a `double` into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13724):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2162) · [LMX adapter: document.lm2:13713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13713)

  Source: [UsefulBuf.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1105) · [LMX adapter: document.lm2:13713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13713) · [UsefulBuf.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1117) · [LMX adapter: document.lm2:13713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13713)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a9bb2aaad58365c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1117 (qcbor: UsefulOutBuf_InsertDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1117) · [LMX adapter: document.lm2:13713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13713)

- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13753)

  Insert a `float` into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13753):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2154) · [LMX adapter: document.lm2:13742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13742)

  Source: [UsefulBuf.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1088) · [LMX adapter: document.lm2:13742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13742) · [UsefulBuf.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1100) · [LMX adapter: document.lm2:13742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13742)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6c88abef91a03ab9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1100 (qcbor: UsefulOutBuf_InsertFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1100) · [LMX adapter: document.lm2:13742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13742)

- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13811)

  Insert a 16-bit integer into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13811):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2027) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800)

  Source: [UsefulBuf.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1036) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800) · [UsefulBuf.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1048) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_623b83dc39a1f833).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1048 (qcbor: UsefulOutBuf_InsertUint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1048) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13800)

- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13841)

  Insert a 32-bit integer into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13841):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2059) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830)

  Source: [UsefulBuf.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1053) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830) · [UsefulBuf.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1065) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b33894a3c4c3c0b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1065 (qcbor: UsefulOutBuf_InsertUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1065) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13830)

- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13871)

  Insert a 64-bit integer into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13871):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2093) · [LMX adapter: document.lm2:13860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13860)

  Source: [UsefulBuf.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1070) · [LMX adapter: document.lm2:13860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13860) · [UsefulBuf.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1082) · [LMX adapter: document.lm2:13860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13860)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_931f2cbf7894f92a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1082 (qcbor: UsefulOutBuf_InsertUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1082) · [LMX adapter: document.lm2:13860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13860)

- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15633)

  **Call shape [`cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15633):**

  ```lm2
  document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
  ```

  **Implementation in header:** [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255) · [LMX adapter: document.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15626)

  Source: [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255) · [LMX adapter: document.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15626)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_fd9b235559a8a400).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:255 (tinycbor: cbor_encode_boolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255) · [LMX adapter: document.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15626)

- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15590)

  **Call shape [`cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15590):**

  ```lm2
  document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
  ```

  **Implementation in header:** [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267) · [LMX adapter: document.lm2:15583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15583)

  Source: [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267) · [LMX adapter: document.lm2:15583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15583)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2ec45fef08afa3c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:267 (tinycbor: cbor_encode_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267) · [LMX adapter: document.lm2:15583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15583)

- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15602)

  **Call shape [`cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15602):**

  ```lm2
  document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
  ```

  **Implementation in header:** [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265) · [LMX adapter: document.lm2:15595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

  Source: [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265) · [LMX adapter: document.lm2:15595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_667e2f5d3be5a8fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:265 (tinycbor: cbor_encode_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265) · [LMX adapter: document.lm2:15595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15608)

  **Call shape [`cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15608):**

  ```lm2
  document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
  ```

  **C implementation:** [cborencoder_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=en#line-32)

  Source: [cbor.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-264) · [LMX adapter: document.lm2:15595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_5ad9e83294d022bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:264 (tinycbor: cbor_encode_float_as_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-264) · [LMX adapter: document.lm2:15595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15504)

  Appends the floating-point value of type `fpType` and pointed to by \a value to the CBOR stream provided by `encoder.` The value of `fpType` must be one of CborHalfFloatType, CborFloatType or CborDoubleType, otherwise the behavior of this function is undefined.

  **Call shape [`cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15504):**

  ```lm2
  document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is useful for code that needs to pass through floating point
  values but does not wish to have the actual floating-point code.

  sa: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

  </details>

  **C implementation:** [cborencoder.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-409)

  Source: [cborencoder.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-398) · [cbor.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-252) · [LMX adapter: document.lm2:15491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15491)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7a72603aae96a3cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:252 (tinycbor: cbor_encode_floating_point)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-252) · [LMX adapter: document.lm2:15491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15491)

- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15578)

  **Call shape [`cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15578):**

  ```lm2
  document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
  ```

  **Implementation in header:** [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262) · [LMX adapter: document.lm2:15570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15570)

  Source: [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262) · [LMX adapter: document.lm2:15570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15570)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_516d0e40f68be172).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:262 (tinycbor: cbor_encode_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262) · [LMX adapter: document.lm2:15570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15570)

- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15621)

  Appends the signed 64-bit integer `value` to the CBOR stream provided by encoder.

  **Call shape [`cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15621):**

  ```lm2
  document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: cbor_encode_negative_int, cbor_encode_uint

  </details>

  **C implementation:** [cborencoder.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-372)

  Source: [cborencoder.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-366) · [cbor.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-244) · [LMX adapter: document.lm2:15613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15613)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_870a3e6cf75adef5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:244 (tinycbor: cbor_encode_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-244) · [LMX adapter: document.lm2:15613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15613)

- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15721)

  Appends the negative 64-bit integer whose absolute value is \a absolute_value to the CBOR stream provided by `encoder.`

  **Call shape [`cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15721):**

  ```lm2
  document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value `absolute_value` is zero, this function encodes -2^64.

  sa: cbor_encode_uint, cbor_encode_int

  </details>

  **C implementation:** [cborencoder.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-361)

  Source: [cborencoder.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-353) · [cbor.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-245) · [LMX adapter: document.lm2:15711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15711)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_804ef0db8e4520bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:245 (tinycbor: cbor_encode_negative_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-245) · [LMX adapter: document.lm2:15711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15711)

- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15733)

  Appends the unsigned 64-bit integer `value` to the CBOR stream provided by encoder.

  **Call shape [`cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15733):**

  ```lm2
  document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: cbor_encode_negative_int, cbor_encode_int

  </details>

  **C implementation:** [cborencoder.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-348)

  Source: [cborencoder.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-342) · [cbor.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-243) · [LMX adapter: document.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15725)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0b001572144f2387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:243 (tinycbor: cbor_encode_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-243) · [LMX adapter: document.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15725)

- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1168)

  Writes a boolean value to the backend

  **Call shape [`cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1168):**

  ```lm2
  document\binary\cmp\cmp_write_bool(input_ctx input_b)
  ```

  <a id="worked-capi_b784a2e284b05fc3"></a>
  **LMX example · `cmp_write_bool`**

  Record the answer from `cmp_write_bool` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_bool(ctx b)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [cmp.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1006)

  Source: [cmp.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-173) · [LMX adapter: document.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1159) · [cmp.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-174) · [LMX adapter: document.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1159)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b784a2e284b05fc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:174 (cmp: cmp_write_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-174) · [LMX adapter: document.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1159)

- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L844)

  Writes a floating-point value (either single or double-precision) to the backend

  **Call shape [`cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L844):**

  ```lm2
  document\binary\cmp\cmp_write_decimal(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-983)

  Source: [cmp.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-156) · [LMX adapter: document.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835) · [cmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-161) · [LMX adapter: document.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_28824b8a4487b1d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:161 (cmp: cmp_write_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-161) · [LMX adapter: document.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)

- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L851)

  **Call shape [`cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L851):**

  ```lm2
  document\binary\cmp\cmp_write_double(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-964)

  Source: [cmp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-419) · [LMX adapter: document.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_bcd5e61b1a8445df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:419 (cmp: cmp_write_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-419) · [LMX adapter: document.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `uTagRequirement`, `uTag`, `tag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11183)

  Use QCBOREncode_AddTB64Text() instead

  **Call shape [`QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11183):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3750) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176)

  Source: [qcbor_encode.h:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2422) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176) · [qcbor_encode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2424) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a616d2201b55f6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2424 (qcbor: QCBOREncode_AddB64Text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2424) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176)

- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11190)

  Use QCBOREncode_AddTB64URLText() instead

  **Call shape [`QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11190):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
  ```

  **Implementation in header:** [qcbor_encode.h:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3805) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176)

  Source: [qcbor_encode.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2434) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176) · [qcbor_encode.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2436) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_64240c88dd3bdd07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2436 (qcbor: QCBOREncode_AddB64URLText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2436) · [LMX adapter: document.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11176)

- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11219)

  Use QCBOREncode_AddTBinaryUUID() instead

  **Call shape [`QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11219):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3149) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

  Source: [qcbor_encode.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2280) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212) · [qcbor_encode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2282) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b3c4a47ced47db59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2282 (qcbor: QCBOREncode_AddBinaryUUID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2282) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11228)

  Add a byte string to the encoded output.

  **Call shape [`QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11228):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3042) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

  Source: [qcbor_encode.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-868) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212) · [qcbor_encode.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-882) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_123eb2a2fe9749e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:882 (qcbor: QCBOREncode_AddBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-882) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11243)

  Semi-private method to add only the type and length of a byte string.

  **Call shape [`QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11243):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
  ```

  **Implementation in header:** [qcbor_encode.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3092) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

  Source: [qcbor_encode.h:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2637) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212) · [qcbor_encode.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2662) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_da18987150e50bfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2662 (qcbor: QCBOREncode_AddBytesLenOnly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2662) · [LMX adapter: document.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11212)

- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12300)

  Use QCBOREncode_AddTDateEpoch() instead

  **Call shape [`QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12300):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
  ```

  **Implementation in header:** [qcbor_encode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2984) · [LMX adapter: document.lm2:12293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12293)

  Source: [qcbor_encode.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2264) · [LMX adapter: document.lm2:12293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12293) · [qcbor_encode.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2266) · [LMX adapter: document.lm2:12293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12293)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e7c7fa8af9fc6ed3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2266 (qcbor: QCBOREncode_AddDateEpoch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2266) · [LMX adapter: document.lm2:12293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12293)

- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11358)

  Use QCBOREncode_AddTDateString() instead

  **Call shape [`QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11358):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
  ```

  **Implementation in header:** [qcbor_encode.h:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3972) · [LMX adapter: document.lm2:11351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11351)

  Source: [qcbor_encode.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2482) · [LMX adapter: document.lm2:11351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11351) · [qcbor_encode.h:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2484) · [LMX adapter: document.lm2:11351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11351)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_552b731ae8681f2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2484 (qcbor: QCBOREncode_AddDateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2484) · [LMX adapter: document.lm2:11351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11351)

- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11270)

  Use QCBOREncode_AddTMIMEData() instead

  **Call shape [`QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11270):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
  ```

  **Implementation in header:** [qcbor_encode.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3918) · [LMX adapter: document.lm2:11263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11263)

  Source: [qcbor_encode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2466) · [LMX adapter: document.lm2:11263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11263) · [qcbor_encode.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2468) · [LMX adapter: document.lm2:11263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11263)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2825120695121111).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2468 (qcbor: QCBOREncode_AddMIMEData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2468) · [LMX adapter: document.lm2:11263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11263)

- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14133)

  Add a NULL to the encoded output.

  **Call shape [`QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14133):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4099) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1560) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1573) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_50773885ba193c4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1573 (qcbor: QCBOREncode_AddNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1573) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11464)

  Add a UTF-8 text string to the encoded output.

  **Call shape [`QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11464):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
  ```

  **Implementation in header:** [qcbor_encode.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2772) · [LMX adapter: document.lm2:11457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11457)

  Source: [qcbor_encode.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-611) · [LMX adapter: document.lm2:11457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11457) · [qcbor_encode.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-620) · [LMX adapter: document.lm2:11457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11457)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ae049ff88c80597f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:620 (qcbor: QCBOREncode_AddSZString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-620) · [LMX adapter: document.lm2:11457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11457)

- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L12196)

  Add a simple value.

  **Call shape [`QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L12196):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
  ```

  **Implementation in header:** [qcbor_encode.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4027) · [LMX adapter: document.lm2:12184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12184)

  Source: [qcbor_encode.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1606) · [LMX adapter: document.lm2:12184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12184) · [qcbor_encode.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1625) · [LMX adapter: document.lm2:12184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12184)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_11786bd6aa0f684a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1625 (qcbor: QCBOREncode_AddSimple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1625) · [LMX adapter: document.lm2:12184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12184)

- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13201)

  Add Base64-encoded text to encoded output.

  **Call shape [`QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13201):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3719) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190)

  Source: [qcbor_encode.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1313) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190) · [qcbor_encode.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1328) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9c53e670c0032226).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1328 (qcbor: QCBOREncode_AddTB64Text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1328) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190)

- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13211)

  Add base64url encoded data to encoded output.

  **Call shape [`QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13211):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.
  CBOR_TAG_B64URL indicating the text string is a Base64url
  encoded.

  </details>

  **Implementation in header:** [qcbor_encode.h:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3774) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190)

  Source: [qcbor_encode.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1345) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190) · [qcbor_encode.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1361) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b4d69e1d64986e22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1361 (qcbor: QCBOREncode_AddTB64URLText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1361) · [LMX adapter: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13190)

- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13247)

  Add a binary UUID to the encoded output.

  **Call shape [`QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13247):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3118) · [LMX adapter: document.lm2:13236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13236)

  Source: [qcbor_encode.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-954) · [LMX adapter: document.lm2:13236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13236) · [qcbor_encode.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-970) · [LMX adapter: document.lm2:13236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13236)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3553f495834444ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:970 (qcbor: QCBOREncode_AddTBinaryUUID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-970) · [LMX adapter: document.lm2:13236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13236)

- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13393)

  Add an epoch-based date.

  **Call shape [`QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13393):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2953) · [LMX adapter: document.lm2:13374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13374)

  Source: [qcbor_encode.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-775) · [LMX adapter: document.lm2:13374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13374) · [qcbor_encode.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-810) · [LMX adapter: document.lm2:13374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13374)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_65e617a5631f727e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:810 (qcbor: QCBOREncode_AddTDateEpoch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-810) · [LMX adapter: document.lm2:13374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13374)

- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13355)

  Add an RFC 3339 date string

  **Call shape [`QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13355):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3941) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340)

  Source: [qcbor_encode.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1456) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340) · [qcbor_encode.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1480) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ee6cb086fff05157).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1480 (qcbor: QCBOREncode_AddTDateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1480) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340)

- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13410)

  Add an epoch-based day-count date.

  **Call shape [`QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13410):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3010) · [LMX adapter: document.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13397)

  Source: [qcbor_encode.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-830) · [LMX adapter: document.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13397) · [qcbor_encode.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-849) · [LMX adapter: document.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13397)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ebd59f7fcb0761ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:849 (qcbor: QCBOREncode_AddTDaysEpoch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-849) · [LMX adapter: document.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13397)

- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13369)

  Add a date-only string.

  **Call shape [`QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13369):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3995) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340)

  Source: [qcbor_encode.h:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1497) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340) · [qcbor_encode.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1523) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f0a3b53923ac2f85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1523 (qcbor: QCBOREncode_AddTDaysString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1523) · [LMX adapter: document.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13340)

- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13262)

  MIME encoded data to the encoded output.

  **Call shape [`QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13262):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.
  CBOR_TAG_BINARY_MIME indicating the string is MIME data.  This
  outputs tag 257, not tag 36, as it can carry any type of MIME
  binary, 7-bit, 8-bit, quoted-printable and base64 where tag 36
  cannot.

  Previous versions of QCBOR, those before spiffy decode, output tag
  36. Decoding supports both tag 36 and 257.  (if the old behavior
  with tag 36 is needed, copy the inline functions below and change
  the tag number).

  See also QCBORDecode_GetMIMEMessage() and
  QCBOR_TYPE_BINARY_MIME.

  This does no translation of line endings. See QCBOREncode_AddText()
  for a discussion of line endings in CBOR.

  </details>

  **Implementation in header:** [qcbor_encode.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3887) · [LMX adapter: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13251)

  Source: [qcbor_encode.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1410) · [LMX adapter: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13251) · [qcbor_encode.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1439) · [LMX adapter: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13251)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f776ee8e2d65153d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1439 (qcbor: QCBOREncode_AddTMIMEData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1439) · [LMX adapter: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13251)

- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13293)

  Add a text URI to the encoded output.

  **Call shape [`QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13293):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3664) · [LMX adapter: document.lm2:13281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13281)

  Source: [qcbor_encode.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1276) · [LMX adapter: document.lm2:13281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13281) · [qcbor_encode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1296) · [LMX adapter: document.lm2:13281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13281)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cdd691ed25ea22df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1296 (qcbor: QCBOREncode_AddTURI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1296) · [LMX adapter: document.lm2:13281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13281)

- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13118)

  Add a tag number.

  **Call shape [`QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13118):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
  ```

  **Implementation in header:** [qcbor_encode.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2803) · [LMX adapter: document.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13104)

  Source: [qcbor_encode.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-748) · [LMX adapter: document.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13104) · [qcbor_encode.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-772) · [LMX adapter: document.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13104)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9c30bd0346293e21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:772 (qcbor: QCBOREncode_AddTag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-772) · [LMX adapter: document.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13104)

- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11304)

  Add a UTF-8 text string to the encoded output.

  **Call shape [`QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11304):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
  ```

  **Implementation in header:** [qcbor_encode.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2741) · [LMX adapter: document.lm2:11285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11285)

  Source: [qcbor_encode.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-563) · [LMX adapter: document.lm2:11285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11285) · [qcbor_encode.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-602) · [LMX adapter: document.lm2:11285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11285)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_03cbea4c681446d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:602 (qcbor: QCBOREncode_AddText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-602) · [LMX adapter: document.lm2:11285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11285)

- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11315)

  Use QCBOREncode_AddTURI() instead

  **Call shape [`QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11315):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
  ```

  **Implementation in header:** [qcbor_encode.h:3695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3695) · [LMX adapter: document.lm2:11308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11308)

  Source: [qcbor_encode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2410) · [LMX adapter: document.lm2:11308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11308) · [qcbor_encode.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2412) · [LMX adapter: document.lm2:11308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11308)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6c9e7ce7c1aacb3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2412 (qcbor: QCBOREncode_AddURI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2412) · [LMX adapter: document.lm2:11308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11308)

- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14161)

  Indicate start of encoded CBOR to be wrapped in a bstr.

  **Call shape [`QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14161):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4291) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1845) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1877) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7c62738cdbecb7e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1877 (qcbor: QCBOREncode_BstrWrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1877) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14170)

  Cancel byte string wrapping.

  **Call shape [`QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14170):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_CANNOT_CANCEL.

  Public function for canceling a bstr wrap. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-967)

  Source: [qcbor_encode.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-963) · [qcbor_encode.h:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1928) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1ac16fb0aea0aec7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1945 (qcbor: QCBOREncode_CancelBstrWrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1945) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14100)

  Indicate whether the output storage buffer is NULL.

  **Result:** 1 if the output buffer is `NULL.`

  As described in QCBOREncode_Init(), `Storage.ptr` may be give as `NULL`
  for output size calculation. This returns 1 when that is the true, and 0 if not.

  **Call shape [`QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14100):**

  ```lm2
  document\binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4350) · [LMX adapter: document.lm2:14092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14092)

  Source: [qcbor_encode.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2066) · [LMX adapter: document.lm2:14092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14092) · [qcbor_encode.h:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2077) · [LMX adapter: document.lm2:14092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14092)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c6a797e5dae0ace3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2077 (qcbor: QCBOREncode_IsBufferNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2077) · [LMX adapter: document.lm2:14092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14092)

- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L12179)

  Get a substring of encoded CBOR for cryptographic hash

  **Result:** Pointer and length of of substring.

  **Call shape [`QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L12179):**

  ```lm2
  document\binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uStart is obtained by calling QCBOREncode_Tell() before encoding
  the first item in the substring. Then encode some data items. Then
  call this. The substring returned contains the encoded data items.

  The substring may have deeply nested arrays and maps as long as any
  opened after the call to QCBOREncode_Tell() are closed before this
  is called.

  This will return `NULLUsefulBufC` if the encoder is in the error
  state or if `uStart` is beyond the end of the thus-far encoded
  data items.

  If `uStart` is 0, all the thus-far-encoded CBOR will be returned.
  Unlike QCBOREncode_Finish(), this will succeed even if some arrays
  and maps are not closed.

  See important usage WARNING in QCBOREncode_Tell()

  Public function to get substring of encoded-so-far. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1102)

  Source: [qcbor_encode.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1098) · [qcbor_encode.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2148) · [LMX adapter: document.lm2:12170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12170)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5b5ac1f25193aeb2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2175 (qcbor: QCBOREncode_SubString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2175) · [LMX adapter: document.lm2:12170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12170)

- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13884)

  Append a byte to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13884):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
  ```

  **Implementation in header:** [UsefulBuf.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2199) · [LMX adapter: document.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13876)

  Source: [UsefulBuf.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1161) · [LMX adapter: document.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13876) · [UsefulBuf.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1170) · [LMX adapter: document.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13876)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3547bba9b6f8d936).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1170 (qcbor: UsefulOutBuf_AppendByte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1170) · [LMX adapter: document.lm2:13876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13876)

- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13632)

  Append a NULL-terminated string to the `UsefulOutBuf`

  **Call shape [`UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13632):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
  ```

  **Implementation in header:** [UsefulBuf.h:2188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2188) · [LMX adapter: document.lm2:13625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13625)

  Source: [UsefulBuf.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1151) · [LMX adapter: document.lm2:13625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13625) · [UsefulBuf.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1157) · [LMX adapter: document.lm2:13625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13625)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_135389ac075ec40d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1157 (qcbor: UsefulOutBuf_AppendString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1157) · [LMX adapter: document.lm2:13625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13625)

- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13899)

  Insert a byte into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13899):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2019) · [LMX adapter: document.lm2:13889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13889)

  Source: [UsefulBuf.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1021) · [LMX adapter: document.lm2:13889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13889) · [UsefulBuf.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1031) · [LMX adapter: document.lm2:13889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13889)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f169a66743292d86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1031 (qcbor: UsefulOutBuf_InsertByte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1031) · [LMX adapter: document.lm2:13889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13889)

- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13646)

  Insert a NULL-terminated string into the UsefulOutBuf.

  **Call shape [`UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13646):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2007) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637)

  Source: [UsefulBuf.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1009) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637) · [UsefulBuf.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1016) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2aaf62a764bd359c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1016 (qcbor: UsefulOutBuf_InsertString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1016) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637)

- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L615)

  Encode an EBCDIC string using base64encoding.

  **Result:** the length of the encoded string

  **Call shape [`apr_base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L615):**

  ```lm2
  document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
  ```

  **C implementation:** [apr_base64.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-257)

  Source: [apr_base64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-72) · [LMX adapter: document.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-604) · [apr_base64.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-79) · [LMX adapter: document.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fbd6edc84e2fb2f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L474)

  Convert base16 (hex) to binary data.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
  length (based on `slen` or APR_ENCODE_STRING) is invalid for a base16
  encoding, or APR_BADCH if a non base16 character is present and
  APR_ENCODE_RELAXED is not specified.

  **Call shape [`apr_decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L474):**

  ```lm2
  document\binary\apr\decode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1451)

  Source: [apr_encode.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-585) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-450) · [apr_encode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-606) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4c9205777c369a1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L494)

  Convert base32 or base32hex with or without padding to binary data.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
  length (based on `slen` or APR_ENCODE_STRING) is invalid for a base32
  encoding, or APR_BADCH if a non base32 character is present and
  APR_ENCODE_RELAXED is not specified.

  **Call shape [`apr_decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L494):**

  ```lm2
  document\binary\apr\decode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1031)

  Source: [apr_encode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-421) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-450) · [apr_encode.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-442) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_caef99ffcca2ed3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L514)

  Convert base64 or base64url with or without padding to binary data.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
  length (based on `slen` or APR_ENCODE_STRING) is invalid for a base64
  encoding, or APR_BADCH if a non base64 character is present and
  APR_ENCODE_RELAXED is not specified.

  **Call shape [`apr_decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L514):**

  ```lm2
  document\binary\apr\decode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-488)

  Source: [apr_encode.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-253) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-450) · [apr_encode.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-275) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_83e08e9cb4cb5d5d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L412)

  Convert binary data to base16 (hex).

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is negative, or APR_NOTFOUND
  if `dest` is not NULL and `src` is NULL, or APR_ENOSPC if `dest` is NULL
  and the source length (based on `slen` or APR_ENCODE_STRING) is too big to
  encode.

  **Call shape [`apr_encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L412):**

  ```lm2
  document\binary\apr\encode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1269)

  Source: [apr_encode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-504) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-392) · [apr_encode.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-520) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_707f4b5ed133e322).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L428)

  Convert binary data to base32.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is negative, or APR_NOTFOUND
  if `dest` is not NULL and `src` is NULL, or APR_ENOSPC if `dest` is NULL
  and the source length (based on `slen` or APR_ENCODE_STRING) is too big to
  encode.

  **Call shape [`apr_encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L428):**

  ```lm2
  document\binary\apr\encode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-741)

  Source: [apr_encode.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-340) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-392) · [apr_encode.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-357) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_05475446fd031b31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L445)

  Convert binary data to base64.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is negative, or APR_NOTFOUND
  if `dest` is not NULL and `src` is NULL, or APR_ENOSPC if `dest` is NULL
  and the source length (based on `slen` or APR_ENCODE_STRING) is too big to
  encode.

  **Call shape [`apr_encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L445):**

  ```lm2
  document\binary\apr\encode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-280)

  Source: [apr_encode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-170) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-392) · [apr_encode.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-188) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bddd0d97753e159).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L192)

  Convert base16 (hex) to binary data, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the decoding is not
  possible (see apr_decode_base16_binary errors).

  **Call shape [`apr_pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L192):**

  ```lm2
  document\binary\apr\pdecode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1553)

  Source: [apr_encode.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-627) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-174) · [apr_encode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-641) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cca1eb2b12f2f6c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L206)

  Convert base32 or base32hex with or without padding to binary data, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the decoding is not
  possible (see apr_decode_base32_binary errors).

  **Call shape [`apr_pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L206):**

  ```lm2
  document\binary\apr\pdecode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1187)

  Source: [apr_encode.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-464) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-174) · [apr_encode.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-479) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4c71e00d05c83701).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L220)

  Convert base64 or base64url with or without padding to binary data, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the decoding is not
  possible (see apr_decode_base64_binary errors).

  **Call shape [`apr_pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L220):**

  ```lm2
  document\binary\apr\pdecode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-604)

  Source: [apr_encode.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-298) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-174) · [apr_encode.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-314) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ce384f583f23f9e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L242)

  Convert binary data to base16 (hex), and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the encoding is not
  possible (see apr_encode_base16_binary errors).

  **Call shape [`apr_pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L242):**

  ```lm2
  document\binary\apr\pencode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1347)

  Source: [apr_encode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-543) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-225) · [apr_encode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-557) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e8dd1c9282f3be7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L255)

  Convert binary data to base32, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the encoding is not
  possible (see apr_encode_base32_binary errors).

  **Call shape [`apr_pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L255):**

  ```lm2
  document\binary\apr\pencode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-874)

  Source: [apr_encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-379) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-225) · [apr_encode.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-393) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_df90b5125e8ec03f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L269)

  Convert binary data to base64, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the encoding is not
  possible (see apr_encode_base64_binary errors).

  **Call shape [`apr_pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L269):**

  ```lm2
  document\binary\apr\pencode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-371)

  Source: [apr_encode.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-210) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-225) · [apr_encode.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-225) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8403892f34d54a45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15565)

  Appends the byte string `string` of length `length` to the CBOR stream provided by `encoder.` CBOR byte strings are arbitrary raw data.

  **Call shape [`cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15565):**

  ```lm2
  document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: cbor_encode_text_stringz, cbor_encode_text_string

  </details>

  **C implementation:** [cborencoder.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-463)

  Source: [cborencoder.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-457) · [cbor.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-251) · [LMX adapter: document.lm2:15554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15554)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_9897ab74852ae1c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:251 (tinycbor: cbor_encode_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-251) · [LMX adapter: document.lm2:15554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15554)

- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L16191)

  **Call shape [`cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L16191):**

  ```lm2
  document\binary\tinycbor\cbor_encode_null(input_encoder)
  ```

  **Implementation in header:** [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257) · [LMX adapter: document.lm2:16186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

  Source: [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257) · [LMX adapter: document.lm2:16186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0c319438c6713f6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:257 (tinycbor: cbor_encode_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257) · [LMX adapter: document.lm2:16186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15746)

  Appends the CBOR Simple Type of value `value` to the CBOR stream provided by encoder.

  **Call shape [`cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15746):**

  ```lm2
  document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may return error CborErrorIllegalSimpleType if the `value`
  variable contains a number that is not a valid simple type.

  </details>

  **C implementation:** [cborencoder.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-388)

  Source: [cborencoder.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-381) · [cbor.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-246) · [LMX adapter: document.lm2:15738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15738)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f09bcc52bab29783).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:246 (tinycbor: cbor_encode_simple_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-246) · [LMX adapter: document.lm2:15738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15738)

- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15486)

  Appends the CBOR tag `tag` to the CBOR stream provided by `encoder.`

  **Call shape [`cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15486):**

  ```lm2
  document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: CborTag

  </details>

  **C implementation:** [cborencoder.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-432)

  Source: [cborencoder.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-427) · [cbor.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-247) · [LMX adapter: document.lm2:15478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15478)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_3c731a0a6687cfab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:247 (tinycbor: cbor_encode_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-247) · [LMX adapter: document.lm2:15478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15478)

- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15532)

  Appends the text string `string` of length `length` to the CBOR stream provided by `encoder.` CBOR requires that `string` be valid UTF-8, but TinyCBOR makes no verification of correctness.

  **Call shape [`cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15532):**

  ```lm2
  document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

  </details>

  **C implementation:** [cborencoder.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-475)

  Source: [cborencoder.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-468) · [cbor.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-248) · [LMX adapter: document.lm2:15521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15521)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0a4e4e1df444fd28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:248 (tinycbor: cbor_encode_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-248) · [LMX adapter: document.lm2:15521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15521)

- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15516)

  **Call shape [`cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15516):**

  ```lm2
  document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
  ```

  **Implementation in header:** [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249) · [LMX adapter: document.lm2:15509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15509)

  Source: [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249) · [LMX adapter: document.lm2:15509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15509)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2c514d2518f2afbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:249 (tinycbor: cbor_encode_text_stringz)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249) · [LMX adapter: document.lm2:15509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15509)

- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L16196)

  **Call shape [`cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L16196):**

  ```lm2
  document\binary\tinycbor\cbor_encode_undefined(input_encoder)
  ```

  **Implementation in header:** [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259) · [LMX adapter: document.lm2:16186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

  Source: [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259) · [LMX adapter: document.lm2:16186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e7f2f7406fd20a8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:259 (tinycbor: cbor_encode_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259) · [LMX adapter: document.lm2:16186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16254)

  **Call shape [`cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16254):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
  ```

  <a id="worked-capi_a902960495df5f9d"></a>
  **LMX example · `cbor_encoder_get_extra_bytes_needed`**

  Compare the result of `cbor_encoder_get_extra_bytes_needed` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(encoder)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285) · [LMX adapter: document.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16249)

  Source: [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285) · [LMX adapter: document.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16249)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a902960495df5f9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:285 (tinycbor: cbor_encoder_get_extra_bytes_needed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285) · [LMX adapter: document.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16249)

- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16244)

  **Call shape [`cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16244):**

  ```lm2
  document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
  ```

  **Implementation in header:** [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541) · [LMX adapter: document.lm2:16234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

  Source: [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541) · [LMX adapter: document.lm2:16234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_fe4672b56ff872cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:541 (tinycbor: cbor_value_finish_string_iteration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541) · [LMX adapter: document.lm2:16234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L805)

  Writes binary data to the backend

  **Call shape [`cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L805):**

  ```lm2
  document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1249)

  Source: [cmp.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-211) · [LMX adapter: document.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793) · [cmp.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-212) · [LMX adapter: document.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f7319ee4b9eb8076).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:212 (cmp: cmp_write_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-212) · [LMX adapter: document.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)

- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L788)

  **Call shape [`cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L788):**

  ```lm2
  document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1199)

  Source: [cmp.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-434) · [LMX adapter: document.lm2:777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-777)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cd257871b9acd186).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:434 (cmp: cmp_write_bin16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-434) · [LMX adapter: document.lm2:777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-777)

- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1911)

  **Call shape [`cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1911):**

  ```lm2
  document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1186)

  Source: [cmp.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-433) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d69dafc0201525dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:433 (cmp: cmp_write_bin16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-433) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L814)

  **Call shape [`cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L814):**

  ```lm2
  document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1226)

  Source: [cmp.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-436) · [LMX adapter: document.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cab43d4d75b94f6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:436 (cmp: cmp_write_bin32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-436) · [LMX adapter: document.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)

- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1967)

  **Call shape [`cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1967):**

  ```lm2
  document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1213)

  Source: [cmp.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-435) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_529e6dbe75ce9b71).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:435 (cmp: cmp_write_bin32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-435) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L830)

  **Call shape [`cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L830):**

  ```lm2
  document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1172)

  Source: [cmp.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-432) · [LMX adapter: document.lm2:819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-819)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ddb1239a2dd62fc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:432 (cmp: cmp_write_bin8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-432) · [LMX adapter: document.lm2:819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-819)

- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L2101)

  **Call shape [`cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L2101):**

  ```lm2
  document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1161)

  Source: [cmp.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-431) · [LMX adapter: document.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c450b79a4cd29f78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:431 (cmp: cmp_write_bin8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-431) · [LMX adapter: document.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1977)

  Writes the binary data marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

  **Call shape [`cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1977):**

  ```lm2
  document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1240)

  Source: [cmp.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-214) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-218) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_47d19190a37e840b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:218 (cmp: cmp_write_bin_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-218) · [LMX adapter: document.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1110)

  Writes an extended type to the backend

  **Call shape [`cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1110):**

  ```lm2
  document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1558)

  Source: [cmp.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-226) · [LMX adapter: document.lm2:1096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096) · [cmp.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-227) · [LMX adapter: document.lm2:1096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3831e1bf4c984107).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:227 (cmp: cmp_write_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-227) · [LMX adapter: document.lm2:1096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)

- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1064)

  **Call shape [`cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1064):**

  ```lm2
  document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1499)

  Source: [cmp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-461) · [LMX adapter: document.lm2:1051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1051)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7e9e698e49a5f143).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:461 (cmp: cmp_write_ext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-461) · [LMX adapter: document.lm2:1051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1051)

- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1046)

  **Call shape [`cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1046):**

  ```lm2
  document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1481)

  Source: [cmp.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-460) · [LMX adapter: document.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1035)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c06d5d9cbbb366bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:460 (cmp: cmp_write_ext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-460) · [LMX adapter: document.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1035)

- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1120)

  **Call shape [`cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1120):**

  ```lm2
  document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1528)

  Source: [cmp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-464) · [LMX adapter: document.lm2:1096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_616527daebee7c3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:464 (cmp: cmp_write_ext32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-464) · [LMX adapter: document.lm2:1096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)

- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1080)

  **Call shape [`cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1080):**

  ```lm2
  document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1510)

  Source: [cmp.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-463) · [LMX adapter: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b0ab43f7200f8dfb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:463 (cmp: cmp_write_ext32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-463) · [LMX adapter: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)

- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1154)

  **Call shape [`cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1154):**

  ```lm2
  document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1470)

  Source: [cmp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-458) · [LMX adapter: document.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6bae142263d72eed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:458 (cmp: cmp_write_ext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-458) · [LMX adapter: document.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1141)

- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1136)

  **Call shape [`cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1136):**

  ```lm2
  document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1454)

  Source: [cmp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-457) · [LMX adapter: document.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1125)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e618ed425a6381b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:457 (cmp: cmp_write_ext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-457) · [LMX adapter: document.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1125)

- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1091)

  Writes the extended type marker to the backend. This is useful if you want to write the type's data in chunks instead of a single shot.

  **Call shape [`cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1091):**

  ```lm2
  document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1539)

  Source: [cmp.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-230) · [LMX adapter: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069) · [cmp.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-234) · [LMX adapter: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_abf4f14fe8d5eb9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:234 (cmp: cmp_write_ext_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-234) · [LMX adapter: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)

- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L998)

  **Call shape [`cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L998):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1355)

  Source: [cmp.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-447) · [LMX adapter: document.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a2bfaef832b60d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:447 (cmp: cmp_write_fixext1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-447) · [LMX adapter: document.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1006)

  **Call shape [`cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1006):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1443)

  Source: [cmp.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-455) · [LMX adapter: document.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b1b62887f7b19663).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:455 (cmp: cmp_write_fixext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-455) · [LMX adapter: document.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `src`, `Bytes` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `uMajorType`, `uTagRequirement`, `uTag` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Mantissa, sign and exponent for CBOR big numbers/fractions; Base2 and Base10 variants specify the exponent base. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11259)

  Add some already-encoded CBOR bytes.

  **Call shape [`QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11259):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
  ```

  **C implementation:** [qcbor_encode.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-635)

  Source: [qcbor_encode.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1948) · [LMX adapter: document.lm2:11247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11247) · [qcbor_encode.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1967) · [LMX adapter: document.lm2:11247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11247)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_975fb575b95f18af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1967 (qcbor: QCBOREncode_AddEncoded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1967) · [LMX adapter: document.lm2:11247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11247)

- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11281)

  Use QCBOREncode_AddTRegex() instead

  **Call shape [`QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11281):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
  ```

  **Implementation in header:** [qcbor_encode.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3863) · [LMX adapter: document.lm2:11274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11274)

  Source: [qcbor_encode.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2450) · [LMX adapter: document.lm2:11274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11274) · [qcbor_encode.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2452) · [LMX adapter: document.lm2:11274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11274)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2f82fea169b5d45a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2452 (qcbor: QCBOREncode_AddRegex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2452) · [LMX adapter: document.lm2:11274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11274)

- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13277)

  Add Perl Compatible Regular Expression.

  **Call shape [`QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13277):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Implementation in header:** [qcbor_encode.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-3832) · [LMX adapter: document.lm2:13266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13266)

  Source: [qcbor_encode.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1378) · [LMX adapter: document.lm2:13266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13266) · [qcbor_encode.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1393) · [LMX adapter: document.lm2:13266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13266)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aaa8ed91f7428828).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1393 (qcbor: QCBOREncode_AddTRegex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1393) · [LMX adapter: document.lm2:13266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13266)

- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14142)

  Add an "undef" to the encoded output.

  **Call shape [`QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14142):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4126) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  Source: [qcbor_encode.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1582) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126) · [qcbor_encode.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1597) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8cb5ac618d0d2da8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:1597 (qcbor: QCBOREncode_AddUndef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1597) · [LMX adapter: document.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14126)

- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L8998)

  Encode the head of a CBOR data item.

  **Result:** Pointer and length of the encoded head or

  **Call shape [`QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L8998):**

  ```lm2
  document\binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_HEAD_BUFFER_SIZE bytes in size.
  NULLUsefulBufC if the output buffer is too small
  or `uMinLen` is more than 8.

  Callers do not to need to call this for normal CBOR encoding. Note
  that it doesn't even take a `QCBOREncodeContext` argument.

  This encodes the major type and argument part of a data item. The
  argument is an integer that is usually either the value or the length
  of the data item.

  This is exposed in the public interface to allow hashing of some CBOR
  data types, bstr in particular, a chunk at a time so the full CBOR
  doesn't have to be encoded in a contiguous buffer.

  For example, if you have a 100,000 byte binary blob in a buffer that
  needs to be bstr encoded and then hashed. You could allocate a
  100,010 byte buffer and encode it normally. Alternatively, you can
  encode the head in a 10 byte buffer with this function, hash that and
  then hash the 100,000 bytes using the same hash context.

  Public function to encode a CBOR head. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-269)

  Source: [qcbor_encode.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-265) · [qcbor_encode.h:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2178) · [LMX adapter: document.lm2:8982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8982)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ef6f1f9a89cb86b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2215 (qcbor: QCBOREncode_EncodeHead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2215) · [LMX adapter: document.lm2:8982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8982)

- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13047)

  Get the encoded result.

  **Result:** QCBOR_SUCCESS                     Encoded CBOR is returned.

  QCBOR_ERR_TOO_MANY_CLOSES         Nesting error

  QCBOR_ERR_CLOSE_MISMATCH          Nesting error

  QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN Nesting error

  QCBOR_ERR_BUFFER_TOO_LARGE        Encoded output buffer size

  QCBOR_ERR_BUFFER_TOO_SMALL        Encoded output buffer size

  QCBOR_ERR_ARRAY_NESTING_TOO_DEEP  Implementation limit

  QCBOR_ERR_ARRAY_TOO_LONG          Implementation limit

  On success, the pointer and length of the encoded CBOR are returned
  in `*pEncodedCBOR.` The pointer is the same pointer that was passed
  in to QCBOREncode_Init(). Note that it is not const when passed to
  QCBOREncode_Init(), but it is const when returned here.  The length
  will be smaller than or equal to the length passed in when
  QCBOREncode_Init() as this is the length of the actual result, not
  the size of the buffer it was written to.

  If a `NULL` was passed for `Storage.ptr` when QCBOREncode_Init()
  was called, `NULL` will be returned here, but the length will be
  that of the CBOR that would have been encoded.

  Encoding errors primarily manifest here as most other encoding function
  do no return an error. They just set the error state in the encode
  context after which no encoding function does anything.

  Three types of errors manifest here. The first type are nesting
  errors where the number of `QCBOREncode_OpenXxx`() calls do not
  match the number `QCBOREncode_CloseXxx`() calls. The solution is to
  fix the calling code.

  The second type of error is because the buffer given is either too
  small or too large. The remedy is to give a correctly sized buffer.

  The third type are due to limits in this implementation.

  **Call shape [`QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13047):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_ARRAY_NESTING_TOO_DEEP can be worked around by
  encoding the CBOR in two (or more) phases and adding the CBOR from
  the first phase to the second with `QCBOREncode_AddEncoded`().

  If an error is returned, the buffer may have partially encoded
  incorrect CBOR in it and it should not be used. Likewise, the length
  may be incorrect and should not be used.

  Note that the error could have occurred in one of the many
  QCBOREncode_AddXxx() calls long before QCBOREncode_Finish() was
  called. This error handling reduces the CBOR implementation size
  but makes debugging harder.

  This may be called multiple times. It will always return the
  same. It can also be interleaved with calls to
  QCBOREncode_FinishGetSize(). See QCBOREncode_SubString() for a
  means to get the thus-far-encoded CBOR.

  QCBOREncode_GetErrorState() can be called to get the current
  error state in order to abort encoding early as an optimization, but
  calling it is is never required.

  Public function to finish and get the encoded result. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1060)

  Source: [qcbor_encode.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1056) · [qcbor_encode.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-1976) · [LMX adapter: document.lm2:13024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13024)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e6647c020fd84248).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2047 (qcbor: QCBOREncode_Finish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2047) · [LMX adapter: document.lm2:13024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13024)

- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L13072)

  Get the encoded CBOR and error status.

  **Result:** The same errors as QCBOREncode_Finish().

  This functions the same as QCBOREncode_Finish(), but only returns the
  size of the encoded output.

  **Call shape [`QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L13072):**

  ```lm2
  document\binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
  ```

  <a id="worked-capi_a540d99b5d4e2cfc"></a>
  **LMX example · `QCBOREncode_FinishGetSize`**

  Collect the inputs of `QCBOREncode_FinishGetSize` in one method description.

  ```lm2
  ReadQCBOREncodeFinishGetSize:
      @document\binary\qcbor\QCBOREncodeContext: pCtx
      @size_t: uEncodedLen
      return: document\binary\qcbor\QCBORError
      run:
          return: document\binary\qcbor\QCBOREncode_FinishGetSize(pCtx uEncodedLen)
  ```

  Calling `run` yields a `QCBORError` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Public function to get size of the encoded result. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1084)

  Source: [qcbor_encode.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-1080) · [qcbor_encode.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2050) · [LMX adapter: document.lm2:13062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13062)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a540d99b5d4e2cfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2063 (qcbor: QCBOREncode_FinishGetSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2063) · [LMX adapter: document.lm2:13062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13062)

- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14076)

  Get the encoding error state.

  **Result:** One of `QCBORError`. See return values from
  QCBOREncode_Finish()

  Normally encoding errors need only be handled at the end of
  encoding when QCBOREncode_Finish() is called. This can be called to
  get the error result before finish should there be a need to halt
  encoding before QCBOREncode_Finish() is called.

  **Call shape [`QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14076):**

  ```lm2
  document\binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4364) · [LMX adapter: document.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14067)

  Source: [qcbor_encode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2095) · [LMX adapter: document.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14067) · [qcbor_encode.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2109) · [LMX adapter: document.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14067)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_70693b5c57065d9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2109 (qcbor: QCBOREncode_GetErrorState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2109) · [LMX adapter: document.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14067)

- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11171)

  Initialize the encoder.

  **Call shape [`QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11171):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UINT32_MAX (4GB) even on 64-bit CPUs because the internal
  offsets used to track the start of an array/map are 32 bits to
  reduce the size of the encoding context.

  A `QCBOREncodeContext` can be reused over and over as long as
  QCBOREncode_Init() is called before each use.

  Public function for initialization. See qcbor/qcbor_encode.h

  </details>

  **C implementation:** [qcbor_encode.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-257)

  Source: [qcbor_encode.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-253) · [qcbor_encode.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-430) · [LMX adapter: document.lm2:11146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11146)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_408f897c03725f99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:486 (qcbor: QCBOREncode_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-486) · [LMX adapter: document.lm2:11146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11146)

- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13186)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13186):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
  ```

  **C implementation:** [qcbor_encode.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-622)

  Source: [qcbor_encode.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2562) · [LMX adapter: document.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13177) · [qcbor_encode.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2564) · [LMX adapter: document.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13177)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_af3d981c95ba879b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2564 (qcbor: QCBOREncode_Private_AddBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2564) · [LMX adapter: document.lm2:13177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13177)

- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13139)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13139):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
  ```

  **C implementation:** [qcbor_encode.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-710)

  Source: [qcbor_encode.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2603) · [LMX adapter: document.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13123) · [qcbor_encode.h:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2605) · [LMX adapter: document.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13123)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c5414ce7ed5ad81c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2605 (qcbor: QCBOREncode_Private_AddExpMantissa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2605) · [LMX adapter: document.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13123)

- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L12213)

  Semi-private method to add simple items and floating-point.

  **Call shape [`QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L12213):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
  ```

  **Implementation in header:** [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2629) · [LMX adapter: document.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12201)

  Source: [qcbor_encode.h:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2613) · [LMX adapter: document.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12201) · [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2629) · [LMX adapter: document.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12201)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1f0027d9b27dfd0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2629 (qcbor: QCBOREncode_Private_AddType7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2629) · [LMX adapter: document.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12201)

- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12230)

  Semi-private funcion used by public inline functions. See qcbor_encode.c

  **Call shape [`QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12230):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append the CBOR head, the major type and argument

  </details>

  **C implementation:** [qcbor_encode.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-548)

  Source: [qcbor_encode.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=en#line-535) · [qcbor_encode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2555) · [LMX adapter: document.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12218)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba0daeeb620d8333).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2556 (qcbor: QCBOREncode_Private_AppendCBORHead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2556) · [LMX adapter: document.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-12218)

- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14088)

  Retrieve the storage buffer passed in to QCBOREncode_Init().

  **Result:** The output storage buffer passed to QCBOREncode_Init().

  This doesn't give any information about how much has been encoded
  or the error state. It just returns the exact `UsefulOutBuf` given
  to QCBOREncode_Init().

  **Call shape [`QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14088):**

  ```lm2
  document\binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4357) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

  Source: [qcbor_encode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2080) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080) · [qcbor_encode.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2092) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0c14e08a600a8956).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2092 (qcbor: QCBOREncode_RetrieveOutputStorage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2092) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14080)

- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14122)

  Returns current end of encoded data.

  **Result:** Byte offset of end of encoded data.

  The purpose of this is to enable cryptographic hashing over a
  subpart of thus far CBOR-encoded data. Then perhaps a signature
  over the hashed CBOR is added to the encoded output. There is
  nothing specific to hashing or signing in this, so this can be used
  for other too.

  Call this to get the offset of the start of the encoded
  to-be-hashed CBOR items, then call QCBOREncode_SubString().
  QCBOREncode_Tell() can also be called twice, first to get the
  offset of the start and second for the offset of the end. Those
  offsets can be applied to the output storage buffer.

  This will return successfully even if the encoder is in the error
  state.

  WARNING: All definite-length arrays and maps opened before the
  first call to QCBOREncode_Tell() must not be closed until the
  substring is obtained and processed. Similarly, every
  definite-length array or map opened after the first call to
  QCBOREncode_Tell() must be closed before the substring is obtained
  and processed.  The same applies for opened byte strings. There is
  no detection of these errors. This occurs because QCBOR goes back
  and inserts the lengths of definite-length arrays and maps when
  they are closed. This insertion will make the offsets incorrect.

  **Call shape [`QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14122):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Tell(input_pCtx)
  ```

  **Implementation in header:** [qcbor_encode.h:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-4385) · [LMX adapter: document.lm2:14104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14104)

  Source: [qcbor_encode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2112) · [LMX adapter: document.lm2:14104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14104) · [qcbor_encode.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2145) · [LMX adapter: document.lm2:14104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14104)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2df2ef5f2c86a43a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_encode.h:2145 (qcbor: QCBOREncode_Tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=en#line-2145) · [LMX adapter: document.lm2:14104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14104)

- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13678)

  Append bytes to the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13678):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
  ```

  **Implementation in header:** [UsefulBuf.h:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2179) · [LMX adapter: document.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13668)

  Source: [UsefulBuf.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1136) · [LMX adapter: document.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13668) · [UsefulBuf.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1146) · [LMX adapter: document.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13668)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_628d1844a1850c99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1146 (qcbor: UsefulOutBuf_AppendData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1146) · [LMX adapter: document.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13668)

- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13606)

  Append a `UsefulBuf` into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13606):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
  ```

  **Implementation in header:** [UsefulBuf.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2171) · [LMX adapter: document.lm2:13598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13598)

  Source: [UsefulBuf.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1123) · [LMX adapter: document.lm2:13598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13598) · [UsefulBuf.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1132) · [LMX adapter: document.lm2:13598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13598)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_878181554c338cce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1132 (qcbor: UsefulOutBuf_AppendUsefulBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1132) · [LMX adapter: document.lm2:13598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13598)

- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14418)

  Returns whether any data has been added to the `UsefulOutBuf`.

  **Result:** 1 if output position is at start, 0 if not.

  **Call shape [`UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14418):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1991) · [LMX adapter: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14411)

  Source: [UsefulBuf.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-942) · [LMX adapter: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14411) · [UsefulBuf.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-949) · [LMX adapter: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14411)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9044b9d41ffac7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:949 (qcbor: UsefulOutBuf_AtStart)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-949) · [LMX adapter: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14411)

- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13695)

  Insert a data buffer into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13695):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UsefulBufC.

  </details>

  **Implementation in header:** [UsefulBuf.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1997) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683)

  Source: [UsefulBuf.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-991) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683) · [UsefulBuf.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1003) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aac6a6d14cfea7cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1003 (qcbor: UsefulOutBuf_InsertData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1003) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13683)

- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13620)

  Inserts bytes into the `UsefulOutBuf`.

  **Call shape [`UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13620):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NewData is the pointer and length for the bytes to be added to
  the output buffer. There must be room in the output buffer for all
  of `NewData` or an error will occur.

  The insertion point must be between 0 and the current valid
  data. If not, an error will occur. Appending data to the output
  buffer is achieved by inserting at the end of the valid data. This
  can be retrieved by calling UsefulOutBuf_GetEndPosition().

  When insertion is performed, the bytes between the insertion point
  and the end of data previously added to the output buffer are slid
  to the right to make room for the new data.

  Overlapping buffers are OK. `NewData` can point to data in the
  output buffer.

  NewData.len may be 0 in which case nothing will be inserted.

  If an error occurs, an error state is set in the @ref
  UsefulOutBuf. No error is returned.  All subsequent attempts to add
  data will do nothing.

  The intended use is that all additions are made without checking
  for an error. The error will be taken into account when
  UsefulOutBuf_OutUBuf() returns `NullUsefulBufC.`
  UsefulOutBuf_GetError() can also be called to check for an error.

  Public function -- see UsefulBuf.h

  The core of UsefulOutBuf -- put some bytes in the buffer without writing off
  the end of it.

  Code Reviewers: THIS FUNCTION DOES POINTER MATH

  This function inserts the source buffer, NewData, into the destination
  buffer, me->UB.ptr.

  Destination is represented as:
  me->UB.ptr -- start of the buffer
  me->UB.len -- size of the buffer UB.ptr
  me->data_len -- length of value data in UB

  Source is data:
  NewData.ptr -- start of source buffer
  NewData.len -- length of source buffer

  Insertion point:
  uInsertionPos.

  Steps:

  0. Corruption checks on UsefulOutBuf

  1. Figure out if the new data will fit or not

  2. Is insertion position in the range of valid data?

  3. If insertion point is not at the end, slide data to the right of the
  insertion point to the right

  4. Put the new data in at the insertion position.

  </details>

  **C implementation:** [UsefulBuf.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-224)

  Source: [UsefulBuf.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-187) · [UsefulBuf.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-952) · [LMX adapter: document.lm2:13611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13611)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a6ae11544afc013f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:986 (qcbor: UsefulOutBuf_InsertUsefulBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-986) · [LMX adapter: document.lm2:13611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13611)

- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L599)

  Encode a text string using base64encoding.

  **Result:** the length of the encoded string

  **Call shape [`apr_base64_encode`](../../docs/core_catalog/bindings/document.lm2#L599):**

  ```lm2
  document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
  ```

  **C implementation:** [apr_base64.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-216)

  Source: [apr_base64.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-62) · [LMX adapter: document.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-588) · [apr_base64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-69) · [LMX adapter: document.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_becddb92e2c387dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L569)

  Given the length of an un-encoded string, get the length of the encoded string.

  **Result:** the length of the string after it is encoded, including the
  trailing \0

  **Call shape [`apr_base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L569):**

  ```lm2
  document\binary\apr_util\base64_encode_len(input_len)
  ```

  **C implementation:** [apr_base64.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-209)

  Source: [apr_base64.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-53) · [LMX adapter: document.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-562) · [apr_base64.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-60) · [LMX adapter: document.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4995926417c4fdcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L297)

  Convert base16 (hex) to text data.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
  length (based on `slen` or APR_ENCODE_STRING) is invalid for a base16
  encoding, or APR_BADCH if a non base16 character is present and
  APR_ENCODE_RELAXED is not specified.

  **Call shape [`apr_decode_base16`](../../docs/core_catalog/bindings/document.lm2#L297):**

  ```lm2
  document\binary\apr\decode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1373)

  Source: [apr_encode.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-561) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274) · [apr_encode.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-582) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3165a34b7313dd81).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L316)

  Convert base32 or base32hex with or without padding to text data.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
  length (based on `slen` or APR_ENCODE_STRING) is invalid for a base32
  encoding, or APR_BADCH if a non base32 character is present and
  APR_ENCODE_RELAXED is not specified.

  **Call shape [`apr_decode_base32`](../../docs/core_catalog/bindings/document.lm2#L316):**

  ```lm2
  document\binary\apr\decode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-899)

  Source: [apr_encode.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-397) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274) · [apr_encode.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-418) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b5c1ce9bec8bffb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L335)

  Convert base64 or base64url with or without padding to text data.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
  length (based on `slen` or APR_ENCODE_STRING) is invalid for a base64
  encoding, or APR_BADCH if a non base64 character is present and
  APR_ENCODE_RELAXED is not specified.

  **Call shape [`apr_decode_base64`](../../docs/core_catalog/bindings/document.lm2#L335):**

  ```lm2
  document\binary\apr\decode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-396)

  Source: [apr_encode.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-228) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274) · [apr_encode.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-250) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_688b34c38afc3349).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L352)

  Convert text data to base16 (hex).

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to encode.

  **Call shape [`apr_encode_base16`](../../docs/core_catalog/bindings/document.lm2#L352):**

  ```lm2
  document\binary\apr\encode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1213)

  Source: [apr_encode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-483) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274) · [apr_encode.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-501) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9db2edfa2a75cd61).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L369)

  Convert text data to base32.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to encode.

  **Call shape [`apr_encode_base32`](../../docs/core_catalog/bindings/document.lm2#L369):**

  ```lm2
  document\binary\apr\encode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-630)

  Source: [apr_encode.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-318) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274) · [apr_encode.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-337) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d72d6aac7a7af5e2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L387)

  Convert text data to base64.

  **Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
  negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
  APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
  APR_ENCODE_STRING) is too big to encode.

  **Call shape [`apr_encode_base64`](../../docs/core_catalog/bindings/document.lm2#L387):**

  ```lm2
  document\binary\apr\encode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-211)

  Source: [apr_encode.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-147) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274) · [apr_encode.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-167) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c6abc19fc9e0d94b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L99)

  Convert base16 (hex) and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the decoding is not
  possible (see apr_decode_base16 errors).

  **Call shape [`apr_pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L99):**

  ```lm2
  document\binary\apr\pdecode_base16(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1528)

  Source: [apr_encode.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-609) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81) · [apr_encode.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-623) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_226196d816cff592).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L113)

  Convert base32 or base32hex with or without padding to text data, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the decoding is not
  possible (see apr_decode_base32 errors).

  **Call shape [`apr_pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L113):**

  ```lm2
  document\binary\apr\pdecode_base32(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1162)

  Source: [apr_encode.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-445) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81) · [apr_encode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-460) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_297ece0fd111b1f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127)

  Convert base64 or base64url with or without padding to text data, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the decoding is not
  possible (see apr_decode_base64_binary errors).

  **Call shape [`apr_pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127):**

  ```lm2
  document\binary\apr\pdecode_base64(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-579)

  Source: [apr_encode.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-278) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81) · [apr_encode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-294) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d51f3374bdae55f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L141)

  Convert text data to base16 (hex), and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the encoding is not
  possible (see apr_encode_base16 errors).

  **Call shape [`apr_pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L141):**

  ```lm2
  document\binary\apr\pencode_base16(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-1322)

  Source: [apr_encode.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-524) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81) · [apr_encode.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-539) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6faed1cb2468169b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L155)

  Convert text data to base32, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the encoding is not
  possible (see apr_encode_base32 errors).

  **Call shape [`apr_pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L155):**

  ```lm2
  document\binary\apr\pencode_base32(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-849)

  Source: [apr_encode.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-360) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81) · [apr_encode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-375) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8425c9b9605718ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L170)

  Convert text data to base64, and return the results from a pool.

  **Result:** A NUL terminated string allocated from the pool on success,
  or NULL if src is NULL or allocation failed or the encoding is not
  possible (see apr_encode_base64 errors).

  **Call shape [`apr_pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L170):**

  ```lm2
  document\binary\apr\pencode_base64(input_p input_src input_slen input_flags input_len)
  ```

  **C implementation:** [apr_encode.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=en#line-346)

  Source: [apr_encode.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-191) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81) · [apr_encode.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=en#line-207) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_68b889904b38692e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15550)

  Puts the data of length `length` in `raw` into to the encoding buffer of \a encoder. This function can be used if you have stored CBOR encoded data and want to push it to your current encoding buffer. Be aware, you are responsible for the data in `raw` is valid and that the validity of the resulting stream after this operation remains valid.

  **Call shape [`cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15550):**

  ```lm2
  document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: CborError cbor_encode_byte_string

  </details>

  **C implementation:** [cborencoder.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-489)

  Source: [cborencoder.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-480) · [cbor.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-253) · [LMX adapter: document.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15537)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_19d3364e050caf23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:253 (tinycbor: cbor_encode_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-253) · [LMX adapter: document.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15537)

- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15651)

  Creates a CBOR array in the CBOR stream provided by `parentEncoder` and initializes `arrayEncoder` so that items can be added to the array using the CborEncoder functions. The array must be terminated by calling either cbor_encoder_close_container() or cbor_encoder_close_container_checked() with the same `encoder` and `arrayEncoder` parameters.

  **Call shape [`cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15651):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of items inserted into the array must be exactly `length` items,
  otherwise the stream is invalid. If the number of items is not known when
  creating the array, the constant `CborIndefiniteLength` may be passed as
  length instead, and an indefinite length array is created.

  sa: cbor_encoder_create_map

  </details>

  **C implementation:** [cborencoder.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-537)

  Source: [cborencoder.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-523) · [cbor.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-270) · [LMX adapter: document.lm2:15638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15638)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b6416bcee224a875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:270 (tinycbor: cbor_encoder_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-270) · [LMX adapter: document.lm2:15638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15638)

  <a id="scenario-more_data_tinycbor_array"></a>
  **Visit TinyCBOR array items**

  Encode two integers into an array with a declared length. Checked container closure detects a mismatch between the declared and actual element count.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_tinycbor.lm2"

  TinycborArray:
      return: int
      run:
          [32]uint8_t: bytes
          document\binary\tinycbor\CborEncoder: encoder
          document\binary\tinycbor\CborEncoder: array
          document\binary\tinycbor\CborParser: parser
          document\binary\tinycbor\CborValue: root
          document\binary\tinycbor\CborValue: item
          int: first
          int: second
          document\binary\cbor_encoder_init(@encoder, @bytes[0], 32, 0)
          Standard\assert(document\binary\cbor_encoder_create_array(@encoder, @array, 2) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_encode_int(@array, 7) = TinyCborNative\CborNoError() && document\binary\cbor_encode_int(@array, -2) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_encoder_close_container_checked(@encoder, @array) = TinyCborNative\CborNoError())
          size_t: length := document\binary\cbor_encoder_get_buffer_size(@encoder, @bytes[0])
          Standard\assert(length = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
          Standard\assert(document\binary\cbor_parser_init(@bytes[0], length, 0, @parser, @root) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_value_enter_container(@root, @item) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_value_get_int(@item, @first) = TinyCborNative\CborNoError() && first = 7)
          Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_value_get_int(@item, @second) = TinyCborNative\CborNoError() && second = -2)
          Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@item))
          Standard\assert(document\binary\cbor_value_leave_container(@root, @item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@root))
          Standard\puts("TinyCBOR array: 7, -2; 3 bytes")
          return: 0
  ```

  Read 7 and -2 by advancing the iterator, then verify the array and complete input are exhausted. Output uses the same canonical bytes 82 07 21.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.lm3&lang=en&ref=main#line-1)

- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15668)

  Creates a CBOR map in the CBOR stream provided by `parentEncoder` and initializes `mapEncoder` so that items can be added to the map using the CborEncoder functions. The map must be terminated by calling either cbor_encoder_close_container() or cbor_encoder_close_container_checked() with the same `encoder` and `mapEncoder` parameters.

  **Call shape [`cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15668):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of pair of items inserted into the map must be exactly `length`
  items, otherwise the stream is invalid. If the number is not known
  when creating the map, the constant `CborIndefiniteLength` may be passed as
  length instead, and an indefinite length map is created.

  Implementation limitation:  TinyCBOR cannot encode more than SIZE_MAX/2
  key-value pairs in the stream. If the length `length` is larger than this
  value (and is not `CborIndefiniteLength`), this function returns error
  CborErrorDataTooLarge.

  sa: cbor_encoder_create_array

  </details>

  **C implementation:** [cborencoder.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-561)

  Source: [cborencoder.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-542) · [cbor.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-271) · [LMX adapter: document.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15655)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_51dca7d4afcb8b06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:271 (tinycbor: cbor_encoder_create_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-271) · [LMX adapter: document.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15655)

- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15815)

  **Call shape [`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15815):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
  ```

  **Implementation in header:** [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280) · [LMX adapter: document.lm2:15808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15808)

  Source: [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280) · [LMX adapter: document.lm2:15808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15808)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b4614a8ac8da2f6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:280 (tinycbor: cbor_encoder_get_buffer_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280) · [LMX adapter: document.lm2:15808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15808)

- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15706)

  Initializes a CborEncoder structure `encoder` by pointing it to buffer \a buffer of size `size.` The `flags` field is currently unused and must be zero.

  **Call shape [`cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15706):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
  ```

  **C implementation:** [cborencoder.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-195)

  Source: [cborencoder.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-190) · [cbor.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-241) · [LMX adapter: document.lm2:15694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15694)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1cbc8a834cc08c9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:241 (tinycbor: cbor_encoder_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-241) · [LMX adapter: document.lm2:15694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15694)

- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15473)

  **Call shape [`cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15473):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
  ```

  **C implementation:** [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-203)

  Source: [cbor.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-242) · [LMX adapter: document.lm2:15464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15464) · [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-203)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0c0b86380a757226).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:242 (tinycbor: cbor_encoder_init_writer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-242) · [LMX adapter: document.lm2:15464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15464)

- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2381)

  Writes false to the backend

  **Call shape [`cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2381):**

  ```lm2
  document\binary\cmp\cmp_write_false(input_ctx)
  ```

  **C implementation:** [cmp.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1002)

  Source: [cmp.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-170) · [LMX adapter: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360) · [cmp.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-171) · [LMX adapter: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a983a6e7bdc377da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:171 (cmp: cmp_write_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-171) · [LMX adapter: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L2108)

  **Call shape [`cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L2108):**

  ```lm2
  document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1258)

  Source: [cmp.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-438) · [LMX adapter: document.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_5591b46df7cfe23f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:438 (cmp: cmp_write_fixarray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-438) · [LMX adapter: document.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

<a id="example-capi_4995926417c4fdcd"></a>
#### LMX example · `apr_base64_encode_len`

Size a Base64 destination for three input bytes, including the terminating zero.

```lm2
Base64Capacity:
    return: int
    run:
        int: sourceBytes := 3
        return: document\binary\apr_util\base64_encode_len(sourceBytes)
```

Three bytes encode to four characters. With the terminator the result needs 5 bytes.

[`apr_base64_encode_len`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4995926417c4fdcd) · [Reference inputs](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L61)

**Practical examples**

- [Build a public URL from parsed components](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#scenario-more_systems_apu_uri_components)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### LMX example · `cbor_encoder_get_buffer_size`

Use `cbor_encode_uint` to write 24 into an eight-byte buffer. Measure the result using the original buffer pointer.

```lm2
EncodedBytes:
    const: @document\binary\tinycbor\CborEncoder: encoder
    const: @uint8_t: buffer
    return: size_t
    run:
        return: document\binary\tinycbor\cbor_encoder_get_buffer_size(encoder buffer)
```

The length is 2. The first CBOR byte signals the encoding and the second holds 24.

[`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b4614a8ac8da2f6c) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L77)

**Practical examples**

- [Visit TinyCBOR array items](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#scenario-more_data_tinycbor_array)
