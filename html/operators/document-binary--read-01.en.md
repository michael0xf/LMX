# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_cmp.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L652) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2788) | MessagePack readers, writers, tags and trees. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L555) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8649) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15475) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10538)

  Enter an array for decoding in bounded mode.

  **Call shape [`QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10538):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_NO_MORE_ITEMS. Other methods like QCBORDecode_GetInt64(),
  QCBORDecode_GetBignum() and such may also called until
  QCBORDecode_GetError() doesn't return QCBOR_SUCCESS.

  Another option is to get the array item count from
  pItem->val.uCount, but note that that will not work with
  indefinte-length arrays, where as QCBORDecode_GetError() will.

  Nested decoding of arrays may be handled by calling
  QCBORDecode_EnterArray() or by using QCBORDecode_VGetNext() to
  descend into and back out of the nested array.

  QCBORDecode_Rewind() can be called to restart decoding from the
  first item in the array.

  When all decoding in an array is complete, QCBORDecode_ExitArray() must
  be called. It is a decoding error to not have a corresponding call
  to QCBORDecode_ExitArray() for every call to QCBORDecode_EnterArray().
  If not, `QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN` will be returned when
  QCBORDecode_Finish() is called.

  After QCBORDecode_ExitArray() is called the traversal cusor is at
  the item right after the array. This is true whether or not all
  items in the array were consumed. QCBORDecode_ExitArray() can even
  be called right after QCBORDecode_EnterArray() as a way to skip
  over an array and all its contents.

  This works the same for definite and indefinite length arrays.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  If attempting to enter a data item that is not an array
  QCBOR_ERR_UNEXPECTED_TYPE wil be set.

  Nested arrays and maps may be entered to a depth of
  QCBOR_MAX_ARRAY_NESTING.

  See also QCBORDecode_ExitArray(), QCBORDecode_EnterMap(),
  QCBORDecode_EnterBstrWrapped() and QCBORDecode_GetArray().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2256) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527)

  Source: [qcbor_spiffy_decode.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-650) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527) · [qcbor_spiffy_decode.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-705) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a6c23271a94b39e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:705 (qcbor: QCBORDecode_EnterArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-705) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527)

- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9947)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9947):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
  ```

  **C implementation:** [qcbor_decode.c:4116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4116)

  Source: [qcbor_decode.c:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4112) · [qcbor_spiffy_decode.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-708) · [LMX adapter: document.lm2:9940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9940)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_84785822a1b275a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:708 (qcbor: QCBORDecode_EnterArrayFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-708) · [LMX adapter: document.lm2:9940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9940)

- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9403)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9403):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
  ```

  **C implementation:** [qcbor_decode.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4131)

  Source: [qcbor_decode.c:4127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4127) · [qcbor_spiffy_decode.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-711) · [LMX adapter: document.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_72788ab6dad08ce3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:711 (qcbor: QCBORDecode_EnterArrayFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-711) · [LMX adapter: document.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396)

- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L11095)

  Decode some byte-string wrapped CBOR.

  **Call shape [`QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L11095):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4451)

  Source: [qcbor_spiffy_decode.h:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1950) · [LMX adapter: document.lm2:11068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11068) · [qcbor_spiffy_decode.h:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2002) · [LMX adapter: document.lm2:11068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11068)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2928f73f1a1cb071).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2002 (qcbor: QCBORDecode_EnterBstrWrapped)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2002) · [LMX adapter: document.lm2:11068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11068)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10304)

  **Call shape [`QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10304):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4467)

  Source: [qcbor_spiffy_decode.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2007) · [LMX adapter: document.lm2:10294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10294)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01f4e009dbd3f7e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2007 (qcbor: QCBORDecode_EnterBstrWrappedFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2007) · [LMX adapter: document.lm2:10294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10294)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9753)

  **Call shape [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9753):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4483)

  Source: [qcbor_spiffy_decode.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2013) · [LMX adapter: document.lm2:9743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9743)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b37ed48811b60e79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2013 (qcbor: QCBORDecode_EnterBstrWrappedFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2013) · [LMX adapter: document.lm2:9743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9743)

- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10564)

  Enter a map for decoding and searching.

  **Call shape [`QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10564):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2251) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527)

  Source: [qcbor_spiffy_decode.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-796) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527) · [qcbor_spiffy_decode.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-851) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68d6dd2a23e4c6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:851 (qcbor: QCBORDecode_EnterMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-851) · [LMX adapter: document.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10527)

- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9924)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9924):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
  ```

  **C implementation:** [qcbor_decode.c:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4079)

  Source: [qcbor_decode.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4075) · [qcbor_spiffy_decode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-854) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aac9a0f6db3def5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:854 (qcbor: QCBORDecode_EnterMapFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-854) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9380)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9380):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
  ```

  **C implementation:** [qcbor_decode.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4096)

  Source: [qcbor_decode.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4092) · [qcbor_spiffy_decode.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-857) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6879d6e6fc80f44e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:857 (qcbor: QCBORDecode_EnterMapFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-857) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L14143)

  Exit an array that has been enetered.

  **Call shape [`QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L14143):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2262) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  Source: [qcbor_spiffy_decode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-714) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134) · [qcbor_spiffy_decode.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-732) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0aca1ce275336039).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:732 (qcbor: QCBORDecode_ExitArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-732) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L14151)

  Exit some bstr-wrapped CBOR has been enetered.

  **Call shape [`QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L14151):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4499)

  Source: [qcbor_decode.c:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4495) · [qcbor_spiffy_decode.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2019) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e5e2233ceb82b1b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2033 (qcbor: QCBORDecode_ExitBstrWrapped)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2033) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L14161)

  Exit a map that has been enetered.

  **Call shape [`QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L14161):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2268) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  Source: [qcbor_spiffy_decode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-860) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134) · [qcbor_spiffy_decode.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-878) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d9b3ce434185c7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:878 (qcbor: QCBORDecode_ExitMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-878) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9979)

  **Call shape [`QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9979):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2300) · [LMX adapter: document.lm2:9969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9969)

  Source: [qcbor_spiffy_decode.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-784) · [LMX adapter: document.lm2:9969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9969)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfccf4ca4e04e607).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:784 (qcbor: QCBORDecode_GetArrayFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-784) · [LMX adapter: document.lm2:9969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9969)

- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435)

  **Call shape [`QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2316) · [LMX adapter: document.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9425)

  Source: [qcbor_spiffy_decode.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-790) · [LMX adapter: document.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9425)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_106eec530b745175).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:790 (qcbor: QCBORDecode_GetArrayFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-790) · [LMX adapter: document.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9425)

- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10282)

  **Call shape [`QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10282):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2832) · [LMX adapter: document.lm2:10272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10272)

  Source: [qcbor_spiffy_decode.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1777) · [LMX adapter: document.lm2:10272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10272)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ef0e3b8ac8d35bdb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1777 (qcbor: QCBORDecode_GetB64InMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1777) · [LMX adapter: document.lm2:10272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10272)

- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9731)

  **Call shape [`QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9731):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2848) · [LMX adapter: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9721)

  Source: [qcbor_spiffy_decode.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1783) · [LMX adapter: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9721)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b341e277a9e0c08c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1783 (qcbor: QCBORDecode_GetB64InMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1783) · [LMX adapter: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9721)

- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10290)

  **Call shape [`QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10290):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2879) · [LMX adapter: document.lm2:10272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10272)

  Source: [qcbor_spiffy_decode.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1814) · [LMX adapter: document.lm2:10272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10272)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_63a3d6d4803e202d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1814 (qcbor: QCBORDecode_GetB64URLInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1814) · [LMX adapter: document.lm2:10272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10272)

- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9739)

  **Call shape [`QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9739):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2895) · [LMX adapter: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9721)

  Source: [qcbor_spiffy_decode.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1820) · [LMX adapter: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9721)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b53fb4b2bbd70442).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1820 (qcbor: QCBORDecode_GetB64URLInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1820) · [LMX adapter: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9721)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10231)

  **Call shape [`QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10231):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7309)

  Source: [qcbor_spiffy_decode.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1694) · [LMX adapter: document.lm2:10214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10214)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_911b17b72d9bfc62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1694 (qcbor: QCBORDecode_GetBigFloatBigInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1694) · [LMX adapter: document.lm2:10214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10214)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9688)

  **Call shape [`QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9688):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7342)

  Source: [qcbor_spiffy_decode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1703) · [LMX adapter: document.lm2:9671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9671)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a74b2b12c64faf8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1703 (qcbor: QCBORDecode_GetBigFloatBigInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1703) · [LMX adapter: document.lm2:9671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9671)

- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10448)

  **Call shape [`QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10448):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7219)

  Source: [qcbor_spiffy_decode.h:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1646) · [LMX adapter: document.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10437)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2188b27a74c9fdc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1646 (qcbor: QCBORDecode_GetBigFloatInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1646) · [LMX adapter: document.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10437)

- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9897)

  **Call shape [`QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9897):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7248)

  Source: [qcbor_spiffy_decode.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1653) · [LMX adapter: document.lm2:9886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9886)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2a9603369b985c79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1653 (qcbor: QCBORDecode_GetBigFloatInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1653) · [LMX adapter: document.lm2:9886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9886)

- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10401)

  **Call shape [`QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10401):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **C implementation:** [qcbor_decode.c:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4979)

  Source: [qcbor_spiffy_decode.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1457) · [LMX adapter: document.lm2:10389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10389)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_08e421a21f242338).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1457 (qcbor: QCBORDecode_GetBignumInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1457) · [LMX adapter: document.lm2:10389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10389)

- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9850)

  **Call shape [`QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9850):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **C implementation:** [qcbor_decode.c:5002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5002)

  Source: [qcbor_spiffy_decode.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1464) · [LMX adapter: document.lm2:9838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9838)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d7edbfc5536ee5b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1464 (qcbor: QCBORDecode_GetBignumInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1464) · [LMX adapter: document.lm2:9838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9838)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10368)

  **Call shape [`QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10368):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3036) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

  Source: [qcbor_spiffy_decode.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1937) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c36eb74f122f813a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1937 (qcbor: QCBORDecode_GetBinaryUUIDInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1937) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9817)

  **Call shape [`QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9817):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3052) · [LMX adapter: document.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9807)

  Source: [qcbor_spiffy_decode.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1943) · [LMX adapter: document.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9807)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5cdc575c2bfcd25f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1943 (qcbor: QCBORDecode_GetBinaryUUIDInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1943) · [LMX adapter: document.lm2:9807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9807)

- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L10052)

  **Call shape [`QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L10052):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
  ```

  **C implementation:** [qcbor_decode.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4579)

  Source: [qcbor_spiffy_decode.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1144) · [LMX adapter: document.lm2:10044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10044)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_834b21dd3cd1a045).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1144 (qcbor: QCBORDecode_GetBoolInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1144) · [LMX adapter: document.lm2:10044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10044)

- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9509)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9509):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
  ```

  **C implementation:** [qcbor_decode.c:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4593)

  Source: [qcbor_decode.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4589) · [qcbor_spiffy_decode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1149) · [LMX adapter: document.lm2:9500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9500)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a7f35d7f0e950820).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1149 (qcbor: QCBORDecode_GetBoolInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1149) · [LMX adapter: document.lm2:9500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9500)

- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10000)

  **Call shape [`QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10000):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2541) · [LMX adapter: document.lm2:9992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9992)

  Source: [qcbor_spiffy_decode.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-478) · [LMX adapter: document.lm2:9992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9992)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3c090c61e6666667).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:478 (qcbor: QCBORDecode_GetByteStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-478) · [LMX adapter: document.lm2:9992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9992)

- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9456)

  **Call shape [`QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9456):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2555) · [LMX adapter: document.lm2:9448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9448)

  Source: [qcbor_spiffy_decode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-483) · [LMX adapter: document.lm2:9448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9448)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e2b4c2e5e0bbe7f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:483 (qcbor: QCBORDecode_GetByteStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-483) · [LMX adapter: document.lm2:9448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9448)

- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10318)

  **Call shape [`QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10318):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2688) · [LMX adapter: document.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10308)

  Source: [qcbor_spiffy_decode.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1254) · [LMX adapter: document.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7bb249e46163df25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1254 (qcbor: QCBORDecode_GetDateStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1254) · [LMX adapter: document.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10308)

- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9767)

  **Call shape [`QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9767):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2704) · [LMX adapter: document.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9757)

  Source: [qcbor_spiffy_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9757)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c867b9752a83652e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1260 (qcbor: QCBORDecode_GetDateStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9757)

- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10326)

  **Call shape [`QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10326):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2735) · [LMX adapter: document.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10308)

  Source: [qcbor_spiffy_decode.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1290) · [LMX adapter: document.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a465f4c36b50bb92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1290 (qcbor: QCBORDecode_GetDaysStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1290) · [LMX adapter: document.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10308)

- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9775)

  **Call shape [`QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9775):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2751) · [LMX adapter: document.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9757)

  Source: [qcbor_spiffy_decode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1296) · [LMX adapter: document.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9757)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6b38df4a184f64e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1296 (qcbor: QCBORDecode_GetDaysStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1296) · [LMX adapter: document.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9757)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10251)

  **Call shape [`QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10251):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7124)

  Source: [qcbor_spiffy_decode.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1594) · [LMX adapter: document.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10235)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba9538e5e36ec1a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1594 (qcbor: QCBORDecode_GetDecimalFractionBigInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1594) · [LMX adapter: document.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10235)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9700)

  **Call shape [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9700):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7158)

  Source: [qcbor_spiffy_decode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1603) · [LMX adapter: document.lm2:9671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9671)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_99f1713232cc2a93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1603 (qcbor: QCBORDecode_GetDecimalFractionBigInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1603) · [LMX adapter: document.lm2:9671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9671)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10457)

  **Call shape [`QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10457):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7034)

  Source: [qcbor_spiffy_decode.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1527) · [LMX adapter: document.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10437)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5bb981e04cc1f85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1527 (qcbor: QCBORDecode_GetDecimalFractionInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1527) · [LMX adapter: document.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10437)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9912)

  **Call shape [`QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9912):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7063)

  Source: [qcbor_spiffy_decode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1534) · [LMX adapter: document.lm2:9901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9901)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48aee0961251bbd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1534 (qcbor: QCBORDecode_GetDecimalFractionInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1534) · [LMX adapter: document.lm2:9901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9901)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10095)

  **Call shape [`QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10095):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **C implementation:** [qcbor_decode.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6635)

  Source: [qcbor_spiffy_decode.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-635) · [LMX adapter: document.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10085)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4a600a216af48471).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:635 (qcbor: QCBORDecode_GetDoubleConvertAllInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-635) · [LMX adapter: document.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10085)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9552)

  **Call shape [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9552):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **C implementation:** [qcbor_decode.c:6668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6668)

  Source: [qcbor_spiffy_decode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-641) · [LMX adapter: document.lm2:9542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9542)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_811c49839eea803e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:641 (qcbor: QCBORDecode_GetDoubleConvertAllInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-641) · [LMX adapter: document.lm2:9542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9542)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10103)

  **Call shape [`QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10103):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2466) · [LMX adapter: document.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10085)

  Source: [qcbor_spiffy_decode.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-594) · [LMX adapter: document.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10085)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0552689181f9a7f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:594 (qcbor: QCBORDecode_GetDoubleConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-594) · [LMX adapter: document.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10085)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9560)

  **Call shape [`QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9560):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2480) · [LMX adapter: document.lm2:9542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9542)

  Source: [qcbor_spiffy_decode.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-600) · [LMX adapter: document.lm2:9542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9542)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db27994ce0e48d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:600 (qcbor: QCBORDecode_GetDoubleConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-600) · [LMX adapter: document.lm2:9542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9542)

- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L10025)

  **Call shape [`QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L10025):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2500) · [LMX adapter: document.lm2:10017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10017)

  Source: [qcbor_spiffy_decode.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-547) · [LMX adapter: document.lm2:10017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10017)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2df94aaed52fd87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:547 (qcbor: QCBORDecode_GetDoubleInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-547) · [LMX adapter: document.lm2:10017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10017)

- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9481)

  **Call shape [`QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9481):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2511) · [LMX adapter: document.lm2:9473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9473)

  Source: [qcbor_spiffy_decode.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-552) · [LMX adapter: document.lm2:9473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9473)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b67c2aa9cc2be09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:552 (qcbor: QCBORDecode_GetDoubleInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-552) · [LMX adapter: document.lm2:9473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9473)

- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10432)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Call shape [`QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10432):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
  ```

  **C implementation:** [qcbor_decode.c:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4761)

  Source: [qcbor_decode.c:4757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4757) · [qcbor_spiffy_decode.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1351) · [LMX adapter: document.lm2:10421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10421)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_02a1ddd2f526091c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1351 (qcbor: QCBORDecode_GetEpochDateInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1351) · [LMX adapter: document.lm2:10421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10421)

- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9881)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Call shape [`QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9881):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
  ```

  **C implementation:** [qcbor_decode.c:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4776)

  Source: [qcbor_decode.c:4772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4772) · [qcbor_spiffy_decode.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1357) · [LMX adapter: document.lm2:9870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9870)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0fa4bd328b692ff6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1357 (qcbor: QCBORDecode_GetEpochDateInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1357) · [LMX adapter: document.lm2:9870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9870)

- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10417)

  Public function, see header qcbor/qcbor_decode.h

  **Call shape [`QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10417):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
  ```

  **C implementation:** [qcbor_decode.c:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4857)

  Source: [qcbor_decode.c:4853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4853) · [qcbor_spiffy_decode.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1388) · [LMX adapter: document.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10406)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db441bd5632fbb0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1388 (qcbor: QCBORDecode_GetEpochDaysInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1388) · [LMX adapter: document.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10406)

- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9866)

  Public function, see header qcbor/qcbor_decode.h

  **Call shape [`QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9866):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
  ```

  **C implementation:** [qcbor_decode.c:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4872)

  Source: [qcbor_decode.c:4868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4868) · [qcbor_spiffy_decode.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1394) · [LMX adapter: document.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9855)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5f5771a986bcb2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1394 (qcbor: QCBORDecode_GetEpochDaysInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1394) · [LMX adapter: document.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9855)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10137)

  **Call shape [`QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10137):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **C implementation:** [qcbor_decode.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5828)

  Source: [qcbor_spiffy_decode.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-343) · [LMX adapter: document.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1adb48ac336f51ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:343 (qcbor: QCBORDecode_GetInt64ConvertAllInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-343) · [LMX adapter: document.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10126)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9594)

  **Call shape [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9594):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **C implementation:** [qcbor_decode.c:5861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5861)

  Source: [qcbor_spiffy_decode.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-349) · [LMX adapter: document.lm2:9583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9583)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec5424325926d34e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:349 (qcbor: QCBORDecode_GetInt64ConvertAllInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-349) · [LMX adapter: document.lm2:9583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9583)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10146)

  **Call shape [`QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10146):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2396) · [LMX adapter: document.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10126)

  Source: [qcbor_spiffy_decode.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-288) · [LMX adapter: document.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3d48bfc090753083).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:288 (qcbor: QCBORDecode_GetInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-288) · [LMX adapter: document.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10126)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9603)

  **Call shape [`QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9603):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2410) · [LMX adapter: document.lm2:9583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9583)

  Source: [qcbor_spiffy_decode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-294) · [LMX adapter: document.lm2:9583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9583)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fadd33cdeb17846d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:294 (qcbor: QCBORDecode_GetInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-294) · [LMX adapter: document.lm2:9583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9583)

- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10039)

  **Call shape [`QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10039):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2430) · [LMX adapter: document.lm2:10030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10030)

  Source: [qcbor_spiffy_decode.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-235) · [LMX adapter: document.lm2:10030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10030)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ee64f8dd8efc3884).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:235 (qcbor: QCBORDecode_GetInt64InMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-235) · [LMX adapter: document.lm2:10030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10030)

- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9495)

  **Call shape [`QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9495):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2441) · [LMX adapter: document.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9486)

  Source: [qcbor_spiffy_decode.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-240) · [LMX adapter: document.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9486)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd03128b56f6de1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:240 (qcbor: QCBORDecode_GetInt64InMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-240) · [LMX adapter: document.lm2:9486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9486)

- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10267)

  Get an item in map by label and type.

  **Call shape [`QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10267):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_MAP_NOT_ENTERED is set.

  The map is searched for an item of the requested label and type.
  QCBOR_TYPE_ANY can be given to search for the label without
  matching the type.

  This will always search the entire map. This will always perform
  duplicate label detection, setting `QCBOR_ERR_DUPLICATE_LABEL`
  if there is more than one occurance of the label being searched
  for.

  Duplicate label detection is performed for the item being sought
  and only for the item being sought.

  This performs a full decode of every item in the map being
  searched which involves a full traversal of every item. For maps
  with little nesting, this is of little consequence, but may be of
  consequence for large deeply nested CBOR structures on slow CPUs.

  The position of the traversal cursor is not changed.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  See also QCBORDecode_GetItemsInMap() for error discussion.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3535)

  Source: [qcbor_decode.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3531) · [qcbor_spiffy_decode.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-966) · [LMX adapter: document.lm2:10256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10256)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01056ac818259299).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1001 (qcbor: QCBORDecode_GetItemInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1001) · [LMX adapter: document.lm2:10256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10256)

- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9716)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9716):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3574)

  Source: [qcbor_decode.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3570) · [qcbor_spiffy_decode.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1007) · [LMX adapter: document.lm2:9705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9705)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b66ba4262de31122).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1007 (qcbor: QCBORDecode_GetItemInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1007) · [LMX adapter: document.lm2:9705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9705)

- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10523)

  Get multiple labeled items from a CBOR map efficiently.

  **Call shape [`QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10523):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pItemList is an array of up to `QCBOR_DECODE_MAX_GET_ITEMS` items,
  terminated by an item with `uLabelType` == `QCBOR_TYPE_NONE`.

  On input, each item in `pItemList` specifies:
  - A label to search for (`uLabelType` and `label` fields).
  - An expected CBOR type (`uDataType`).
  - To match any type regardless of its CBOR type, set `uDataType` to
  QCBOR_TYPE_ANY.

  On output, each item in `pItemList` may contain a found item:
  - `uDataType` is the data type for found items or `QCBOR_TYPE_NONE`
  if the label was not matched.
  - `value` is the value of the found item.

  This is CPU-efficient because the map is traversed only once,
  rather than scanning for each label individually.

  This function returns maps and arrays contained within the map, but
  does not provide a way to descend into or decode them. To process
  nested maps and arrays, use functions like
  QCBORDecode_EnterMapFromMapN(), QCBORDecode_EnterArrayFromMapN(),
  and similar.

  The cursor position in the decoder is preserved; it is not advanced
  by this function.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  This function may set the following errors:

  - `QCBOR_ERR_MAP_NOT_ENTERED` --- called before entering a map
  with QCBORDecode_EnterMap() or similar.

  - `QCBOR_ERR_DUPLICATE_LABEL` --- One of the labels being
  searched for is duplicated in the input CBOR.

  - `QCBOR_ERR_HIT_END` --- and other well-formedness errors as
  per QCBORDecode_IsNotWellFormedError().

  - `QCBOR_ERR_UNEXPECTED_TYPE` --- The type of a found item does
  not match the expected `uDataType.`

  - `QCBOR_ERR_ARRAY_NESTING_TOO_DEEP` --- and other QCBOR implementation
  Limitations errors.

  Because the entire map is traversed, these errors can occur on
  unrelated items—not just those being searched for.

  Public function, see header qcbor/qcbor_decode.h file

  sa: QCBORDecode_GetItemInMapN(), QCBORDecode_GetItemInMapSZ() and
  QCBORDecode_GetItemsInMapWithCallback().

  </details>

  **C implementation:** [qcbor_decode.c:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3986)

  Source: [qcbor_decode.c:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3982) · [qcbor_spiffy_decode.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1013) · [LMX adapter: document.lm2:10516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10516)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a9f0d8abb54d91b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1072 (qcbor: QCBORDecode_GetItemsInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1072) · [LMX adapter: document.lm2:10516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10516)

- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10646)

  Get a group of labeled items all at once from a map with a callback.

  **Call shape [`QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10646):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORItemCallback
  QCBORItemCallback that is called on
  unmatched items.

  This searchs a map like QCBORDecode_GetItemsInMap(), but calls a
  callback on items not matched rather than ignoring them. If @c
  pItemList is empty, the call back will be called on every item in the
  map.

  Like QCBORDecode_GetItemsInMap(), this only matches and calls back on
  the items at the top level of the map entered. Items in nested
  maps and arrays are skipped over and not candidate for matching or the
  callback.

  See QCBORItemCallback() for error handling.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3996)

  Source: [qcbor_decode.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3992) · [qcbor_spiffy_decode.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1094) · [LMX adapter: document.lm2:10635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10635)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b10f3f342b58df9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1119 (qcbor: QCBORDecode_GetItemsInMapWithCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1119) · [LMX adapter: document.lm2:10635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10635)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10385)

  **Call shape [`QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10385):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2984) · [LMX adapter: document.lm2:10373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10373)

  Source: [qcbor_spiffy_decode.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1899) · [LMX adapter: document.lm2:10373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea5e1eb3196af387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1899 (qcbor: QCBORDecode_GetMIMEMessageInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1899) · [LMX adapter: document.lm2:10373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10373)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9834)

  **Call shape [`QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9834):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3002) · [LMX adapter: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9822)

  Source: [qcbor_spiffy_decode.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1907) · [LMX adapter: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9822)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_89e0775921dbb7e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1907 (qcbor: QCBORDecode_GetMIMEMessageInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1907) · [LMX adapter: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9822)

- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9987)

  **Call shape [`QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9987):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2347) · [LMX adapter: document.lm2:9969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9969)

  Source: [qcbor_spiffy_decode.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-930) · [LMX adapter: document.lm2:9969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9969)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fd9c983236d57170).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:930 (qcbor: QCBORDecode_GetMapFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-930) · [LMX adapter: document.lm2:9969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9969)

- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9443)

  **Call shape [`QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9443):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2363) · [LMX adapter: document.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9425)

  Source: [qcbor_spiffy_decode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-936) · [LMX adapter: document.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9425)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5e71383d045ac66).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:936 (qcbor: QCBORDecode_GetMapFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-936) · [LMX adapter: document.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9425)

- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9930)

  **Call shape [`QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9930):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2628) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

  Source: [qcbor_spiffy_decode.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1168) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_695e6a75d6ff24cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1168 (qcbor: QCBORDecode_GetNullInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1168) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9386)

  **Call shape [`QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9386):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2636) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  Source: [qcbor_spiffy_decode.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1172) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5bd69e163543174).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1172 (qcbor: QCBORDecode_GetNullInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1172) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10340)

  **Call shape [`QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10340):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2927) · [LMX adapter: document.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10330)

  Source: [qcbor_spiffy_decode.h:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1849) · [LMX adapter: document.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10330)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c7bc51f1783517d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1849 (qcbor: QCBORDecode_GetRegexInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1849) · [LMX adapter: document.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10330)

- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9789)

  **Call shape [`QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9789):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2943) · [LMX adapter: document.lm2:9779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9779)

  Source: [qcbor_spiffy_decode.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1855) · [LMX adapter: document.lm2:9779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9779)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a140aa3aab0ab591).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1855 (qcbor: QCBORDecode_GetRegexInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1855) · [LMX adapter: document.lm2:9779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9779)

- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L10080)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L10080):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
  ```

  **C implementation:** [qcbor_decode.c:4668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4668)

  Source: [qcbor_decode.c:4664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4664) · [qcbor_spiffy_decode.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1218) · [LMX adapter: document.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10071)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_04e2d4372bf0581d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1218 (qcbor: QCBORDecode_GetSimpleInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1218) · [LMX adapter: document.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10071)

- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9537)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9537):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
  ```

  **C implementation:** [qcbor_decode.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4681)

  Source: [qcbor_decode.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4677) · [qcbor_spiffy_decode.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1223) · [LMX adapter: document.lm2:9528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9528)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7b6bcef90ca90c5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1223 (qcbor: QCBORDecode_GetSimpleInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1223) · [LMX adapter: document.lm2:9528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9528)

- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10012)

  **Call shape [`QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10012):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2585) · [LMX adapter: document.lm2:10004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10004)

  Source: [qcbor_spiffy_decode.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-508) · [LMX adapter: document.lm2:10004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10004)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b6d5d2cfd99dec7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:508 (qcbor: QCBORDecode_GetTextStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-508) · [LMX adapter: document.lm2:10004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10004)

- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9468)

  **Call shape [`QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9468):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2602) · [LMX adapter: document.lm2:9460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9460)

  Source: [qcbor_spiffy_decode.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-513) · [LMX adapter: document.lm2:9460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9460)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2560018ff2cb1db7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:513 (qcbor: QCBORDecode_GetTextStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-513) · [LMX adapter: document.lm2:9460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9460)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10181)

  **Call shape [`QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10181):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **C implementation:** [qcbor_decode.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6223)

  Source: [qcbor_spiffy_decode.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-446) · [LMX adapter: document.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10170)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_310a2dfb181804d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:446 (qcbor: QCBORDecode_GetUInt64ConvertAllInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-446) · [LMX adapter: document.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10170)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9638)

  **Call shape [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9638):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **C implementation:** [qcbor_decode.c:6256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6256)

  Source: [qcbor_spiffy_decode.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-452) · [LMX adapter: document.lm2:9627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9627)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9ad6ff6216da4f4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:452 (qcbor: QCBORDecode_GetUInt64ConvertAllInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-452) · [LMX adapter: document.lm2:9627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9627)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10190)

  **Call shape [`QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10190):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2194) · [LMX adapter: document.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10170)

  Source: [qcbor_spiffy_decode.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-415) · [LMX adapter: document.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10170)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ca8f441ec027697).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:415 (qcbor: QCBORDecode_GetUInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-415) · [LMX adapter: document.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10170)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9647)

  **Call shape [`QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9647):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2208) · [LMX adapter: document.lm2:9627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9627)

  Source: [qcbor_spiffy_decode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-421) · [LMX adapter: document.lm2:9627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9627)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_da46b3f11f7aa5ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:421 (qcbor: QCBORDecode_GetUInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-421) · [LMX adapter: document.lm2:9627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9627)

- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10066)

  **Call shape [`QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10066):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2228) · [LMX adapter: document.lm2:10057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10057)

  Source: [qcbor_spiffy_decode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-375) · [LMX adapter: document.lm2:10057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10057)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2fb9c759a0a3e8e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:375 (qcbor: QCBORDecode_GetUInt64InMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-375) · [LMX adapter: document.lm2:10057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10057)

- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9523)

  **Call shape [`QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9523):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2239) · [LMX adapter: document.lm2:9514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9514)

  Source: [qcbor_spiffy_decode.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-380) · [LMX adapter: document.lm2:9514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9514)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_563fe7284d056dfe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:380 (qcbor: QCBORDecode_GetUInt64InMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-380) · [LMX adapter: document.lm2:9514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9514)

- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10354)

  **Call shape [`QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10354):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2784) · [LMX adapter: document.lm2:10344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10344)

  Source: [qcbor_spiffy_decode.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1739) · [LMX adapter: document.lm2:10344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10344)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6ccdaf0d4de17daa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1739 (qcbor: QCBORDecode_GetURIInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1739) · [LMX adapter: document.lm2:10344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10344)

- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9803)

  **Call shape [`QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9803):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2800) · [LMX adapter: document.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9793)

  Source: [qcbor_spiffy_decode.h:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1745) · [LMX adapter: document.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9793)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fb62d6ebba42dfff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1745 (qcbor: QCBORDecode_GetURIInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1745) · [LMX adapter: document.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9793)

- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9936)

  **Call shape [`QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9936):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2655) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

  Source: [qcbor_spiffy_decode.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1191) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_90bbd4741ef9d6a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1191 (qcbor: QCBORDecode_GetUndefinedInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1191) · [LMX adapter: document.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9917)

- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9392)

  **Call shape [`QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9392):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2663) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  Source: [qcbor_spiffy_decode.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1195) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_26f242b70a10b3c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1195 (qcbor: QCBORDecode_GetUndefinedInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1195) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L11018)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L11018):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4160)

  Source: [qcbor_spiffy_decode.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2068) · [LMX adapter: document.lm2:11009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11009) · [qcbor_spiffy_decode.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2070) · [LMX adapter: document.lm2:11009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11009)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5b008b01cfe3c1ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2070 (qcbor: QCBORDecode_Private_EnterBoundedMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2070) · [LMX adapter: document.lm2:11009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11009)

- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10956)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10956):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
  ```

  **C implementation:** [qcbor_decode.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4299)

  Source: [qcbor_spiffy_decode.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2074) · [LMX adapter: document.lm2:10949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10949) · [qcbor_spiffy_decode.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2076) · [LMX adapter: document.lm2:10949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10949)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a15f3ff18fbde70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2076 (qcbor: QCBORDecode_Private_ExitBoundedMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2076) · [LMX adapter: document.lm2:10949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10949)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10121)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10121):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6404)

  Source: [qcbor_spiffy_decode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2112) · [LMX adapter: document.lm2:10108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10108) · [qcbor_spiffy_decode.h:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2114) · [LMX adapter: document.lm2:10108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10108)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f7b3fd051f9181b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2114 (qcbor: QCBORDecode_Private_GetDoubleConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2114) · [LMX adapter: document.lm2:10108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10108)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9578)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9578):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6433)

  Source: [qcbor_spiffy_decode.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2120) · [LMX adapter: document.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9565) · [qcbor_spiffy_decode.h:2122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2122) · [LMX adapter: document.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9565)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eebb4071c7a5f6cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2122 (qcbor: QCBORDecode_Private_GetDoubleConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2122) · [LMX adapter: document.lm2:9565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9565)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10165)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10165):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Almost-public method to decode a number and convert to int64_t (semi-private).

  </details>

  **C implementation:** [qcbor_decode.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5617)

  Source: [qcbor_decode.c:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5605) · [qcbor_spiffy_decode.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2087) · [LMX adapter: document.lm2:10151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10151)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d18962b5ec167d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2089 (qcbor: QCBORDecode_Private_GetInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2089) · [LMX adapter: document.lm2:10151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10151)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9622)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9622):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Almost-public method to decode a number and convert to int64_t (semi-private).

  </details>

  **C implementation:** [qcbor_decode.c:5645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5645)

  Source: [qcbor_decode.c:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5633) · [qcbor_spiffy_decode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2095) · [LMX adapter: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9608)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f6d5c30954f1a357).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2097 (qcbor: QCBORDecode_Private_GetInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2097) · [LMX adapter: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9608)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9964)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9964):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
  ```

  **C implementation:** [qcbor_decode.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3944)

  Source: [qcbor_spiffy_decode.h:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2158) · [LMX adapter: document.lm2:9952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9952) · [qcbor_spiffy_decode.h:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2160) · [LMX adapter: document.lm2:9952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9952)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c80661fbe60b893c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2160 (qcbor: QCBORDecode_Private_GetTaggedStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2160) · [LMX adapter: document.lm2:9952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9952)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9420)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9420):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
  ```

  **C implementation:** [qcbor_decode.c:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3969)

  Source: [qcbor_spiffy_decode.h:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2165) · [LMX adapter: document.lm2:9408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9408) · [qcbor_spiffy_decode.h:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2167) · [LMX adapter: document.lm2:9408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9408)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2428de3807fdc886).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2167 (qcbor: QCBORDecode_Private_GetTaggedStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2167) · [LMX adapter: document.lm2:9408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9408)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10209)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10209):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6028)

  Source: [qcbor_spiffy_decode.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2051) · [LMX adapter: document.lm2:10195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10195) · [qcbor_spiffy_decode.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2053) · [LMX adapter: document.lm2:10195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10195)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b2b95ee9d6aa6758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2053 (qcbor: QCBORDecode_Private_GetUInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2053) · [LMX adapter: document.lm2:10195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10195)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9666)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9666):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6057)

  Source: [qcbor_spiffy_decode.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2060) · [LMX adapter: document.lm2:9652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9652) · [qcbor_spiffy_decode.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2062) · [LMX adapter: document.lm2:9652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9652)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3a96df8b7b7e60e0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2062 (qcbor: QCBORDecode_Private_GetUInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2062) · [LMX adapter: document.lm2:9652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9652)

- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1782)

  Reads an array from the backend

  **Call shape [`cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1782):**

  ```lm2
  document\binary\cmp\cmp_read_array(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2416)

  Source: [cmp.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-311) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773) · [cmp.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-312) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_22f8817c61e3d3ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:312 (cmp: cmp_read_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-312) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1798)

  Reads a map from the backend

  **Call shape [`cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1798):**

  ```lm2
  document\binary\cmp\cmp_read_map(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2434)

  Source: [cmp.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-314) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773) · [cmp.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-315) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2240241f04c0eaf3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:315 (cmp: cmp_read_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-315) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6683)

  Reads the start of an array, returning its element count.

  **Call shape [`mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6683):**

  ```lm2
  document\binary\mpack\mpack_expect_array(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to the element count of the array.
  mpack_done_array() must be called once all elements have been read.

  warning: This call is dangerous! It does not have a size limit, and it
  does not have any way of checking whether there is enough data in the
  message (since the data could be coming from a stream.) When looping
  through the array's contents, you must check for errors on each iteration
  of the loop. Otherwise an attacker could craft a message declaring an array
  of a billion elements which would throw your parsing code into an
  infinite loop! You should strongly consider using mpack_expect_array_max()
  with a safe maximum size instead.

  </details>

  **C implementation:** [mpack-expect.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-411)

  Source: [mpack-expect.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-758) · [LMX adapter: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6677) · [mpack-expect.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-773) · [LMX adapter: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6677)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9f6760b4349cb649).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:773 (mpack: mpack_expect_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-773) · [LMX adapter: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6677)

- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4596)

  **Call shape [`mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4596):**

  ```lm2
  document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
  ```

  **C implementation:** [mpack-expect.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-454)

  Source: [mpack-expect.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-912) · [LMX adapter: document.lm2:4582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4582) · [mpack-expect.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-914) · [LMX adapter: document.lm2:4582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4582)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7ef73a778685a783).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:914 (mpack: mpack_expect_array_alloc_impl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-914) · [LMX adapter: document.lm2:4582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4582)

- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4648)

  Reads the start of an array of the exact size given.

  **Call shape [`mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4648):**

  ```lm2
  document\binary\mpack\mpack_expect_array_match(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to the element count of the array.
  mpack_done_array() must be called once all elements have been read.

  mpack_error_type if the value is not an array or if its size does
  not match the given count.

  </details>

  **C implementation:** [mpack-expect.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-419)

  Source: [mpack-expect.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-805) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641) · [mpack-expect.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-814) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d2dfe3f11d0f4cc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:814 (mpack: mpack_expect_array_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-814) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641)

- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4682)

  Reads the start of an array with a number of elements at most `max_count`, returning its element count.

  **Call shape [`mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4682):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to the element count of the array.
  mpack_done_array() must be called once all elements have been read.

  Zero is returned if an error occurs.

  mpack_error_type if the value is not an array or if its size is
  greater than max_count.

  </details>

  **Implementation in header:** [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4674)

  Source: [mpack-expect.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-789) · [LMX adapter: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4674) · [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4674)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6da1293e72cb83a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:801 (mpack: mpack_expect_array_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4674)

- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4741)

  Reads a nil node or the start of an array with a number of elements at most max_count, returning whether an array was read and placing its number of key/value pairs in count.

  **Result:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4741):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an array was read, a number of values follow equal to the element count
  of the array. `mpack_done_array`() should also be called once all elements
  have been read (only if an array was read.)

  mpack_error_type if the value is not a nil or array.

  </details>

  **C implementation:** [mpack-expect.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-441)

  Source: [mpack-expect.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-839) · [LMX adapter: document.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4728) · [mpack-expect.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-852) · [LMX adapter: document.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4728)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb47e23f4183e06d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:852 (mpack: mpack_expect_array_max_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-852) · [LMX adapter: document.lm2:4728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4728)

- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4408)

  Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.

  **Result:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4408):**

  ```lm2
  document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_1e82a50ef8dea3e4"></a>
  **LMX example · `mpack_expect_array_or_nil`**

  Record the answer from `mpack_expect_array_or_nil` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\mpack\mpack_expect_array_or_nil(reader count)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If an array was read, a number of values follow equal to the element count
  of the array. `mpack_done_array`() should also be called once all elements
  have been read (only if an array was read.)

  mpack_error_type if the value is not a nil or array.

  warning: This call is dangerous! It does not have a size limit, and it
  does not have any way of checking whether there is enough data in the
  message (since the data could be coming from a stream.) When looping
  through the array's contents, you must check for errors on each iteration
  of the loop. Otherwise an attacker could craft a message declaring an array
  of a billion elements which would throw your parsing code into an
  infinite loop! You should strongly consider using mpack_expect_array_max_or_nil()
  with a safe maximum size instead.

  </details>

  **C implementation:** [mpack-expect.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-424)

  Source: [mpack-expect.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-816) · [LMX adapter: document.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4397) · [mpack-expect.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-837) · [LMX adapter: document.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4397)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1e82a50ef8dea3e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:837 (mpack: mpack_expect_array_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-837) · [LMX adapter: document.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4397)

- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4766)

  Reads the start of an array with a number of elements in the given range, returning its element count.

  **Call shape [`mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4766):**

  ```lm2
  document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to the element count of the array.
  mpack_done_array() must be called once all elements have been read.

  min_count is returned if an error occurs.

  mpack_error_type if the value is not an array or if its size does
  not fall within the given range.

  </details>

  **C implementation:** [mpack-expect.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-304)

  Source: [mpack-expect.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-775) · [LMX adapter: document.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4757) · [mpack-expect.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-787) · [LMX adapter: document.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4757)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c3868ed453f38fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:787 (mpack: mpack_expect_array_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-787) · [LMX adapter: document.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4757)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pMantissa`, `MantissaBuffer` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11269)

  Decode the next item as a big float.

  **Call shape [`QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11269):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7191)

  Source: [qcbor_spiffy_decode.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1612) · [LMX adapter: document.lm2:11252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11252) · [qcbor_spiffy_decode.h:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1640) · [LMX adapter: document.lm2:11252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11252)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c235b44fb7f0aa02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1640 (qcbor: QCBORDecode_GetBigFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1640) · [LMX adapter: document.lm2:11252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11252)

- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10980)

  Decode the next item as a big float with a big number mantissa.

  **Call shape [`QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10980):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_BIGFLOAT and QCBORDecode_GetBigFloat().

  </details>

  **C implementation:** [qcbor_decode.c:7277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7277)

  Source: [qcbor_spiffy_decode.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1660) · [LMX adapter: document.lm2:10961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10961) · [qcbor_spiffy_decode.h:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1686) · [LMX adapter: document.lm2:10961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10961)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_649f8d0f0917d253).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1686 (qcbor: QCBORDecode_GetBigFloatBig)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1686) · [LMX adapter: document.lm2:10961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10961)

- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11206)

  Decode the next item as a big number.

  **Call shape [`QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11206):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TAG_REQUIREMENT_TAG.

  This decodes a standard CBOR big number, integer tag number of 2 or
  3, or encoded CBOR that is not a tag, but borrows the content
  format.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  The big number is in network byte order. The first byte in @c
  pValue is the most significant byte. There may be leading zeros.

  The negative value is computed as -1 - n, where n is the postive
  big number in `pValue.` There is no standard representation for
  big numbers, positive or negative in C, so this implementation
  leaves it up to the caller to apply this computation for negative
  big numbers.

  RFC 8949 preferred serialization requires that big numbers
  that fit into integers be encoded as integers. This function
  will error if the input CBOR is a type 0 or 1 integers. A
  future version of QCBOR fixes this, but in the mean time
  the application must handle this manually.

  See `Tag`-Usage for discussion on tag requirements.

  Determination of the sign of the big number depends on the tag
  requirement of the protocol using the big number. If the protocol
  requires tagging, `QCBOR_TAG_REQUIREMENT_TAG`, then the sign
  indication is in the protocol and `pbIsNegative` indicates the
  sign. If the protocol doesn't use a tag, `QCBOR_TAG_REQUIREMENT_NOT_A_TAG`,
  then the protocol design must have some way of indicating the sign.

  See also QCBORDecode_GetInt64ConvertAll(),
  QCBORDecode_GetUInt64ConvertAll() and
  QCBORDecode_GetDoubleConvertAll() which can convert big numbers.

  See also `CBOR_TAG_POS_BIGNUM`, `CBOR_TAG_NEG_BIGNUM`,
  QCBOREncode_AddTPositiveBignum(), QCBOREncode_AddTNegativeBignum(),
  QCBOR_TYPE_POSBIGNUM and `QCBOR_TYPE_NEGBIGNUM`.

  </details>

  **C implementation:** [qcbor_decode.c:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4957)

  Source: [qcbor_spiffy_decode.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1402) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194) · [qcbor_spiffy_decode.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1451) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3aed8a430d485ca3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1451 (qcbor: QCBORDecode_GetBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1451) · [LMX adapter: document.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11194)

- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10768)

  Decode the next item as a Boolean.

  **Call shape [`QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10768):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4567)

  Source: [qcbor_decode.c:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4563) · [qcbor_spiffy_decode.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1127) · [LMX adapter: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10759)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_27686f8d5cf74f40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1141 (qcbor: QCBORDecode_GetBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1141) · [LMX adapter: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10759)

- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11285)

  Decode the next item as a decimal fraction.

  **Call shape [`QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11285):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  INT64_MAX while CBOR allows the range of @c -UINT64_MAX to
  UINT64_MAX.

  Various format and type issues will result in
  QCBOR_ERR_BAD_EXP_AND_MANTISSA being set.

  See `Tag`-Usage for discussion on tag requirements.

  See also QCBORDecode_GetInt64ConvertAll(),
  QCBORDecode_GetUInt64ConvertAll() and
  QCBORDecode_GetDoubleConvertAll() which can convert big numbers.

  See also `CBOR_TAG_DECIMAL_FRACTION`,
  QCBOREncode_AddTDecimalFraction(), `QCBOR_TYPE_DECIMAL_FRACTION`
  and QCBORDecode_GetDecimalFractionBig().

  If QCBOR_DISABLE_TAGS is set, the only input this will decode is an
  array of two integers. It will set an error if the the array is
  preceded by by a tag number or if the mantissa is a big number.

  </details>

  **C implementation:** [qcbor_decode.c:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7006)

  Source: [qcbor_spiffy_decode.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1474) · [LMX adapter: document.lm2:11252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11252) · [qcbor_spiffy_decode.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1521) · [LMX adapter: document.lm2:11252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11252)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1cd7f8e99f6b4afb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1521 (qcbor: QCBORDecode_GetDecimalFraction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1521) · [LMX adapter: document.lm2:11252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11252)

- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L11004)

  Decode the next item as a decimal fraction with a big number mantissa.

  **Call shape [`QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L11004):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7092)

  Source: [qcbor_spiffy_decode.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1541) · [LMX adapter: document.lm2:10961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10961) · [qcbor_spiffy_decode.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1586) · [LMX adapter: document.lm2:10961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10961)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_674286e72af02209).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1586 (qcbor: QCBORDecode_GetDecimalFractionBig)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1586) · [LMX adapter: document.lm2:10961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10961)

- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10740)

  Decode next item into a double floating-point value.

  **Call shape [`QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10740):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_UNEXPECTED_TYPE is set.

  If floating-point HW use is disabled this will set
  QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
  encountered. If half-precision support is disabled, this will set
  QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
  is encountered.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  See also QCBORDecode_GetDoubleConvert() and
  QCBORDecode_GetDoubleConvertAll().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2494) · [LMX adapter: document.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10732)

  Source: [qcbor_spiffy_decode.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-521) · [LMX adapter: document.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10732) · [qcbor_spiffy_decode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-543) · [LMX adapter: document.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10732)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e27c798bae766011).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:543 (qcbor: QCBORDecode_GetDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-543) · [LMX adapter: document.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10732)

- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10832)

  Decode next item into a double floating-point with basic conversion.

  **Call shape [`QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10832):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_CONVERT_TYPE_XINT64 and `QCBOR_CONVERT_TYPE_FLOAT`
  conversions. If the encoded CBOR is not one of the requested types
  or a type not supported by this function, `QCBOR_ERR_UNEXPECTED_TYPE`
  is set.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  If floating-point HW use is disabled this will set
  QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
  encountered. If half-precision support is disabled, this will set
  QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number is
  encountered.

  Positive and negative integers can always be converted to
  floating-point, so this will never error on CBOR major type 0 or 1.

  Note that a large 64-bit integer can have more precision (64 bits)
  than even a double floating-point (52 bits) value, so there is loss
  of precision in some conversions.

  See also QCBORDecode_GetDouble() and QCBORDecode_GetDoubleConvertAll().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2457) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822)

  Source: [qcbor_spiffy_decode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-557) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822) · [qcbor_spiffy_decode.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-589) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2722a07809cd7d6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:589 (qcbor: QCBORDecode_GetDoubleConvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-589) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822)

- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10842)

  Decode next item as a double floating-point value with conversion.

  **Call shape [`QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10842):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_CONVERT_TYPE_FLOAT, `QCBOR_CONVERT_TYPE_BIG_NUM`,
  QCBOR_CONVERT_TYPE_DECIMAL_FRACTION and
  QCBOR_CONVERT_TYPE_BIGFLOAT.

  Big numbers, decimal fractions and big floats that are too small or
  too large to be reprented as a double floating-point number will be
  returned as plus or minus zero or infinity rather than setting an
  under or overflow error.

  There is often loss of precision in the conversion.

  See also QCBORDecode_GetDoubleConvert() and QCBORDecode_GetDoubleConvert().

  </details>

  **C implementation:** [qcbor_decode.c:6606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6606)

  Source: [qcbor_spiffy_decode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-606) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822) · [qcbor_spiffy_decode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-630) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fbc597a058dd8249).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:630 (qcbor: QCBORDecode_GetDoubleConvertAll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-630) · [LMX adapter: document.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10822)

- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10754)

  Decode next item into a signed 64-bit integer.

  **Call shape [`QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10754):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW is set.  Note that type 0
  unsigned integers can be larger than will fit in an int64_t and
  type 1 negative integers can be smaller than will fit in an
  int64_t.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  See also QCBORDecode_GetUInt64(), QCBORDecode_GetInt64Convert(),
  QCBORDecode_GetInt64ConvertAll() and QCBORDecode_GetDoubleConvert()

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2424) · [LMX adapter: document.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10745)

  Source: [qcbor_spiffy_decode.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-209) · [LMX adapter: document.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10745) · [qcbor_spiffy_decode.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-231) · [LMX adapter: document.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10745)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9d8eceb67b66215c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:231 (qcbor: QCBORDecode_GetInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-231) · [LMX adapter: document.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10745)

- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10872)

  Decode next item into a signed 64-bit integer with basic conversions.

  **Call shape [`QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10872):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uConvertTypes controls what conversions this will perform and
  thus what CBOR types will be decoded.  `uConvertType` is a bit map
  listing the conversions to be allowed. This function supports
  QCBOR_CONVERT_TYPE_XINT64 and `QCBOR_CONVERT_TYPE_FLOAT`
  conversions.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  If the CBOR data type can never be convered by this function or the
  conversion was not selected in `uConversionTypes`
  QCBOR_ERR_UNEXPECTED_TYPE is set.

  When converting floating-point values, the integer is rounded to
  the nearest integer using llround(). By default, floating-point
  suport is enabled for QCBOR.

  If floating-point HW use is disabled this will set
  QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
  encountered. If half-precision support is disabled, this will set
  QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
  is encountered.

  If floating-point usage is disabled this will set
  QCBOR_ERR_ALL_FLOAT_DISABLED if a floating point value is
  encountered.

  See also QCBORDecode_GetInt64ConvertAll() which will perform the
  same conversions as this and a lot more at the cost of adding more
  object code to your executable.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2387) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863)

  Source: [qcbor_spiffy_decode.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-245) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863) · [qcbor_spiffy_decode.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-283) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_970e70b4591166b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:283 (qcbor: QCBORDecode_GetInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-283) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863)

- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10883)

  Decode next item into a signed 64-bit integer with conversions.

  **Call shape [`QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10883):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_CONVERT_TYPE_XINT64, `QCBOR_CONVERT_TYPE_FLOAT`,
  QCBOR_CONVERT_TYPE_BIG_NUM,
  QCBOR_CONVERT_TYPE_DECIMAL_FRACTION and
  QCBOR_CONVERT_TYPE_BIGFLOAT.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  Note that most these types can support numbers much larger that can
  be represented by in a 64-bit integer, so
  QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW may often be encountered.

  When converting bignums and decimal fractions,
  QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW will be set if the result
  is below 1, unless the mantissa is zero, in which case the
  coversion is successful and the value of 0 is returned.

  See also QCBORDecode_GetInt64ConvertAll() which does some of these
  conversions, but links in much less object code. See also
  QCBORDecode_GetUInt64ConvertAll().

  This relies on CBOR tags to identify big numbers, decimal fractions
  and big floats. It will not attempt to decode non-tag CBOR that might
  be one of these.  (If QCBOR_DISABLE_TAGS is set, this is effectively
  the same as QCBORDecode_GetInt64Convert() because all the additional
  number types this decodes are tags).

  </details>

  **C implementation:** [qcbor_decode.c:5800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5800)

  Source: [qcbor_spiffy_decode.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-300) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863) · [qcbor_spiffy_decode.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-338) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1b8edb11b428be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:338 (qcbor: QCBORDecode_GetInt64ConvertAll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-338) · [LMX adapter: document.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10863)

- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10802)

  Decode next item into an unsigned 64-bit integer.

  **Call shape [`QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10802):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_NUMBER_SIGN_CONVERSION is set if the input is a negative
  integer.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  See also QCBORDecode_GetUInt64Convert() and QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2222) · [LMX adapter: document.lm2:10794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10794)

  Source: [qcbor_spiffy_decode.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-355) · [LMX adapter: document.lm2:10794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10794) · [qcbor_spiffy_decode.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-371) · [LMX adapter: document.lm2:10794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10794)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51538dae0c49d0db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:371 (qcbor: QCBORDecode_GetUInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-371) · [LMX adapter: document.lm2:10794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10794)

- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10916)

  Decode next item as an unsigned 64-bit integer with basic conversions.

  **Call shape [`QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10916):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_HW_FLOAT_DISABLED if a single-precision number is
  encountered. If half-precision support is disabled, this will set
  QCBOR_ERR_HALF_PRECISION_DISABLED if a half-precision number
  is encountered.

  If floating-point usage is disabled this will set
  QCBOR_ERR_ALL_FLOAT_DISABLED if a floating point value is
  encountered.

  See also QCBORDecode_GetUInt64Convert() and
  QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2185) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904)

  Source: [qcbor_spiffy_decode.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-385) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904) · [qcbor_spiffy_decode.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-410) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_801c46144f508163).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:410 (qcbor: QCBORDecode_GetUInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-410) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904)

- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10927)

  Decode next item into an unsigned 64-bit integer with conversions

  **Call shape [`QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10927):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
  ```

  **C implementation:** [qcbor_decode.c:6195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6195)

  Source: [qcbor_spiffy_decode.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-427) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904) · [qcbor_spiffy_decode.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-441) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec2820adcacffe4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:441 (qcbor: QCBORDecode_GetUInt64ConvertAll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-441) · [LMX adapter: document.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10904)

- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10858)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10858):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6376)

  Source: [qcbor_spiffy_decode.h:2105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2105) · [LMX adapter: document.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10847) · [qcbor_spiffy_decode.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2107) · [LMX adapter: document.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10847)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5664cafa407a243a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2107 (qcbor: QCBORDecode_Private_GetDoubleConvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2107) · [LMX adapter: document.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10847)

- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10899)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10899):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Almost-public method to decode a number and convert to int64_t (semi-private).

  </details>

  **C implementation:** [qcbor_decode.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5590)

  Source: [qcbor_decode.c:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5579) · [qcbor_spiffy_decode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2080) · [LMX adapter: document.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10888)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0522e8e7ca85bde7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2082 (qcbor: QCBORDecode_Private_GetInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2082) · [LMX adapter: document.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10888)

- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10944)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10944):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6000)

  Source: [qcbor_spiffy_decode.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2043) · [LMX adapter: document.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10932) · [qcbor_spiffy_decode.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2045) · [LMX adapter: document.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10932)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ae754ec887b38f9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2045 (qcbor: QCBORDecode_Private_GetUInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2045) · [LMX adapter: document.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10932)

- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9174)

  **Call shape [`QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9174):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431) · [LMX adapter: document.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9166)

  Source: [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431) · [LMX adapter: document.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9166)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_184149f1790c3fd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9189)

  Convert int64_t to smaller integers safely.

  **Result:** 0 on success -1 if not

  When decoding an integer, the CBOR decoder will return the value as
  an int64_t unless the integer is in the range of `INT64_MAX` and

  **Call shape [`QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9189):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UINT64_MAX. That is, unless the value is so large that it can only be
  represented as a `uint64_t`, it will be an `int64_t.`

  CBOR itself doesn't size the individual integers it carries at
  all. The only limits it puts on the major integer types is that they
  are 8 bytes or less in length. Then encoders like this one use the
  smallest number of 1, 2, 4 or 8 bytes to represent the integer based
  on its value. There is thus no notion that one data item in CBOR is
  a 1-byte integer and another is a 4-byte integer.

  The interface to this CBOR encoder only uses 64-bit integers. Some
  CBOR protocols or implementations of CBOR protocols may not want to
  work with something smaller than a 64-bit integer.  Perhaps an array
  of 1,000 integers needs to be sent and none has a value larger than
  50,000 and are represented as `uint16_t.`

  The sending / encoding side is easy. Integers are temporarily widened
  to 64-bits as a parameter passing through QCBOREncode_AddInt64() and
  encoded in the smallest way possible for their value, possibly in
  less than an `uint16_t.`

  On the decoding side the integers will be returned at `int64_t` even if
  they are small and were represented by only 1 or 2 bytes in the
  encoded CBOR. The functions here will convert integers to a small
  representation with an overflow check.

  (The decoder could have support 8 different integer types and
  represented the integer with the smallest type automatically, but
  this would have made the decoder more complex and code calling the
  decoder more complex in most use cases.  In most use cases on 64-bit
  machines it is no burden to carry around even small integers as
  64-bit values).

  </details>

  **Implementation in header:** [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420) · [LMX adapter: document.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9179)

  Source: [qcbor_decode.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1376) · [LMX adapter: document.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9179) · [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420) · [LMX adapter: document.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9179)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_546e7d5689646c22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9202)

  **Call shape [`QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9202):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442) · [LMX adapter: document.lm2:9194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9194)

  Source: [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442) · [LMX adapter: document.lm2:9194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9194)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_845ac6e0e0f25127).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9216)

  https://github.com/laurencelundblade/QCBOR/pull/243 For backwards compatibility

  **Call shape [`QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9216):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470) · [LMX adapter: document.lm2:9207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9207)

  Source: [qcbor_decode.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1463) · [LMX adapter: document.lm2:9207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9207) · [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470) · [LMX adapter: document.lm2:9207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9207)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_234fe67188b9f63a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9229)

  **Call shape [`QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9229):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453) · [LMX adapter: document.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9221)

  Source: [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453) · [LMX adapter: document.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9221)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_52eb45f95e93d967).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9242)

  **Call shape [`QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9242):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492) · [LMX adapter: document.lm2:9234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9234)

  Source: [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492) · [LMX adapter: document.lm2:9234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9234)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba828d1b854b3473).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9255)

  **Call shape [`QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9255):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481) · [LMX adapter: document.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9247)

  Source: [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481) · [LMX adapter: document.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9247)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1fc93f5293e1d3a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14385)

  Get a double out of the input buffer.

  **Result:** The double.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a double and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14385):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2535) · [LMX adapter: document.lm2:14377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14377)

  Source: [UsefulBuf.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1681) · [LMX adapter: document.lm2:14377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14377) · [UsefulBuf.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1693) · [LMX adapter: document.lm2:14377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14377)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_504386a0c9c591cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1693 (qcbor: UsefulInputBuf_GetDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1693) · [LMX adapter: document.lm2:14377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14377)

- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14397)

  Get a float out of the input buffer.

  **Result:** The float.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a float and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14397):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2527) · [LMX adapter: document.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14389)

  Source: [UsefulBuf.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1666) · [LMX adapter: document.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14389) · [UsefulBuf.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1678) · [LMX adapter: document.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14389)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1317c3095427c1ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1678 (qcbor: UsefulInputBuf_GetFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1678) · [LMX adapter: document.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14389)

- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14453)

  Get a `uint16_t` out of the input buffer.

  **Result:** The `uint16_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint16_t` and two bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14453):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2389) · [LMX adapter: document.lm2:14445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14445)

  Source: [UsefulBuf.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1620) · [LMX adapter: document.lm2:14445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14445) · [UsefulBuf.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1632) · [LMX adapter: document.lm2:14445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14445)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eb0e3dc508d72e21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1632 (qcbor: UsefulInputBuf_GetUint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1632) · [LMX adapter: document.lm2:14445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14445)

- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14465)

  Get a `uint32_t` out of the input buffer.

  **Result:** The `uint32_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a `uint32_t` and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14465):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2427) · [LMX adapter: document.lm2:14457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14457)

  Source: [UsefulBuf.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1635) · [LMX adapter: document.lm2:14457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14457) · [UsefulBuf.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1647) · [LMX adapter: document.lm2:14457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14457)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9ba3a0ce6356a5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1647 (qcbor: UsefulInputBuf_GetUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1647) · [LMX adapter: document.lm2:14457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14457)

- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14477)

  Get a `uint64_t` out of the input buffer.

  **Result:** The uint64_t.

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint64_t` and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14477):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2460) · [LMX adapter: document.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14469)

  Source: [UsefulBuf.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1650) · [LMX adapter: document.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14469) · [UsefulBuf.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1662) · [LMX adapter: document.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14469)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2df488b78cacc601).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1662 (qcbor: UsefulInputBuf_GetUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1662) · [LMX adapter: document.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14469)

- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L16183)

  **Call shape [`cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L16183):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16176)

  Source: [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16176)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a607f29694608a30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:393 (tinycbor: cbor_value_get_boolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16176)

- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L16107)

  **Call shape [`cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L16107):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_double(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:16100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16100)

  Source: [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:16100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16100)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f4720e281781dbf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:626 (tinycbor: cbor_value_get_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:16100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16100)

- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L16119)

  **Call shape [`cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L16119):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_float(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:16112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16112)

  Source: [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:16112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16112)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b567ed393663c1b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:614 (tinycbor: cbor_value_get_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:16112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16112)

- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L16051)

  **Call shape [`cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L16051):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16044)

  Source: [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16044)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_92141182197db987).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:602 (tinycbor: cbor_value_get_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16044)

- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L16129)

  Retrieves the CBOR half-precision floating point (16-bit) value that \a value points to, converts it to the float and store it in `result.` If the iterator `value` does not point to a half-precision floating point value, the behavior is undefined, so checking with \ref cbor_value_get_type or with `cbor_value_is_half_float` is recommended.

  **Call shape [`cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L16129):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

  </details>

  **C implementation:** [cborparser_float.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-40)

  Source: [cborparser_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-32) · [cbor.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-601) · [LMX adapter: document.lm2:16112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16112)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05129816d65d6dbc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:601 (tinycbor: cbor_value_get_half_float_as_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-601) · [LMX adapter: document.lm2:16112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16112)

- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L16141)

  **Call shape [`cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L16141):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:16134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16134)

  Source: [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:16134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0b05eaa3e1907afb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:441 (tinycbor: cbor_value_get_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:16134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16134)

- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L16162)

  **Call shape [`cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L16162):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:16155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16155)

  Source: [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:16155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16155)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2094ede705034a7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:432 (tinycbor: cbor_value_get_int64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:16155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16155)

- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L16171)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Call shape [`cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L16171):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike `cbor_value_get_int64`(), this function performs a check to see if the
  stored integer fits in `result` without data loss. If the number is outside
  the valid range for the data type, this function returns the recoverable
  error CborErrorDataTooLarge. In that case, use either
  cbor_value_get_uint64() (if the number is positive) or
  cbor_value_get_raw_integer().

  sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

  </details>

  **C implementation:** [cborparser.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-803)

  Source: [cborparser.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-788) · [cbor.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-450) · [LMX adapter: document.lm2:16155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16155)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0a8987391e21c175).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:450 (tinycbor: cbor_value_get_int64_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-450) · [LMX adapter: document.lm2:16155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16155)

- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L16150)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Call shape [`cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L16150):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike `cbor_value_get_int`(), this function performs a check to see if the
  stored integer fits in `result` without data loss. If the number is outside
  the valid range for the data type, this function returns the recoverable
  error CborErrorDataTooLarge. In that case, use one of the other integer
  functions to obtain the value.

  sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64(),
  cbor_value_get_uint64(), cbor_value_get_int64_checked(), cbor_value_get_raw_integer()

  </details>

  **C implementation:** [cborparser.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-843)

  Source: [cborparser.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-828) · [cbor.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-451) · [LMX adapter: document.lm2:16134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_15184935148ab459).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:451 (tinycbor: cbor_value_get_int_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-451) · [LMX adapter: document.lm2:16134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16134)

- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16271)

  **Call shape [`cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16271):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16264)

  Source: [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16264)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_70abbdab3e416886).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:418 (tinycbor: cbor_value_get_raw_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16264)

- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16277)

  **Call shape [`cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16277):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16264)

  Source: [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16264)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_466b0b88fb304026).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:425 (tinycbor: cbor_value_get_uint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16264)

- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1723)

  Reads a boolean from the backend

  **Call shape [`cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1723):**

  ```lm2
  document\binary\cmp\cmp_read_bool(input_ctx input_b)
  ```

  **C implementation:** [cmp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2298)

  Source: [cmp.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-287) · [LMX adapter: document.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1714) · [cmp.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-288) · [LMX adapter: document.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1714)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84d40b2abdd0f6e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:288 (cmp: cmp_read_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-288) · [LMX adapter: document.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1714)

- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1858)

  Reads a boolean as an unsigned char from the backend; this is useful if your application uses a different boolean type.

  **Call shape [`cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1858):**

  ```lm2
  document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
  ```

  **C implementation:** [cmp.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2317)

  Source: [cmp.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-290) · [LMX adapter: document.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1848) · [cmp.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-294) · [LMX adapter: document.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_83de7996539440de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:294 (cmp: cmp_read_bool_as_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-294) · [LMX adapter: document.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1848)

- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1361)

  Reads a floating point value (either single or double-precision) from the backend

  **Call shape [`cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1361):**

  ```lm2
  document\binary\cmp\cmp_read_decimal(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2265)

  Source: [cmp.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-276) · [LMX adapter: document.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1352) · [cmp.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-281) · [LMX adapter: document.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1352)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cd203e526f8457d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:281 (cmp: cmp_read_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-281) · [LMX adapter: document.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1352)

- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1368)

  **Call shape [`cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1368):**

  ```lm2
  document\binary\cmp\cmp_read_double(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2249)

  Source: [cmp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-484) · [LMX adapter: document.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1352)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3d74fceccddab0d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:484 (cmp: cmp_read_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-484) · [LMX adapter: document.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1352)

- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1381)

  **Call shape [`cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1381):**

  ```lm2
  document\binary\cmp\cmp_read_float(input_ctx input_f)
  ```

  **C implementation:** [cmp.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2233)

  Source: [cmp.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-483) · [LMX adapter: document.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1373)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91e58b5bb6d7beff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:483 (cmp: cmp_read_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-483) · [LMX adapter: document.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1373)

- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1419)

  Reads a signed integer that fits inside a signed int

  **Call shape [`cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1419):**

  ```lm2
  document\binary\cmp\cmp_read_int(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1920)

  Source: [cmp.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-252) · [LMX adapter: document.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1409) · [cmp.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-253) · [LMX adapter: document.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1409)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3514fd0c28e1008c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:253 (cmp: cmp_read_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-253) · [LMX adapter: document.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1409)

- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1442)

  Reads a signed integer

  **Call shape [`cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1442):**

  ```lm2
  document\binary\cmp\cmp_read_integer(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2002)

  Source: [cmp.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-258) · [LMX adapter: document.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1432) · [cmp.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-259) · [LMX adapter: document.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b54c8c3fd10a8d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:259 (cmp: cmp_read_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-259) · [LMX adapter: document.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1432)

- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1395)

  **Call shape [`cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1395):**

  ```lm2
  document\binary\cmp\cmp_read_s16(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1817)

  Source: [cmp.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-472) · [LMX adapter: document.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1386)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_27a175e70d4ebdf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:472 (cmp: cmp_read_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-472) · [LMX adapter: document.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1386)

- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1427)

  **Call shape [`cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1427):**

  ```lm2
  document\binary\cmp\cmp_read_s32(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1832)

  Source: [cmp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-473) · [LMX adapter: document.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1409)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cbc8f9742152c0c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:473 (cmp: cmp_read_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-473) · [LMX adapter: document.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1409)

- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1464)

  **Call shape [`cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1464):**

  ```lm2
  document\binary\cmp\cmp_read_s64(input_ctx input_l)
  ```

  **C implementation:** [cmp.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1847)

  Source: [cmp.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-474) · [LMX adapter: document.lm2:1455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1455)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0d3ffc3d55f93dea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:474 (cmp: cmp_read_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-474) · [LMX adapter: document.lm2:1455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1455)

- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1495)

  **Call shape [`cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1495):**

  ```lm2
  document\binary\cmp\cmp_read_s8(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1802)

  Source: [cmp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-471) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0b04e0e93a8b6347).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:471 (cmp: cmp_read_s8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-471) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1737)

  **Call shape [`cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1737):**

  ```lm2
  document\binary\cmp\cmp_read_u16(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2025)

  Source: [cmp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-478) · [LMX adapter: document.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1728)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b61211407a14d2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:478 (cmp: cmp_read_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-478) · [LMX adapter: document.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1728)

- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1760)

  **Call shape [`cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1760):**

  ```lm2
  document\binary\cmp\cmp_read_u32(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2040)

  Source: [cmp.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-479) · [LMX adapter: document.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1751)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1445d21b573fe3c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:479 (cmp: cmp_read_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-479) · [LMX adapter: document.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1751)

- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1820)

  **Call shape [`cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1820):**

  ```lm2
  document\binary\cmp\cmp_read_u64(input_ctx input_l)
  ```

  **C implementation:** [cmp.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2055)

  Source: [cmp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-480) · [LMX adapter: document.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1811)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f8486ef0446b8ffb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:480 (cmp: cmp_read_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-480) · [LMX adapter: document.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1811)

- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1879)

  **Call shape [`cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1879):**

  ```lm2
  document\binary\cmp\cmp_read_u8(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2010)

  Source: [cmp.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-477) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_40373d7d56baa04c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:477 (cmp: cmp_read_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-477) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1769)

  Reads an unsigned integer that fits inside an unsigned int

  **Call shape [`cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1769):**

  ```lm2
  document\binary\cmp\cmp_read_uint(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2131)

  Source: [cmp.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-267) · [LMX adapter: document.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1751) · [cmp.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-268) · [LMX adapter: document.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1751)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c2464ea62f5b12dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:268 (cmp: cmp_read_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-268) · [LMX adapter: document.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1751)

- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1834)

  Reads an unsigned integer

  **Call shape [`cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1834):**

  ```lm2
  document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
  ```

  **C implementation:** [cmp.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2228)

  Source: [cmp.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-273) · [LMX adapter: document.lm2:1824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1824) · [cmp.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-274) · [LMX adapter: document.lm2:1824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1824)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2392dc9b597689fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:274 (cmp: cmp_read_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-274) · [LMX adapter: document.lm2:1824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1824)

- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6643)

  Reads a boolean.

  **Call shape [`mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6643):**

  ```lm2
  document\binary\mpack\mpack_expect_bool(input_reader)
  ```

  <a id="worked-capi_f7b8a7cc8e78cdb5"></a>
  **LMX example · `mpack_expect_bool`**

  Record the answer from `mpack_expect_bool` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\mpack\mpack_expect_bool(reader)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  note: Integers will raise mpack_error_type; the value must be strictly a boolean.

  </details>

  **C implementation:** [mpack-expect.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-327)

  Source: [mpack-expect.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-580) · [LMX adapter: document.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6637) · [mpack-expect.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-585) · [LMX adapter: document.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6637)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f7b8a7cc8e78cdb5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:585 (mpack: mpack_expect_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-585) · [LMX adapter: document.lm2:6637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6637)

- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6499)

  Reads a number, returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6499):**

  ```lm2
  document\binary\mpack\mpack_expect_double(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a very large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-202)

  Source: [mpack-expect.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-163) · [LMX adapter: document.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6492) · [mpack-expect.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-172) · [LMX adapter: document.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6492)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c1f15de022dd6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:172 (mpack: mpack_expect_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-172) · [LMX adapter: document.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6492)

- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3838)

  Reads a number, ensuring that it falls within the given range and returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3838):**

  ```lm2
  document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a very large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-300)

  Source: [mpack-expect.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-475) · [LMX adapter: document.lm2:3828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3828) · [mpack-expect.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-485) · [LMX adapter: document.lm2:3828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3828)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_014fbbff67a8ec84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:485 (mpack: mpack_expect_double_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-485) · [LMX adapter: document.lm2:3828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3828)

- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6506)

  Reads a double. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6506):**

  ```lm2
  document\binary\mpack\mpack_expect_double_strict(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float or double.

  </details>

  **C implementation:** [mpack-expect.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-228)

  Source: [mpack-expect.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-186) · [LMX adapter: document.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6492) · [mpack-expect.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-192) · [LMX adapter: document.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6492)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3d75b5d0d87914cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:192 (mpack: mpack_expect_double_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-192) · [LMX adapter: document.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6492)

- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6517)

  Reads a number, returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6517):**

  ```lm2
  document\binary\mpack\mpack_expect_float(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a double or a large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-179)

  Source: [mpack-expect.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-150) · [LMX adapter: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510) · [mpack-expect.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-159) · [LMX adapter: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c7c5c8dc24cefdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:159 (mpack: mpack_expect_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-159) · [LMX adapter: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510)

- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3853)

  Reads a number, ensuring that it falls within the given range and returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3853):**

  ```lm2
  document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a double or a large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-297)

  Source: [mpack-expect.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-461) · [LMX adapter: document.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3843) · [mpack-expect.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-471) · [LMX adapter: document.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3843)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_037a3434d1c147ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:471 (mpack: mpack_expect_float_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-471) · [LMX adapter: document.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3843)

- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6524)

  Reads a float. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6524):**

  ```lm2
  document\binary\mpack\mpack_expect_float_strict(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float.

  </details>

  **C implementation:** [mpack-expect.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-218)

  Source: [mpack-expect.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-176) · [LMX adapter: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510) · [mpack-expect.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-182) · [LMX adapter: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d4af8c0353aa4bdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:182 (mpack: mpack_expect_float_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-182) · [LMX adapter: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pDecodedItem`, `value`, `pItem`, `result` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size`, `data`, `maxsize`, `buf`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11170)

  Decode the next item as a UUID.

  **Call shape [`QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11170):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_UUID.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3021) · [LMX adapter: document.lm2:11158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11158)

  Source: [qcbor_spiffy_decode.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1913) · [LMX adapter: document.lm2:11158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11158) · [qcbor_spiffy_decode.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1932) · [LMX adapter: document.lm2:11158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11158)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_87927bc4249dc322).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1932 (qcbor: QCBORDecode_GetBinaryUUID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1932) · [LMX adapter: document.lm2:11158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11158)

- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10660)

  Decode the next item as a byte string

  **Call shape [`QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10660):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_UNEXPECTED_TYPE error is set.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2527) · [LMX adapter: document.lm2:10651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10651)

  Source: [qcbor_spiffy_decode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-460) · [LMX adapter: document.lm2:10651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10651) · [qcbor_spiffy_decode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-474) · [LMX adapter: document.lm2:10651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10651)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cef7cbad33ab23d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:474 (qcbor: QCBORDecode_GetByteString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-474) · [LMX adapter: document.lm2:10651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10651)

- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L11111)

  Decode the next item as a date string.

  **Call shape [`QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L11111):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_DATE_STRING.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2673) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099)

  Source: [qcbor_spiffy_decode.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1230) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099) · [qcbor_spiffy_decode.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1249) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_112f698b009792ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1249 (qcbor: QCBORDecode_GetDateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1249) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099)

- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L11122)

  Decode the next item as a date-only string.

  **Call shape [`QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L11122):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_DAYS_STRING.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2720) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099)

  Source: [qcbor_spiffy_decode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1266) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099) · [qcbor_spiffy_decode.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1285) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1844462dfbdf800a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1285 (qcbor: QCBORDecode_GetDaysString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1285) · [LMX adapter: document.lm2:11099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11099)

- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11247)

  Decode the next item as an epoch date.

  **Call shape [`QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11247):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_FLOAT_DATE_DISABLED in some, but not all, cases when
  floating-point decoding was disabled.

  Floating-point dates that are plus infinity, minus infinity or NaN
  (not-a-number) will result in the `QCBOR_ERR_DATE_OVERFLOW`
  error.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  See `Tag`-Usage for discussion on tag requirements.

  See also `CBOR_TAG_DATE_EPOCH`, QCBOREncode_AddTDateEpoch() and
  QCBOR_TYPE_DATE_EPOCH.

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4747)

  Source: [qcbor_decode.c:4743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4743) · [qcbor_spiffy_decode.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1302) · [LMX adapter: document.lm2:11228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11228)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_40416f53ff21db76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1346 (qcbor: QCBORDecode_GetEpochDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1346) · [LMX adapter: document.lm2:11228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11228)

- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11224)

  Decode the next item as an days-count epoch date.

  **Call shape [`QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11224):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_DAYS_EPOCH.

  Public function, see header qcbor/qcbor_decode.h

  </details>

  **C implementation:** [qcbor_decode.c:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4843)

  Source: [qcbor_decode.c:4839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4839) · [qcbor_spiffy_decode.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1363) · [LMX adapter: document.lm2:11211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11211)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5fc43eeaea282276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1383 (qcbor: QCBORDecode_GetEpochDays)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1383) · [LMX adapter: document.lm2:11211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11211)

- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11190)

  Decode the next item as a MIME message.

  **Call shape [`QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11190):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  true. The difference between the two is that tag 36 is utf8 and
  tag 257 is a byte string that can carry binary MIME. QCBOR
  processes them exactly the same. Possibly the difference can be
  ignored.  NULL can be passed to have no value returned.

  See also `CBOR_TAG_MIME`, `CBOR_TAG_BINARY_MIME`,
  QCBOREncode_AddTMIMEData(), `QCBOR_TYPE_MIME` and
  QCBOR_TYPE_BINARY_MIME.

  This does no translation of line endings. See QCBOREncode_AddText()
  for a discussion of line endings in CBOR.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2960) · [LMX adapter: document.lm2:11175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11175)

  Source: [qcbor_spiffy_decode.h:1861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1861) · [LMX adapter: document.lm2:11175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11175) · [qcbor_spiffy_decode.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1893) · [LMX adapter: document.lm2:11175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11175)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b045a9ddc743e7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1893 (qcbor: QCBORDecode_GetMIMEMessage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1893) · [LMX adapter: document.lm2:11175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11175)

- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10473)

  Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.

  **Result:** See error table of decoding errors set by QCBORDecode_VGetNext().

  This is the same as QCBORDecode_VGetNext() except it
  doesn't set the internal decoding error and will attempt to decode
  even if the decoder is in the error state.

  **Call shape [`QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10473):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2705)

  Source: [qcbor_decode.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2701) · [qcbor_decode.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-982) · [LMX adapter: document.lm2:10462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10462)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b0a224d1ec3e7b28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10605)

  Deprecated -- Gets the next item including full list of tags for item.

  **Result:** See return values for QCBORDecode_GetNext().

  QCBOR_ERR_TOO_MANY_TAGS  The size of `pTagList` is too small.

  This is retained for backwards compatibility. It is replaced by
  QCBORDecode_GetNthTag() which also returns all the tags that have
  been decoded.

  This is not backwards compatibile in two ways. First, it is limited
  to `QCBOR_MAX_TAGS_PER_ITEM` items whereas previously it was
  unlimited. Second, it will not inlucde the tags that QCBOR decodes
  internally.

  This works the same as QCBORDecode_GetNext() except that it also
  returns the list of tags for the data item in `pTagList.`

  The 0th tag returned here is the one furthest from the data
  item. This is opposite the order for QCBORDecode_GetNthTag().

  CBOR has no upper bound or limit on the number of tags that can be
  associated with a data item but in practice the number of tags on
  an item will usually be small. This will return @ref
  QCBOR_ERR_TOO_MANY_TAGS if the array in `pTagList` is too small to
  hold all the tags for the item.

  **Call shape [`QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10605):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORTagListOut.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2783)

  Source: [qcbor_decode.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2779) · [qcbor_decode.h:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1587) · [LMX adapter: document.lm2:10585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10585)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cb8e2c52bfe288b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10692)

  Returns the tag numbers for an item.

  **Result:** The nth tag number or CBOR_TAG_INVALID64.

  When QCBOR decodes an item that is a tag, it will fully decode tags
  it is able to. Tags that it is unable to process are put in a list
  in the QCBORItem.

  Tags nest. Here the tag with index 0 has the data item as its content. The
  tag with index 1 has the tag at index 0 has its content and so forth.

  Deep tag nesting is rare so this implementation imposes a limit of

  **Call shape [`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10692):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_MAX_TAGS_PER_ITEM on nesting and returns @ref
  QCBOR_ERR_TOO_MANY_TAGS if there are more. This is a limit of this
  implementation, not of CBOR. (To be able to handle deeper
  nesting, the constant can be increased and the library
  recompiled. It will use more memory).

  See also `CBORTags`, `Tag`-Usage and `Tags`-Overview.

  To reduce memory used by a QCBORItem, tag numbers larger than
  UINT16_MAX are mapped so the tag numbers in `uTags` should be
  accessed with this function rather than directly.

  This returns `CBOR_TAG_INVALID64` if any error occurred when
  getting the item. This is also returned if there are no tags on the
  item or no tag at `uIndex.`

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2902)

  Source: [qcbor_decode.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2898) · [qcbor_decode.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1129) · [LMX adapter: document.lm2:10678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10678)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5ae757195ca7bc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L14039)

  Returns the tag numbers for last-decoded item.

  **Result:** The nth tag number or CBOR_TAG_INVALID64.

  This returns tags of the most recently decoded item.  See
  QCBORDecode_GetNthTag(). This is particularly of use for spiffy
  decode functions that don't return a `QCBORItem`.

  This does not work for QCBORDecode_GetNext(),
  QCBORDecode_PeekNext(), QCBORDecode_VPeekNext() or
  QCBORDecode_VGetNextConsume() but these all return a

  **Call shape [`QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L14039):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORItem, so it is not necessary.

  If a decoding error is set, then this returns CBOR_TAG_INVALID64.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2929)

  Source: [qcbor_decode.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2925) · [qcbor_decode.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1166) · [LMX adapter: document.lm2:14027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cc95a573f602c605).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14168)

  Decode the next item as a null.

  **Call shape [`QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14168):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNull(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  null. The reason to call this is to see if an error is returned
  or not indicating whether the item is a CBOR null. If it is not
  then the `QCBOR_ERR_UNEXPECTED_TYPE` error is set.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2617) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  Source: [qcbor_spiffy_decode.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1154) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134) · [qcbor_spiffy_decode.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1165) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db2cb44ee7e57ee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1165 (qcbor: QCBORDecode_GetNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1165) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10817)

  Decode the next item as a CBOR simple value.

  **Call shape [`QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10817):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4657)

  Source: [qcbor_decode.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4653) · [qcbor_spiffy_decode.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1199) · [LMX adapter: document.lm2:10807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10807)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fda14ebdc9eacf6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1215 (qcbor: QCBORDecode_GetSimple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1215) · [LMX adapter: document.lm2:10807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10807)

- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10673)

  Decode the next item as a text string.

  **Call shape [`QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10673):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_UNEXPECTED_TYPE error is set.

  This does no translation of line endings. See QCBOREncode_AddText()
  for a discussion of line endings in CBOR.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2571) · [LMX adapter: document.lm2:10664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10664)

  Source: [qcbor_spiffy_decode.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-488) · [LMX adapter: document.lm2:10664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10664) · [qcbor_spiffy_decode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-504) · [LMX adapter: document.lm2:10664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10664)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c752c68d97cb1a7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:504 (qcbor: QCBORDecode_GetTextString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-504) · [LMX adapter: document.lm2:10664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10664)

- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L11154)

  Decode the next item as a URI.

  **Call shape [`QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L11154):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_URI.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2769) · [LMX adapter: document.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11142)

  Source: [qcbor_spiffy_decode.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1715) · [LMX adapter: document.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11142) · [qcbor_spiffy_decode.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1734) · [LMX adapter: document.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11142)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c29ae75e9a8d8d5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1734 (qcbor: QCBORDecode_GetURI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1734) · [LMX adapter: document.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11142)

- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14175)

  Decode the next item as a CBOR "undefined" item.

  **Call shape [`QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14175):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  undefined. The reason to call this is to see if an error is
  returned or not indicating whether the item is a CBOR undefed
  item. If it is not then the `QCBOR_ERR_UNEXPECTED_TYPE` error is
  set.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2644) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  Source: [qcbor_spiffy_decode.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1176) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134) · [qcbor_spiffy_decode.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1188) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7d2eb9efd5c3f890).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1188 (qcbor: QCBORDecode_GetUndefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1188) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10714)

  Deprecated -- Determine if a CBOR item is a particular tag.

  **Result:** true if it was tagged, false if not.

  See QCBORDecode_GetNext() for the main description of tag
  handling. For tags that are not fully decoded a bit corresponding
  to the tag is set in in `uTagBits` in the `QCBORItem`. The
  particular bit depends on an internal mapping table. This function
  checks for set bits against the mapping table.

  Typically, a protocol implementation just wants to know if a
  particular tag is present. That is what this provides. To get the
  full list of tags on a data item, see
  QCBORDecode_GetNextWithTags().

  Also see QCBORDecode_SetCallerConfiguredTagList() for the means to
  add new tags to the internal list so they can be checked for with
  this function.

  **Call shape [`QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10714):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2826)

  Source: [qcbor_decode.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2822) · [qcbor_decode.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1556) · [LMX adapter: document.lm2:10697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10697)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_571879618416c0c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10481)

  Get the next data item without consuming it without use of internal error state.

  **Call shape [`QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10481):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2721)

  Source: [qcbor_decode.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2717) · [qcbor_decode.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1052) · [LMX adapter: document.lm2:10462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10462)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f87265f93f97a317).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L14056)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L14056):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
  ```

  **C implementation:** [qcbor_decode.c:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5035)

  Source: [qcbor_spiffy_decode.h:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2173) · [LMX adapter: document.lm2:14044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14044) · [qcbor_spiffy_decode.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2175) · [LMX adapter: document.lm2:14044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14044)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_302e9db6f3f24ce6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2175 (qcbor: QCBORDecode_Private_GetMIME)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2175) · [LMX adapter: document.lm2:14044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14044)

- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9310)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9310):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4888)

  Source: [qcbor_spiffy_decode.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2151) · [LMX adapter: document.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9300) · [qcbor_spiffy_decode.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2153) · [LMX adapter: document.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9300)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f0cecab83943d12d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2153 (qcbor: QCBORDecode_Private_GetTaggedString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2153) · [LMX adapter: document.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9300)

- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10727)

  Deprecated -- Configure list of caller-selected tags to be recognized.

  **Call shape [`QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10727):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Deprecated public function, see header file

  </details>

  **C implementation:** [qcbor_decode.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-698)

  Source: [qcbor_decode.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-694) · [qcbor_decode.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1542) · [LMX adapter: document.lm2:10719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10719)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0167fbf710a5c6d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10492)

  Get the next item (integer, byte string, array...) in the preorder traversal of the CBOR tree.

  **Upstream example:**

  ```c
  Data Item           Nesting Level
  integer                     0
  byte string                 0
  ```

  **Call shape [`QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10492):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pDecodedItem is filled from the decoded item. Generally, the
  following data is returned in the structure:

  - `uDataType` which indicates which member of the `val` union the
  data is in. This decoder figures out the type based on the CBOR
  major type, the CBOR "additionalInfo", the CBOR optional tags and
  the value of the integer.

  - The value of the item, which might be an integer, a pointer and a
  length, the count of items in an array, a floating-point number or
  other.

  - The nesting level for maps and arrays.

  - The label for an item in a map, which may be a text or byte string
  or an integer.

  - The unprocessed tag numbers for which the item is the tag content.

  See `QCBORItem` for all the details about what is returned.

  This function handles arrays and maps. When an array or map is
  first encountered a `QCBORItem` will be returned with major type
  QCBOR_TYPE_ARRAY or `QCBOR_TYPE_MAP`.  @c
  QCBORItem.val.uNestLevel gives the nesting level of the opening of
  the array or map. When the next item is fetched, it will be the
  first one in the array or map and its `QCBORItem.val.uNestLevel`
  will be one more than that of the opening of the array or map.

  Nesting level 0 is the top-most nesting level. The first item
  decoded always has nesting level 0. A map or array at the top level
  has nesting level 0 and the members of the array or map have
  nesting level 1.

  Here is an example of how the nesting level is reported for a CBOR
  sequence with no arrays or maps at all.

  Here is an example of how the nesting level is reported for a CBOR
  sequence with a simple array and some top-level items.

  Here's a more complex example that is not a CBOR sequence

  In `QCBORItem`, `uNextNestLevel` is the nesting level for the
  next call to QCBORDecode_VGetNext(). It indicates if any maps or
  arrays were closed out during the processing of the just-fetched
  QCBORItem. This processing includes a look-ahead for any
  breaks that close out indefinite-length arrays or maps.

  This value
  is needed to be able to understand the hierarchical structure. If
  uNextNestLevel is not equal to `uNestLevel` the end of the
  current map or array has been encountered. This works for both
  definite and indefinite-length arrays so it is the best way to find the
  end of a map or array.

  Alternatively, for definite-length arrays,
  QCBORItem.val.uCount contains the number of items in the
  array. For indefinite-length arrays, `QCBORItem.val.uCount`
  is `UINT16_MAX.`

  All tags defined in RFC 8949 are automatically fully decoded. There
  are QCBOR_TYPES and members in `QCBORItem` for them. For
  example, the tag 9 will show up in the `QCBORItem` as type
  QCBOR_TYPE_POSBIGNUM with the value in
  QCBORItem.val.bignum. There is also support for
  some of the tags in the IANA tag registry.

  Most tags with a CBOR_TAG_XXX define in qcbor_common.h like @ref
  CBOR_TAG_DATE_STRING are automaticlly decoded by QCBOR. Those that
  are defined but not decoded are so noted.

  Tags that are not decoded by QCBOR will be identified and recorded
  in `QCBORItem`. Use QCBORDecode_GetNthTag() to get them. Only
  QCBOR_MAX_TAGS_PER_ITEM tags are recorded per item and an
  error is returned if there are more than that.

  Previous versions of QCBOR handled tags in a more complex way using
  QCBORDecode_SetCallerConfiguredTagList() and
  QCBORDecode_GetNextWithTags().  This version is largely compatible, but
  imposes the limit of `QCBOR_MAX_TAGS_PER_ITEM` tags per item.

  See `Tags`-Overview for a description of how to go about
  creating custom tags.

  This tag decoding design is to be open-ended and flexible to be
  able to handle newly defined tags, while using very little memory,
  in particular keeping `QCBORItem` as small as possible.

  See [Decode Error Overview](#Decode-Errors-Overview).

  If a decoding error occurs or previously occured, `uDataType` and
  uLabelType will be set to `QCBOR_TYPE_NONE`. If there is no
  need to know the specific error, it is sufficient to check for @ref
  QCBOR_TYPE_NONE.

  Errors fall in several categories:

  - Not well-formed errors are those where there is something
  syntactically and fundamentally wrong with the CBOR being
  decoded. Decoding should stop completely.

  - Invalid CBOR is well-formed, but still not correct. It is
  probably best to stop decoding, but not necessary.

  - This implementation has some size limits. They should rarely be
  encountered. If they are it may because something is wrong with
  the CBOR, for example an array size is incorrect.

  - There are a few CBOR constructs that are not handled without some
  extra configuration. These are indefinite length strings and maps
  with labels that are not strings or integers. See
  QCBORDecode_Init().  Also, the QCBOR library may have been
  compiled with some features disabled to reduce code size and this
  can result in some errors.

  - Resource exhaustion. This only occurs when a string allocator is
  configured to handle indefinite-length strings as other than
  that, this implementation does no dynamic memory allocation.

  | Error | Description |
  | ---- | ---- |
  | __Not well-formed errors__  ||
  | `QCBOR_ERR_HIT_END`                 | Partial data item; need more input bytes to complete decoding |
  | `QCBOR_ERR_UNSUPPORTED`             | Input contains CBOR with reserved additional info values |
  | `QCBOR_ERR_BAD_TYPE_7`              | Simple value encoded as two-byte integer rather than one |
  | `QCBOR_ERR_BAD_BREAK`               | Break occured outside an indefinite-length map or such |
  | `QCBOR_ERR_BAD_INT`                 | Length of integer is bad |
  | `QCBOR_ERR_INDEFINITE_STRING_CHUNK` | One of the chunks in indefinite-length string is the wrong type |
  | __Invalid CBOR__  ||
  | `QCBOR_ERR_NO_MORE_ITEMS`        | Need more input data items to decode |
  | `QCBOR_ERR_BAD_EXP_AND_MANTISSA` | The structure of a big float or big number is invalid |
  | `QCBOR_ERR_UNRECOVERABLE_TAG_CONTENT` | The content of a tag is of the wrong type |
  | __Implementation Limits__  ||
  | `QCBOR_ERR_INT_OVERFLOW`                  | Input integer smaller than INT64_MIN |
  | `QCBOR_ERR_ARRAY_DECODE_TOO_LONG`         | Array or map has more elements than can be handled |
  | `QCBOR_ERR_DATE_OVERFLOW`                 | Date larger than can be handled |
  | `QCBOR_ERR_ARRAY_DECODE_NESTING_TOO_DEEP` | Nesting deeper than can be handled |
  | `QCBOR_ERR_STRING_TOO_LONG`               | Encountered a string longer than size_t can hold less 4 bytes |
  | `QCBOR_ERR_TOO_MANY_TAGS`                 | Tag nesting deeper than limit, typically 4 |
  | __Configuration errors__  ||
  | `QCBOR_ERR_NO_STRING_ALLOCATOR`        | Encountered indefinite-length string with no allocator configured |
  | `QCBOR_ERR_MAP_LABEL_TYPE`             | A map label that is not a string on an integer |
  | `QCBOR_ERR_HALF_PRECISION_DISABLED`    | Half-precision input, but disabled in QCBOR library |
  | `QCBOR_ERR_INDEF_LEN_ARRAYS_DISABLED`  | Indefinite-length input, but disabled in QCBOR library |
  | `QCBOR_ERR_INDEF_LEN_STRINGS_DISABLED` | Indefinite-length input, but disabled in QCBOR library |
  | `QCBOR_ERR_ALL_FLOAT_DISABLED`             | Library compiled with floating-point support turned off. |
  | __Resource exhaustion errors__  ||
  | `QCBOR_ERR_STRING_ALLOCATE` | The string allocator is unable to allocate more memory |

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2766)

  Source: [qcbor_decode.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2762) · [qcbor_decode.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-799) · [LMX adapter: document.lm2:10485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10485)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0abfc7e49af93ae4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10499)

  Get the next item, fully consuming it if it is a map or array.

  **Call shape [`QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10499):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pItem returned is the same as QCBORDecode_VGetNext(). If the
  item is an array or map, the entire contents of the array or map
  will be consumed leaving the cursor after the array or map.

  If an array or map is being consumed by this, an error will occur
  if any of the items in the array or map are in error.

  If the item is a tag the contents of which is an array or map, like
  a big float, `pItem` will identify it as such and the contents
  will be consumed, but the validity of the tag won't be checked
  other than for being well-formed.

  In order to go back to decode the contents of an array or map
  consumed by this, the decoder must be rewound using
  QCBORDecode_Rewind().

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3203)

  Source: [qcbor_decode.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3199) · [qcbor_decode.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-999) · [LMX adapter: document.lm2:10485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10485)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d45699224b6002f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10512)

  Get the next data item without consuming it.

  **Call shape [`QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10512):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pDecodedItem.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2739)

  Source: [qcbor_decode.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2735) · [qcbor_decode.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1025) · [LMX adapter: document.lm2:10485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10485)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a3fcb4a007d8fc69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14493)

  Get a byte out of the input buffer.

  **Result:** The byte.

  This consumes 1 byte from the input buffer, returns it and advances
  the position cursor by 1.

  If there is not 1 byte in the buffer, 0 will be returned for the
  byte and the error state is entered. To know if the 0 returned was
  in error or the real value, the error state must be checked.  If
  possible, put this off until all values are retrieved to have
  smaller and simpler code, but if not possible
  UsefulInputBuf_GetError() can be called. Also, in the error state
  UsefulInputBuf_GetBytes() returns `NULL` *or the `ptr` from
  UsefulInputBuf_GetUsefulBuf() is `NULL.`

  **Call shape [`UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14493):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2377) · [LMX adapter: document.lm2:14481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14481)

  Source: [UsefulBuf.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1598) · [LMX adapter: document.lm2:14481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14481) · [UsefulBuf.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1617) · [LMX adapter: document.lm2:14481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14481)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5256344326e9b1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1617 (qcbor: UsefulInputBuf_GetByte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1617) · [LMX adapter: document.lm2:14481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14481)

- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13663)

  Get pointer to bytes out of the input buffer.

  **Result:** Pointer to bytes.

  This consumes `uNum` bytes from the input buffer. This returns a
  pointer to the start of the `uNum` bytes.

  If there are not `uNum` bytes in the input buffer, `NULL` will be
  returned and the error state is entered.

  This advances the position cursor by `uNum` bytes.

  **Call shape [`UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13663):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
  ```

  <a id="worked-capi_2af1126e5036cbb9"></a>
  **LMX example · `UsefulInputBuf_GetBytes`**

  Save the address returned by `UsefulInputBuf_GetBytes` and check it before accessing the data.

  ```lm2
  const: @: address := document\binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf uNum)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  The core of UsefulInputBuf -- consume bytes without going off end of buffer.

  Code Reviewers: THIS FUNCTION DOES POINTER MATH

  </details>

  **C implementation:** [UsefulBuf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-455)

  Source: [UsefulBuf.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-448) · [UsefulBuf.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1560) · [LMX adapter: document.lm2:13652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13652)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2af1126e5036cbb9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1576 (qcbor: UsefulInputBuf_GetBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1576) · [LMX adapter: document.lm2:13652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13652)

- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L637)

  Decode an EBCDIC string to plain text

  **Result:** the length of the plain text string

  **Call shape [`apr_base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L637):**

  ```lm2
  document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
  ```

  **C implementation:** [apr_base64.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-165)

  Source: [apr_base64.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-99) · [LMX adapter: document.lm2:628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-628) · [apr_base64.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-105) · [LMX adapter: document.lm2:628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_998d539a33ca6761).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L16039)

  **Call shape [`cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L16039):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Implementation in header:** [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  Source: [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_745d8feb8134ec17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:555 (tinycbor: cbor_value_get_byte_string_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16434)

  **Call shape [`cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16434):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_next_byte(input_it)
  ```

  **Implementation in header:** [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16429)

  Source: [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16429)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_50ebc140b4cc9e85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:362 (tinycbor: cbor_value_get_next_byte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16429)

- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16289)

  **Call shape [`cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16289):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16282)

  Source: [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16282)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b5abf7e95ffd8633).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:403 (tinycbor: cbor_value_get_simple_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16282)

- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16227)

  **Call shape [`cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16227):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
  ```

  **Implementation in header:** [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16220)

  Source: [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16220)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2346d1c8bc5f4324).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:520 (tinycbor: cbor_value_get_string_chunk_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16220)

- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16259)

  **Call shape [`cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16259):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
  ```

  **Implementation in header:** [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  Source: [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c2df0e994bc29db2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:473 (tinycbor: cbor_value_get_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L16063)

  **Call shape [`cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L16063):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:16056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16056)

  Source: [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:16056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16056)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_475fe9fe7f66dbfe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:459 (tinycbor: cbor_value_get_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:16056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16056)

- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15989)

  **Call shape [`cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15989):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Implementation in header:** [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15978)

  Source: [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15978)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7bd60831b10373ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:549 (tinycbor: cbor_value_get_text_string_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15978)

- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1222)

  Reads packed binary data from the backend

  **Call shape [`cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1222):**

  ```lm2
  document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2396)

  Source: [cmp.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-308) · [LMX adapter: document.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1210) · [cmp.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-309) · [LMX adapter: document.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1210)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7220f2a38690864d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:309 (cmp: cmp_read_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-309) · [LMX adapter: document.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1210)

- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1790)

  Reads the size of packed binary data from the backend

  **Call shape [`cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1790):**

  ```lm2
  document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2378)

  Source: [cmp.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-305) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773) · [cmp.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-306) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84ad69c964891e61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:306 (cmp: cmp_read_bin_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-306) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1666)

  Reads an extended type from the backend

  **Call shape [`cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1666):**

  ```lm2
  document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2690)

  Source: [cmp.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-320) · [LMX adapter: document.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1652) · [cmp.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-321) · [LMX adapter: document.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1652)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a0537806914a32c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:321 (cmp: cmp_read_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-321) · [LMX adapter: document.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1652)

- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1623)

  **Call shape [`cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1623):**

  ```lm2
  document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2627)

  Source: [cmp.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-501) · [LMX adapter: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2bb7e4a7d205b27a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:501 (cmp: cmp_read_ext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-501) · [LMX adapter: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610)

- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1605)

  **Call shape [`cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1605):**

  ```lm2
  document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2610)

  Source: [cmp.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-500) · [LMX adapter: document.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1595)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b59c60a9923f76a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:500 (cmp: cmp_read_ext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-500) · [LMX adapter: document.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1595)

- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1676)

  **Call shape [`cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1676):**

  ```lm2
  document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2655)

  Source: [cmp.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-503) · [LMX adapter: document.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1652)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_129ac3d148b97f9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:503 (cmp: cmp_read_ext32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-503) · [LMX adapter: document.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1652)

- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1638)

  **Call shape [`cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1638):**

  ```lm2
  document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2638)

  Source: [cmp.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-502) · [LMX adapter: document.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1628)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3cee855ee91387f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:502 (cmp: cmp_read_ext32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-502) · [LMX adapter: document.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1628)

- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1709)

  **Call shape [`cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1709):**

  ```lm2
  document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2599)

  Source: [cmp.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-499) · [LMX adapter: document.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1696)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_60f435cd58d7a79c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:499 (cmp: cmp_read_ext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-499) · [LMX adapter: document.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1696)

- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1691)

  **Call shape [`cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1691):**

  ```lm2
  document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2582)

  Source: [cmp.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-498) · [LMX adapter: document.lm2:1681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1681)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_54b7c40f758854bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:498 (cmp: cmp_read_ext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-498) · [LMX adapter: document.lm2:1681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1681)

- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1647)

  Reads the extended type's marker from the backend

  **Call shape [`cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1647):**

  ```lm2
  document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2666)

  Source: [cmp.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-317) · [LMX adapter: document.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1628) · [cmp.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-318) · [LMX adapter: document.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1628)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fef7bf9cb72772a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:318 (cmp: cmp_read_ext_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-318) · [LMX adapter: document.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1628)

- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1558)

  **Call shape [`cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1558):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2467)

  Source: [cmp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-488) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2926223a009f50f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:488 (cmp: cmp_read_fixext1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-488) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1566)

  **Call shape [`cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1566):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2571)

  Source: [cmp.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-496) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f2b5e983bb08fc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:496 (cmp: cmp_read_fixext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-496) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1515)

  **Call shape [`cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1515):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2556)

  Source: [cmp.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-495) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a90b7bcad1e71f92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:495 (cmp: cmp_read_fixext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-495) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1522)

  **Call shape [`cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1522):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2452)

  Source: [cmp.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-487) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d079766e66ff1e7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:487 (cmp: cmp_read_fixext1_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-487) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1574)

  **Call shape [`cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1574):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2493)

  Source: [cmp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-490) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7ba8c85e586a504e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:490 (cmp: cmp_read_fixext2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-490) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1529)

  **Call shape [`cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1529):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2478)

  Source: [cmp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-489) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_849012147dd26c29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:489 (cmp: cmp_read_fixext2_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-489) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1582)

  **Call shape [`cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1582):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2519)

  Source: [cmp.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-492) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b913f724dc83d07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:492 (cmp: cmp_read_fixext4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-492) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1536)

  **Call shape [`cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1536):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2504)

  Source: [cmp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-491) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e2daa0b1e32d56f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:491 (cmp: cmp_read_fixext4_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-491) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1590)

  **Call shape [`cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1590):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2545)

  Source: [cmp.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-494) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a53d847888eb325b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:494 (cmp: cmp_read_fixext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-494) · [LMX adapter: document.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1548)

- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1543)

  **Call shape [`cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1543):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2530)

  Source: [cmp.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-493) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e4ec09e597106dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:493 (cmp: cmp_read_fixext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-493) · [LMX adapter: document.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1507)

- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2385)

  "Reads" (more like "skips") a NULL value from the backend

  **Call shape [`cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2385):**

  ```lm2
  document\binary\cmp\cmp_read_nil(input_ctx)
  ```

  **C implementation:** [cmp.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2285)

  Source: [cmp.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-284) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378) · [cmp.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-285) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3a911def11096667).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:285 (cmp: cmp_read_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-285) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1239)

  Reads a string from the backend; according to the spec, the string's data ought to be encoded using UTF-8,

  **Call shape [`cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1239):**

  ```lm2
  document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2355)

  Source: [cmp.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-299) · [LMX adapter: document.lm2:1227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1227) · [cmp.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-303) · [LMX adapter: document.lm2:1227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1227)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_504de11b9f9bc047).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:303 (cmp: cmp_read_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-303) · [LMX adapter: document.lm2:1227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1227)

- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1806)

  Reads a string's size from the backend

  **Call shape [`cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1806):**

  ```lm2
  document\binary\cmp\cmp_read_str_size(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2336)

  Source: [cmp.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-296) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773) · [cmp.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-297) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9bb4d90b6f6703fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:297 (cmp: cmp_read_str_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-297) · [LMX adapter: document.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1773)

- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6761)

  mpack_done_bin(mpack_reader_t* reader)

  **Call shape [`mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6761):**

  ```lm2
  document\binary\mpack\mpack_done_bin(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading a binary data blob.

  This will track reads to ensure that the correct number of bytes are read.

  </details>

  **Implementation in header:** [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  Source: [mpack-reader.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-787) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_76e486aef97526b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6767)

  mpack_done_ext(mpack_reader_t* reader)

  **Call shape [`mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6767):**

  ```lm2
  document\binary\mpack\mpack_done_ext(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading an extended type binary data blob.

  This will track reads to ensure that the correct number of bytes are read.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **Implementation in header:** [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  Source: [mpack-reader.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-799) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d9269ae8662241ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6779)

  mpack_done_str(mpack_reader_t* reader)

  **Call shape [`mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6779):**

  ```lm2
  document\binary\mpack\mpack_done_str(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading a string.

  This will track reads to ensure that the correct number of bytes are read.

  </details>

  **Implementation in header:** [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  Source: [mpack-reader.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-776) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d5c5547070ece5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6689)

  Reads the start of a binary blob, returning its size in bytes.

  **Call shape [`mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6689):**

  ```lm2
  document\binary\mpack\mpack_expect_bin(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not a binary blob.

  </details>

  **C implementation:** [mpack-expect.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-555)

  Source: [mpack-expect.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1093) · [LMX adapter: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6677) · [mpack-expect.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1102) · [LMX adapter: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6677)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_61ba915b28277fbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1102 (mpack: mpack_expect_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1102) · [LMX adapter: document.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6677)

- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4577)

  Reads a binary blob with the given total maximum size, allocating storage for it.

  **Call shape [`mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4577):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
  ```

  **C implementation:** [mpack-expect.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-717)

  Source: [mpack-expect.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1161) · [LMX adapter: document.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4566) · [mpack-expect.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1164) · [LMX adapter: document.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4566)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bec8d8708d6a29a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1164 (mpack: mpack_expect_bin_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1164) · [LMX adapter: document.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4566)

- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4186)

  Reads a binary blob into the given buffer, returning its size in bytes.

  **Call shape [`mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4186):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For compatibility, this will accept if the underlying type is string or
  binary (since in MessagePack 1.0, strings and binary data were combined
  under the "raw" type which became string in 1.1.)

  </details>

  **C implementation:** [mpack-expect.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-563)

  Source: [mpack-expect.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1140) · [LMX adapter: document.lm2:4175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4175) · [mpack-expect.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1147) · [LMX adapter: document.lm2:4175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80f6b11f7740e8a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1147 (mpack: mpack_expect_bin_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1147) · [LMX adapter: document.lm2:4175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4175)

- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4714)

  Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.

  **Call shape [`mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4714):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not a binary blob or if its
  length does not match.

  </details>

  **Implementation in header:** [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4705)

  Source: [mpack-expect.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1104) · [LMX adapter: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4705) · [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4705)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9df0f8b5a44253a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1115 (mpack: mpack_expect_bin_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4705)

- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4655)

  Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.

  **Call shape [`mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4655):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
  once all bytes have been read.

  mpack_error_type if the value is not a binary blob or if its size
  does not match.

  </details>

  **Implementation in header:** [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641)

  Source: [mpack-expect.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1124) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641) · [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cda85440eb3820c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1135 (mpack: mpack_expect_bin_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4641)

- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4311)

  Reads a binary blob with the exact given size into the given buffer.

  **Call shape [`mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4311):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For compatibility, this will accept if the underlying type is string or
  binary (since in MessagePack 1.0, strings and binary data were combined
  under the "raw" type which became string in 1.1.)

  mpack_error_type if the value is not a binary blob or if its size
  does not match.

  </details>

  **C implementation:** [mpack-expect.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-580)

  Source: [mpack-expect.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1149) · [LMX adapter: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301) · [mpack-expect.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1159) · [LMX adapter: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0d3fce4a8d03949e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1159 (mpack: mpack_expect_bin_size_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1159) · [LMX adapter: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301)

- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4200)

  Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.

  **Call shape [`mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4200):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Raises mpack_error_too_big if there is not enough room for the string and null-terminator.
  Raises mpack_error_type if the value is not a string or contains a null byte.

  </details>

  **C implementation:** [mpack-expect.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-620)

  Source: [mpack-expect.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1010) · [LMX adapter: document.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4190) · [mpack-expect.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1017) · [LMX adapter: document.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4190)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_091135d7919d9047).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1017 (mpack: mpack_expect_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1017) · [LMX adapter: document.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4190)

- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4523)

  Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

  **Call shape [`mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4523):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  mpack_error_too_big If the string plus null-terminator is larger than the given maxsize.
  mpack_error_type If the value is not a string or contains a null byte.

  </details>

  **C implementation:** [mpack-expect.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-661)

  Source: [mpack-expect.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1033) · [LMX adapter: document.lm2:4512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4512) · [mpack-expect.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1045) · [LMX adapter: document.lm2:4512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41830da222113804).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1045 (mpack: mpack_expect_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1045) · [LMX adapter: document.lm2:4512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4512)

- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3719)

  Reads a string, ensuring it exactly matches the given null-terminated string.

  **Call shape [`mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3719):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remember that maps are unordered in JSON. Don't use this for map keys
  unless the map has only a single key!

  </details>

  **Implementation in header:** [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3712)

  Source: [mpack-expect.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1072) · [LMX adapter: document.lm2:3712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3712) · [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0bd03dc4b30e7eec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1079 (mpack: mpack_expect_cstr_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3712)

- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4324)

  Reads the start of an extension blob, returning its size in bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4324):**

  ```lm2
  document\binary\mpack\mpack_expect_ext(input_reader input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
  once all bytes have been read.

  type will be a user-defined type in the range [0,127] or a reserved type
  in the range [-128,-2].

  mpack_error_type is raised if the value is not an extension blob. The @p
  type value is zero if an error occurs.

  note: This cannot be used to match a timestamp. `mpack_error_type` will
  be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
  mpack_expect_timestamp_truncate() instead.

  note: This requires `MPACK_EXTENSIONS`.

  warning: Be careful when using reserved types. They may no longer be ext
  types in the future, and previously valid data containing reserved types may
  become invalid in the future.

  </details>

  **C implementation:** [mpack-expect.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-588)

  Source: [mpack-expect.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1176) · [LMX adapter: document.lm2:4316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4316) · [mpack-expect.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1200) · [LMX adapter: document.lm2:4316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4316)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a8726fbcbe222ffa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1200 (mpack: mpack_expect_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1200) · [LMX adapter: document.lm2:4316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4316)

- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4361)

  Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into `type.`

  **Call shape [`mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4361):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type is raised if the value is not an extension blob or if its
  length does not match. The `type` value is zero if an error is raised.

  type will be a user-defined type in the range [0,127] or a reserved type
  in the range [-128,-2].

  note: This cannot be used to match a timestamp. `mpack_error_type` will
  be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
  mpack_expect_timestamp_truncate() instead.

  warning: Be careful when using reserved types. They may no longer be ext
  types in the future, and previously valid data containing reserved types may
  become invalid in the future.

  note: This requires `MPACK_EXTENSIONS` and `MPACK_MALLOC`.

  see: mpack_expect_ext()

  </details>

  **C implementation:** [mpack-expect.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-743)

  Source: [mpack-expect.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1296) · [LMX adapter: document.lm2:4347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4347) · [mpack-expect.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1318) · [LMX adapter: document.lm2:4347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4347)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4361cac24b2e205b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1318 (mpack: mpack_expect_ext_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1318) · [LMX adapter: document.lm2:4347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4347)

- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4342)

  Reads an extension blob into the given buffer, returning its size in bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4342):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type is raised if the value is not an extension blob or if its
  length does not match. The `type` value is zero if an error is raised.

  type will be a user-defined type in the range [0,127] or a reserved type
  in the range [-128,-2].

  note: This cannot be used to match a timestamp. `mpack_error_type` will
  be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
  mpack_expect_timestamp_truncate() instead.

  warning: Be careful when using reserved types. They may no longer be ext
  types in the future, and previously valid data containing reserved types may
  become invalid in the future.

  note: This requires `MPACK_EXTENSIONS`.

  see: mpack_expect_ext()

  </details>

  **C implementation:** [mpack-expect.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-599)

  Source: [mpack-expect.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1270) · [LMX adapter: document.lm2:4329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4329) · [mpack-expect.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1292) · [LMX adapter: document.lm2:4329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4329)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc65c45bc0a16276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1292 (mpack: mpack_expect_ext_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1292) · [LMX adapter: document.lm2:4329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4329)

- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4392)

  Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4392):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not an extension blob or if its
  length does not match. The `type` value is zero if an error is raised.

  type will be a user-defined type in the range [0,127] or a reserved type
  in the range [-128,-2].

  note: This cannot be used to match a timestamp. `mpack_error_type` will
  be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
  mpack_expect_timestamp_truncate() instead.

  note: This requires `MPACK_EXTENSIONS`.

  warning: Be careful when using reserved types. They may no longer be ext
  types in the future, and previously valid data containing reserved types may
  become invalid in the future.

  see: mpack_expect_ext()

  </details>

  **Implementation in header:** [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4380)

  Source: [mpack-expect.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1202) · [LMX adapter: document.lm2:4380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4380) · [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4380)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_48979184e1fc201f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1228 (mpack: mpack_expect_ext_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4380)

- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4376)

  Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4376):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not an extension blob or if its
  length does not match. The `type` value is zero if an error is raised.

  type will be a user-defined type in the range [0,127] or a reserved type
  in the range [-128,-2].

  note: This cannot be used to match a timestamp. `mpack_error_type` will
  be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
  mpack_expect_timestamp_truncate() instead.

  note: This requires `MPACK_EXTENSIONS`.

  warning: Be careful when using reserved types. They may no longer be ext
  types in the future, and previously valid data containing reserved types may
  become invalid in the future.

  see: mpack_expect_ext()

  </details>

  **Implementation in header:** [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4366)

  Source: [mpack-expect.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1237) · [LMX adapter: document.lm2:4366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4366) · [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4366)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_35c52940cbb864c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1263 (mpack: mpack_expect_ext_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4366)

<a id="example-capi_d5ae757195ca7bc1"></a>
#### LMX example · `QCBORDecode_GetNthTag`

Read hexadecimal CBOR bytes `D9 03 E8 01` with `QCBORDecode_GetNext`. The last byte encodes the integer 1. Retrieve its first tag separately.

```lm2
FirstTag:
    @document\binary\qcbor\QCBORDecodeContext: context
    const: @document\binary\qcbor\QCBORItem: item
    return: uint64_t
    run:
        uint32_t: index := 0
        return: document\binary\qcbor\QCBORDecode_GetNthTag(context item index)
```

The tag number is 1000. An application can use the tag to decide how to interpret the number.

[`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5ae757195ca7bc1) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L66) · [Call check](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L82)

**Practical examples**

- [Write and read a CBOR array with QCBOR](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#scenario-more_data_qcbor_array)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pItem`, `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pEncodedCBOR` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L14070)

  Tell whether cursor is at end of the input.

  **Result:** Error code possibly indicating end of input.

  This returns the same as QCBORDecode_GetError() except that @ref
  QCBOR_ERR_NO_MORE_ITEMS is returned if the travseral cursor is at
  the end of the CBOR input bytes (not the end of an entered array or
  map).

  **Call shape [`QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L14070):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3218)

  Source: [qcbor_decode.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3214) · [qcbor_decode.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1113) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68f759436cc20ed5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L14089)

  Get and reset the decoding error.

  **Result:** The decoding error.

  This returns the same as QCBORDecode_GetError() and also resets the
  error state to `QCBOR_SUCCESS`.

  **Call shape [`QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L14089):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
  ```

  **Implementation in header:** [qcbor_decode.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1662) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061)

  Source: [qcbor_decode.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1304) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061) · [qcbor_decode.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1314) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_437e63fdca1688e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10621)

  Get the encoded bytes that make up an array.

  **Call shape [`QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10621):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pItem will have the label and tags for the array. It is filled
  in the same as if QCBORDecode_GetNext() were called on the array item. In
  particular, the array count will be filled in for definite-length
  arrays and set to `UINT16_MAX` for indefinite-length arrays.

  This works on both definite and indefinite length arrays (unless
  indefinite length array decoding has been disabled).

  The pointer returned is to the data item that opens the array. The
  length in bytes includes it and all the member data items. If the array
  occurs in another map and thus has a label, the label is not included
  in what is returned.

  If the array is preceeded by tags, those encoded tags are included
  in the encoded CBOR that is returned.

  QCBORDecode_GetArray() consumes the entire array and leaves the
  traversal cursor at the item after the array.
  QCBORDecode_GetArrayFromMapN() and QCBORDecode_GetArrayFromMapSZ()
  don't affect the traversal cursor.

  This traverses the whole array and every subordinate array or map in
  it. This is necessary to determine the length of the array.

  This will fail if any item in the array is not well-formed.

  This uses a few hundred bytes of stack, more than most methods.

  See also QCBORDecode_EnterArray().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2291) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610)

  Source: [qcbor_spiffy_decode.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-736) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610) · [qcbor_spiffy_decode.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-779) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fd894c50f7b67a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:779 (qcbor: QCBORDecode_GetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-779) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610)

- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L11052)

  Decode the next item as base64 encoded text.

  **Call shape [`QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L11052):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_BASE64.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2817) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039)

  Source: [qcbor_spiffy_decode.h:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1751) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039) · [qcbor_spiffy_decode.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1772) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48275e1d7760fb04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1772 (qcbor: QCBORDecode_GetB64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1772) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039)

- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L11064)

  Decode the next item as base64URL encoded text.

  **Call shape [`QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L11064):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_BASE64URL.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2864) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039)

  Source: [qcbor_spiffy_decode.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1788) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039) · [qcbor_spiffy_decode.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1809) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ec51c10b8f23db6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1809 (qcbor: QCBORDecode_GetB64URL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1809) · [LMX adapter: document.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11039)

- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L14104)

  Get the decoding error.

  **Result:** The decoding error.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  The returns the tracked internal error code. All decoding functions
  set the internal error except QCBORDecode_GetNext() and
  QCBORDecode_PeekNext().

  For many protocols it is only necessary to check the return code
  from QCBORDecode_Finish() at the end of all the decoding.  It is
  unnecessary to call this.

  For some protocols, the decoding sequence depends on the types,
  values or labels of data items. If so, this must be called before
  using decoded values to know the decode was a success and the
  type, value and label is valid.

  Some errors, like integer conversion overflow, date string format
  may not affect the flow of a protocol. The protocol decoder may
  wish to proceed even if they occur. In that case
  QCBORDecode_GetAndResetError() may be called after these data items
  are fetched.

  **Call shape [`QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L14104):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetError(input_pCtx)
  ```

  **Implementation in header:** [qcbor_decode.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1656) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061)

  Source: [qcbor_decode.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1273) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061) · [qcbor_decode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1301) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d98dfc818f786412).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10630)

  Get the bytes that make up a map.

  **Call shape [`QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10630):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pItem will have the label and tags for the array. It is filled
  in the same as if QCBORDecode_GetNext() were called on the map item. In
  particular, the map count will be filled in for definite-length
  maps and set to `UINT16_MAX` for indefinite-length maps.

  This works on both definite and indefinite length maps (unless
  indefinite length map decoding has been disabled).

  The pointer returned is to the data item that opens the map. The
  length in bytes includes it and all the member data items. If the map
  occurs in another map and thus has a label, the label is not included
  in what is returned.

  If the map is preceeded by tags, those encoded tags are included in
  the encoded CBOR that is returned.

  QCBORDecode_GetMap() consumes the entire array and leaves the
  traversal cursor at the item after the map.
  QCBORDecode_GetMapFromMapN() and QCBORDecode_GetMapFromMapSZ()
  don't affect the traversal cursor.

  This traverses the whole map and every subordinate array or map in
  it. This is necessary to determine the length of the map. The
  traversal cursor is left at the first item after the map.

  This will fail if any item in the map is not well-formed.

  This uses a few hundred bytes of stack, more than most methods.

  See also QCBORDecode_EnterMap().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2338) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610)

  Source: [qcbor_spiffy_decode.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-881) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610) · [qcbor_spiffy_decode.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-925) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3033a66d80253bbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:925 (qcbor: QCBORDecode_GetMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-925) · [LMX adapter: document.lm2:10610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10610)

- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L11138)

  Decode the next item as a regular expression.

  **Call shape [`QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L11138):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_REGEX.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2912) · [LMX adapter: document.lm2:11126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11126)

  Source: [qcbor_spiffy_decode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1825) · [LMX adapter: document.lm2:11126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11126) · [qcbor_spiffy_decode.h:1844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1844) · [LMX adapter: document.lm2:11126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9032818cd0eabe55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:1844 (qcbor: QCBORDecode_GetRegex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1844) · [LMX adapter: document.lm2:11126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11126)

- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9336)

  Initialize the CBOR decoder context.

  **Call shape [`QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9336):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header file

  </details>

  **C implementation:** [qcbor_decode.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-656)

  Source: [qcbor_decode.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-652) · [qcbor_decode.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-666) · [LMX adapter: document.lm2:9315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9315)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_65483e9b2ce7864a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8720)

  Whether an error indicates non-well-formed CBOR.

  **Result:** `true` if the error code indicates non-well-formed CBOR.

  **Call shape [`QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8720):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
  ```

  **Implementation in header:** [qcbor_decode.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1670) · [LMX adapter: document.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8713)

  Source: [qcbor_decode.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1317) · [LMX adapter: document.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8713) · [qcbor_decode.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1324) · [LMX adapter: document.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f90a71f4dabd3f9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8733)

  Whether a decoding error is recoverable.

  **Result:** `true` if the error code indicates and uncrecoverable error.

  When an error is unrecoverable, no further decoding of the input is
  possible.  CBOR is a compact format with almost no redundancy so
  errors like incorrect lengths or array counts are
  unrecoverable. Unrecoverable errors also occur when implementation
  limits such as the limit on array and map nesting are encountered.
  When the built-in decoding of a tag like an epoch date encounters
  an error such as a data item of an unexpected type, this is also an
  unrecoverable error because the internal decoding doesn't try to
  decode everything in the tag.

  The unrecoverable errors are a range of the errors in

  **Call shape [`QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8733):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORError.

  </details>

  **Implementation in header:** [qcbor_decode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1681) · [LMX adapter: document.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8713)

  Source: [qcbor_decode.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1327) · [LMX adapter: document.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8713) · [qcbor_decode.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1347) · [LMX adapter: document.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8713)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a39bb14e002db6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L11034)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L11034):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
  ```

  **C implementation:** [qcbor_decode.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3637)

  Source: [qcbor_spiffy_decode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2274) · [LMX adapter: document.lm2:11023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11023) · [qcbor_spiffy_decode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2276) · [LMX adapter: document.lm2:11023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11023)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_56d2907f64f7d6f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2276 (qcbor: QCBORDecode_Private_GetArrayOrMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2276) · [LMX adapter: document.lm2:11023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11023)

- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10580)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10580):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Semi-private. Get pointer, length and item count of an array or map.

  </details>

  **C implementation:** [qcbor_decode.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3736)

  Source: [qcbor_decode.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3725) · [qcbor_spiffy_decode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2282) · [LMX adapter: document.lm2:10569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10569)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8203417f995bc9ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:2284 (qcbor: QCBORDecode_Private_SearchAndGetArrayOrMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2284) · [LMX adapter: document.lm2:10569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10569)

- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14116)

  Retrieve the undecoded input buffer.

  **Result:** The input that was given to QCBORDecode_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Call shape [`QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14116):**

  ```lm2
  document\binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
  ```

  **Implementation in header:** [qcbor_decode.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1650) · [LMX adapter: document.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14108)

  Source: [qcbor_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14108) · [qcbor_decode.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1270) · [LMX adapter: document.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14108)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76ff5b7be265bff9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14185)

  Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.

  **Call shape [`QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14185):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Rewind(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3263)

  Source: [qcbor_decode.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3259) · [qcbor_spiffy_decode.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-942) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ccbcbd1666b2789f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: qcbor_spiffy_decode.h:959 (qcbor: QCBORDecode_Rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-959) · [LMX adapter: document.lm2:14134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14134)

- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9272)

  Manually set error condition, or set user-defined error.

  **Call shape [`QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9272):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_LAST_USER_DEFINED, but it is OK to set QCBOR-defined
  error codes too.

  </details>

  **Implementation in header:** [qcbor_decode.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1693) · [LMX adapter: document.lm2:9260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9260)

  Source: [qcbor_decode.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1350) · [LMX adapter: document.lm2:9260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9260) · [qcbor_decode.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1371) · [LMX adapter: document.lm2:9260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9260)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d11ccf369440d35e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9368)

  Set up the MemPool string allocator for indefinite-length strings.

  **Result:** Error if the MemPool was greater than `UINT32_MAX`
  or less than `QCBOR_DECODE_MIN_MEM_POOL_SIZE`.

  Indefinite-length strings (text and byte) cannot be decoded unless
  there is a string allocator configured. MemPool is a simple
  built-in string allocator that allocates bytes from a memory pool
  handed to it by calling this function.  The memory pool is just a
  pointer and length for some block of memory that is to be used for
  string allocation. It can come from the stack, heap or other.

  The memory pool must be `QCBOR_DECODE_MIN_MEM_POOL_SIZE` plus
  space for all the strings allocated.  There is no overhead per
  string allocated. A conservative way to size this buffer is to make
  it the same size as the CBOR being decoded plus @ref
  QCBOR_DECODE_MIN_MEM_POOL_SIZE.

  This memory pool is used for all indefinite-length strings that are
  text strings or byte strings, including strings used as labels.

  The pointers to strings in `QCBORItem` will point into the
  memory pool set here. They do not need to be individually
  freed. Just discard the buffer when they are no longer needed.

  If `bAllStrings` is set, then the size will be the overhead plus
  the space to hold **all** strings, definite and indefinite-length,
  value or label. The advantage of this is that after the decode is
  complete, the original memory holding the encoded CBOR does not
  need to remain valid.

  This simple allocator is not hard linked to the QCBOR decoder.
  Assuming dead-stripping of unused symbols is being performed, this
  simple allocator will not be linked in unless
  QCBORDecode_SetMemPool() is called.

  See also QCBORDecode_SetUpAllocator() to set up a custom allocator
  if this one isn't sufficient.

  **Call shape [`QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9368):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3105)

  Source: [qcbor_decode.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3101) · [qcbor_decode.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-707) · [LMX adapter: document.lm2:9341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9341)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d264ed79f438c7c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9295)

  Sets up a custom string allocator for indefinite-length strings

  **Call shape [`QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9295):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORDecode_MakeMallocStringAllocator(). It will return a
  function and pointer that can be given here as `pAllocatorFunction`
  and `pAllocatorContext.` It uses standard `malloc`() so `free`()
  must be called on all strings marked by `uDataAlloc` @c == `1` or
  uLabelAlloc @c == `1` in `QCBORItem`. Note this is in a
  separate GitHub repository.

  Public function, see header file

  </details>

  **C implementation:** [qcbor_decode.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-680)

  Source: [qcbor_decode.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-676) · [qcbor_decode.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-759) · [LMX adapter: document.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9277)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_825025ca7b5c0f11).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14130)

  Get the current traversal cursort offset in the input CBOR.

  **Result:** The traversal cursor offset or `UINT32_MAX.`

  The position returned is always the start of the next item that
  would be next decoded with QCBORDecode_VGetNext(). The cursor
  returned may be at the end of the input in which case the next call
  to QCBORDecode_VGetNext() will result in the @ref
  QCBOR_ERR_NO_MORE_ITEMS. See also QCBORDecode_AtEnd().

  If the decoder is in error state from previous decoding,

  **Call shape [`QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14130):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Tell(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UINT32_MAX is returned.

  When decoding map items, the position returned is always of the
  label, never the value.

  For indefinite-length arrays and maps, the break byte is consumed
  when the last item in the array or map is consumed so the cursor is
  at the next item to be decoded as expected.

  There are some special rules for the traversal cursor when fetching
  map items by label. See the description of `SpiffyDecode`.

  When traversal is bounded because an array or map has been entered
  (e.g., QCBORDecode_EnterMap()) and all items in the array or map
  have been consumed, the position returned will be of the item
  outside of the array or map. The array or map must be exited before
  QCBORDecode_VGetNext() will decode it.

  In many cases the position returned will be in the middle of
  an array or map. It will not be possible to start decoding at
  that location with another instance of the decoder and go to
  the end. It is not valid CBOR. If the input is a CBOR sequence
  and the position is not in the moddle of an array or map
  then it is possible to decode to the end.

  There is no corresponding seek method because it is too complicated
  to restore the internal decoder state that tracks nesting.

  </details>

  **Implementation in header:** [qcbor_decode.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1639) · [LMX adapter: document.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14120)

  Source: [qcbor_decode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1067) · [LMX adapter: document.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14120) · [qcbor_decode.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1110) · [LMX adapter: document.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14120)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_41e3bf8a693424ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14434)

  Gets the input buffer length.

  **Result:** The length of the input buffer.

  This returns the length of the input buffer set by
  UsefulInputBuf_Init() or UsefulInputBuf_SetBufferLength().

  **Call shape [`UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14434):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
  ```

  <a id="worked-capi_1c6121a2b0dd5203"></a>
  **LMX example · `UsefulInputBuf_GetBufferLength`**

  Compare the result of `UsefulInputBuf_GetBufferLength` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [UsefulBuf.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2303) · [LMX adapter: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14419)

  Source: [UsefulBuf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1729) · [LMX adapter: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14419) · [UsefulBuf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1739) · [LMX adapter: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14419)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1c6121a2b0dd5203).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1739 (qcbor: UsefulInputBuf_GetBufferLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1739) · [LMX adapter: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14419)

- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14415)

  Get the error status.

  **Result:** 0 if not in the error state, 1 if in the error state.

  This returns whether the `UsefulInputBuf` is in the
  error state or not.

  The error state is entered for one of these reasons:
  - Attempt to fetch data past the end of the buffer
  - Attempt to seek to a position past the end of the buffer
  - Attempt to get data from an uninitialized  or corrupt instance
  of `UsefulInputBuf`

  Once in the error state, it can only be cleared by calling
  UsefulInputBuf_Init().

  For many use cases, it is possible to only call this once after all
  the `UsefulInputBuf_GetXxxx`() calls have been made.  This is
  possible if no reference to the data returned are needed before the
  error state is checked.

  In some cases UsefulInputBuf_GetUsefulBuf() or
  UsefulInputBuf_GetBytes() can stand in for this because they return

  **Call shape [`UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14415):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if the error state has been entered. (The others can't stand
  in because they don't return a clearly distinct error value.)

  </details>

  **Implementation in header:** [UsefulBuf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2544) · [LMX adapter: document.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14401)

  Source: [UsefulBuf.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1697) · [LMX adapter: document.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14401) · [UsefulBuf.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1726) · [LMX adapter: document.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14401)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2d0dbd661db758ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1726 (qcbor: UsefulInputBuf_GetError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1726) · [LMX adapter: document.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14401)

- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13648)

  Get `UsefulBuf` out of the input buffer.

  **Result:** A `UsefulBufC` with ptr and length of bytes consumed.

  This consumes `uNum` bytes from the input buffer and returns the
  pointer and length for them as a `UsefulBufC`. The length
  returned will always be `uNum.` The position cursor is advanced by

  **Call shape [`UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13648):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uNum bytes.

  If there are not `uNum` bytes in the input buffer, @ref
  NULLUsefulBufC will be returned and the error state is entered.

  </details>

  **Implementation in header:** [UsefulBuf.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2363) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637)

  Source: [UsefulBuf.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1579) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637) · [UsefulBuf.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1595) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6e946bb768439007).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1595 (qcbor: UsefulInputBuf_GetUsefulBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1595) · [LMX adapter: document.lm2:13637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13637)

- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14373)

  Retrieve the undecoded input buffer.

  **Result:** The input that was given to UsefulInputBuf_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Call shape [`UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14373):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2555) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

  Source: [UsefulBuf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1767) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365) · [UsefulBuf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1776) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eaf8b62e34182793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1776 (qcbor: UsefulInputBuf_RetrieveUndecodedInput)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1776) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14573)

  Returns position of end of data in the `UsefulOutBuf`.

  **Result:** position of end of data.

  On a freshly initialized `UsefulOutBuf` with no data added, this
  will return 0. After 10 bytes have been added, it will return 10
  and so on.

  Generally, there is no need to call this for most uses of @ref
  UsefulOutBuf.

  **Call shape [`UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14573):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1985) · [LMX adapter: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14564)

  Source: [UsefulBuf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-925) · [LMX adapter: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14564) · [UsefulBuf.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-939) · [LMX adapter: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14564)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3013db0c49bfb591).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:939 (qcbor: UsefulOutBuf_GetEndPosition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-939) · [LMX adapter: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14564)

- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14552)

  Returns the current error status.

  **Result:** 0 if all OK, 1 on error.

  This returns the error status since a call to either
  UsefulOutBuf_Reset() of UsefulOutBuf_Init().  Once a `UsefulOutBuf`
  goes into the error state, it will stay until one of those
  functions is called.

  Possible error conditions are:
  - bytes to be inserted will not fit
  - insertion point is out of buffer or past valid data
  - current position is off end of buffer (probably corrupted or uninitialized)
  - detect corruption / uninitialized by bad magic number

  **Call shape [`UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14552):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2242) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534)

  Source: [UsefulBuf.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1251) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534) · [UsefulBuf.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1269) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3e8da9021385465d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1269 (qcbor: UsefulOutBuf_GetError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1269) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534)

- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14511)

  Returns pointer and length of the output buffer not yet used.

  **Result:** pointer and length of output buffer not used.

  This is an escape that allows the caller to write directly
  to the output buffer without any checks. This doesn't
  change the output buffer or state. It just returns a pointer
  and length of the bytes remaining.

  This is useful to avoid having the bytes to be added all
  in a contiguous buffer. Its use can save memory. A good
  example is in the COSE encrypt implementation where
  the output of the symmetric cipher can go directly
  into the output buffer, rather than having to go into
  an intermediate buffer.

  See UsefulOutBuf_Advance() which is used to tell
  UsefulOutBuf how much was written.

  Warning: this bypasses the buffer safety provided by
  UsefulOutBuf!

  **Call shape [`UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14511):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2266) · [LMX adapter: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14498)

  Source: [UsefulBuf.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1314) · [LMX adapter: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14498) · [UsefulBuf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1340) · [LMX adapter: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14498)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_10d674f84e16eeaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1340 (qcbor: UsefulOutBuf_GetOutPlace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1340) · [LMX adapter: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14498)

- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L591)

  Decode a string to plain text

  **Result:** the length of the plain text string

  **Call shape [`apr_base64_decode`](../../docs/core_catalog/bindings/document.lm2#L591):**

  ```lm2
  document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
  ```

  **C implementation:** [apr_base64.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-145)

  Source: [apr_base64.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-91) · [LMX adapter: document.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-582) · [apr_base64.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-97) · [LMX adapter: document.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-582)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a9549b41b334e9a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L565)

  Determine the maximum buffer length required to decode the plain text string given the encoded string.

  **Result:** the maximum required buffer length for the plain text string

  **Call shape [`apr_base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L565):**

  ```lm2
  document\binary\apr_util\base64_decode_len(input_coded_src)
  ```

  **C implementation:** [apr_base64.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-132)

  Source: [apr_base64.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-83) · [LMX adapter: document.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-558) · [apr_base64.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-89) · [LMX adapter: document.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_00006c3595fd9839).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16339)

  **Call shape [`cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16339):**

  ```lm2
  document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
  ```

  **C implementation:** [cborparser.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-348)

  Source: [cbor.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-356) · [LMX adapter: document.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16326)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f644a2459f438ebc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:356 (tinycbor: cbor_parser_init_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-356) · [LMX adapter: document.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16326)

- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16247)

  **Call shape [`cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16247):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
  ```

  **Implementation in header:** [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  Source: [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f3637be11f866796).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:570 (tinycbor: cbor_value_get_array_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16253)

  **Call shape [`cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16253):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
  ```

  **Implementation in header:** [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  Source: [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8136ee58bd80c5ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:583 (tinycbor: cbor_value_get_map_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16457)

  **Call shape [`cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16457):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_type(input_value)
  ```

  **Implementation in header:** [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16452)

  Source: [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16452)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5c03f8959c5fb01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:381 (tinycbor: cbor_value_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16452)

- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1479)

  Reads a signed integer that fits inside a signed char

  **Call shape [`cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1479):**

  ```lm2
  document\binary\cmp\cmp_read_char(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1862)

  Source: [cmp.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-246) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469) · [cmp.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-247) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_10dc3be6cc15a17a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:247 (cmp: cmp_read_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-247) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1451)

  Reads a signed integer that fits inside a signed long

  **Call shape [`cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1451):**

  ```lm2
  document\binary\cmp\cmp_read_long(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1958)

  Source: [cmp.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-255) · [LMX adapter: document.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1432) · [cmp.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-256) · [LMX adapter: document.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_66826444ede93677).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:256 (cmp: cmp_read_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-256) · [LMX adapter: document.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1432)

- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1487)

  **Call shape [`cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1487):**

  ```lm2
  document\binary\cmp\cmp_read_nfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1770)

  Source: [cmp.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-468) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f813f73ae5de48f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:468 (cmp: cmp_read_nfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-468) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1253)

  Reads an object from the backend

  **Call shape [`cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1253):**

  ```lm2
  document\binary\cmp\cmp_read_object(input_ctx input_obj)
  ```

  **C implementation:** [cmp.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2701)

  Source: [cmp.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-323) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244) · [cmp.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-324) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a9b0ed096c10b257).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:324 (cmp: cmp_read_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-324) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244)

- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1871)

  **Call shape [`cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1871):**

  ```lm2
  document\binary\cmp\cmp_read_pfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1755)

  Source: [cmp.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-467) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cec189b9f883e14b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:467 (cmp: cmp_read_pfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-467) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1503)

  **Call shape [`cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1503):**

  ```lm2
  document\binary\cmp\cmp_read_sfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1785)

  Source: [cmp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-470) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9f5da3766fb9eceb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:470 (cmp: cmp_read_sfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-470) · [LMX adapter: document.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1469)

- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1404)

  Reads a signed integer that fits inside a signed short

  **Call shape [`cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1404):**

  ```lm2
  document\binary\cmp\cmp_read_short(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1888)

  Source: [cmp.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-249) · [LMX adapter: document.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1386) · [cmp.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-250) · [LMX adapter: document.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1386)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d523b9e2044b9340).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:250 (cmp: cmp_read_short)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-250) · [LMX adapter: document.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1386)

- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1888)

  Reads an unsigned integer that fits inside an unsigned char

  **Call shape [`cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1888):**

  ```lm2
  document\binary\cmp\cmp_read_uchar(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2070)

  Source: [cmp.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-261) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862) · [cmp.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-262) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92e1efb8f0fc47e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:262 (cmp: cmp_read_uchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-262) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1896)

  **Call shape [`cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1896):**

  ```lm2
  document\binary\cmp\cmp_read_ufix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2006)

  Source: [cmp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-476) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c857101430b93cef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:476 (cmp: cmp_read_ufix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-476) · [LMX adapter: document.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1862)

- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1843)

  Reads an unsigned integer that fits inside an unsigned long

  **Call shape [`cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1843):**

  ```lm2
  document\binary\cmp\cmp_read_ulong(input_ctx input_u)
  ```

  **C implementation:** [cmp.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2175)

  Source: [cmp.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-270) · [LMX adapter: document.lm2:1824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1824) · [cmp.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-271) · [LMX adapter: document.lm2:1824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1824)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ce937626b4f2408a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:271 (cmp: cmp_read_ulong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-271) · [LMX adapter: document.lm2:1824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1824)

- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1746)

  Reads an unsigned integer that fits inside an unsigned short

  **Call shape [`cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1746):**

  ```lm2
  document\binary\cmp\cmp_read_ushort(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2096)

  Source: [cmp.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-264) · [LMX adapter: document.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1728) · [cmp.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-265) · [LMX adapter: document.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1728)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3565f87b8344c943).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:265 (cmp: cmp_read_ushort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-265) · [LMX adapter: document.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1728)

- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6749)

  Reads and discards the next object. This will read and discard all contained data as well if it is a compound type.

  **Call shape [`mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6749):**

  ```lm2
  document\binary\mpack\mpack_discard(input_reader)
  ```

  **C implementation:** [mpack-reader.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-991)

  Source: [mpack-reader.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-813) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-reader.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-817) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_46747a9af8028c51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6755)

  Finishes reading an array.

  **Call shape [`mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6755):**

  ```lm2
  document\binary\mpack\mpack_done_array(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will track reads to ensure that the correct number of elements are read.

  </details>

  **Implementation in header:** [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  Source: [mpack-reader.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-756) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b5547c56cca24bd5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6773)

  mpack_done_map(mpack_reader_t* reader)

  **Call shape [`mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6773):**

  ```lm2
  document\binary\mpack\mpack_done_map(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading a map.

  This will track reads to ensure that the correct number of elements are read.

  </details>

  **Implementation in header:** [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  Source: [mpack-reader.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-765) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_aa81a29cab74ad25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4104)

  Finishes reading the given type.

  **Call shape [`mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4104):**

  ```lm2
  document\binary\mpack\mpack_done_type(input_reader input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will track reads to ensure that the correct number of elements
  or bytes are read.

  </details>

  **C implementation:** [mpack-reader.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1082)

  **Implementation in header:** [mpack-reader.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-750) · [LMX adapter: document.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4097)

  Source: [mpack-reader.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-742) · [LMX adapter: document.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4097) · [mpack-reader.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-748) · [LMX adapter: document.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4097)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_90826e0023519bcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3771)

  Expects a string matching one of the strings in the given array, returning its array index.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
  ```

  **Call shape [`mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3771):**

  ```lm2
  document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value does not match any of the given strings,
  mpack_error_type is flagged. Use mpack_expect_enum_optional()
  if you want to allow other values than the given strings.

  If any error occurs or the reader is in an error state, `count`
  is returned.

  This can be used to quickly parse a string into an enum when the
  enum values range from 0 to `count`-1. If the last value in the
  enum is a special "count" value, it can be passed as the count,
  and the return value can be cast directly to the enum type.

  See `docs`/expect.md for more examples.

  The maximum string length is the size of the buffer (strings are read in-place.)

  </details>

  **C implementation:** [mpack-expect.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-771)

  Source: [mpack-expect.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1349) · [LMX adapter: document.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3760) · [mpack-expect.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1381) · [LMX adapter: document.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3760)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7aff0bee924c185).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1381 (mpack: mpack_expect_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1381) · [LMX adapter: document.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3760)

- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3781)

  Expects a string matching one of the strings in the given array returning its array index, or `count` if no strings match.

  **Result:** The index of the matched string, or `count` if it does not
  match or an error occurs

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
  ```

  **Call shape [`mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3781):**

  ```lm2
  document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value is not a string, or it does not match any of the
  given strings, `count` is returned and no error is flagged.

  If any error occurs or the reader is in an error state, `count`
  is returned.

  This can be used to quickly parse a string into an enum when the
  enum values range from 0 to `count`-1. If the last value in the
  enum is a special "count" value, it can be passed as the count,
  and the return value can be cast directly to the enum type.

  See `docs`/expect.md for more examples.

  The maximum string length is the size of the buffer (strings are read in-place.)

  </details>

  **C implementation:** [mpack-expect.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-794)

  Source: [mpack-expect.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1383) · [LMX adapter: document.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3760) · [mpack-expect.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1416) · [LMX adapter: document.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3760)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d666452d7ad60b87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1416 (mpack: mpack_expect_enum_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1416) · [LMX adapter: document.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3760)

- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6785)

  Reads a boolean, raising `mpack_error_type` if its value is not `false.`

  **Call shape [`mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6785):**

  ```lm2
  document\binary\mpack\mpack_expect_false(input_reader)
  ```

  **C implementation:** [mpack-expect.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-339)

  Source: [mpack-expect.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-592) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743) · [mpack-expect.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-595) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1463c23e7fbfb69b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:595 (mpack: mpack_expect_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-595) · [LMX adapter: document.lm2:6743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6743)

- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6544)

  Reads a 16-bit signed integer.

  **Call shape [`mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6544):**

  ```lm2
  document\binary\mpack\mpack_expect_i16(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-140)

  Source: [mpack-expect.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-119) · [LMX adapter: document.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6538) · [mpack-expect.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-127) · [LMX adapter: document.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6538)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a3a6feee3452cf2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:127 (mpack: mpack_expect_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-127) · [LMX adapter: document.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6538)

- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3879)

  Reads a 16-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3879):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3871)

  Source: [mpack-expect.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-409) · [LMX adapter: document.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3871) · [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3871)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_87e689fb634e9887).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:418 (mpack: mpack_expect_i16_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3871)

- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3893)

  Reads a 16-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3893):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-292)

  Source: [mpack-expect.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-350) · [LMX adapter: document.lm2:3884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3884) · [mpack-expect.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-358) · [LMX adapter: document.lm2:3884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3884)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6047ed46ee3f45d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:358 (mpack: mpack_expect_i16_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-358) · [LMX adapter: document.lm2:3884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3884)

- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6554)

  Reads a 32-bit signed integer.

  **Call shape [`mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6554):**

  ```lm2
  document\binary\mpack\mpack_expect_i32(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-153)

  Source: [mpack-expect.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-129) · [LMX adapter: document.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6548) · [mpack-expect.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-137) · [LMX adapter: document.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bb4ab89d1895a207).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:137 (mpack: mpack_expect_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-137) · [LMX adapter: document.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6548)

- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3906)

  Reads a 32-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3906):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3898)

  Source: [mpack-expect.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-422) · [LMX adapter: document.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3898) · [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3898)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9d4a18b8308423c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:431 (mpack: mpack_expect_i32_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3898)

- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3920)

  Reads a 32-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3920):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-293)

  Source: [mpack-expect.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-360) · [LMX adapter: document.lm2:3911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3911) · [mpack-expect.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-368) · [LMX adapter: document.lm2:3911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3911)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_667c1e9bbb335a78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:368 (mpack: mpack_expect_i32_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-368) · [LMX adapter: document.lm2:3911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3911)

- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6564)

  Reads a 64-bit signed integer.

  **Call shape [`mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6564):**

  ```lm2
  document\binary\mpack\mpack_expect_i64(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-166)

  Source: [mpack-expect.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-139) · [LMX adapter: document.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6558) · [mpack-expect.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-147) · [LMX adapter: document.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6558)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20876c501cd88a1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:147 (mpack: mpack_expect_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-147) · [LMX adapter: document.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6558)

- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3933)

  Reads a 64-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3933):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3925)

  Source: [mpack-expect.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-435) · [LMX adapter: document.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3925) · [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3925)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1570642d089f3d89).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:444 (mpack: mpack_expect_i64_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3925)

- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3958)

  Reads a 64-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3958):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-294)

  Source: [mpack-expect.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-370) · [LMX adapter: document.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3949) · [mpack-expect.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-378) · [LMX adapter: document.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3949)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb257899bf67ab6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:378 (mpack: mpack_expect_i64_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-378) · [LMX adapter: document.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3949)

- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6580)

  Reads an 8-bit signed integer.

  **Call shape [`mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6580):**

  ```lm2
  document\binary\mpack\mpack_expect_i8(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-127)

  Source: [mpack-expect.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-109) · [LMX adapter: document.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6574) · [mpack-expect.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-117) · [LMX adapter: document.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6574)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_506a0204980a8777).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:117 (mpack: mpack_expect_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-117) · [LMX adapter: document.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6574)

- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3971)

  Reads an 8-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3971):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3963)

  Source: [mpack-expect.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-396) · [LMX adapter: document.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3963) · [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3963)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_314b963af18503c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:405 (mpack: mpack_expect_i8_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3963)

- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3985)

  Reads an 8-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3985):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-291)

  Source: [mpack-expect.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-340) · [LMX adapter: document.lm2:3976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3976) · [mpack-expect.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-348) · [LMX adapter: document.lm2:3976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3976)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5a3e8af6a0752132).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:348 (mpack: mpack_expect_i8_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-348) · [LMX adapter: document.lm2:3976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3976)

- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L14081)

  Check that a decode completed successfully.

  **Result:** The internal tracked decode error or `QCBOR_SUCCESS`.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  This should always be called at the end of a decode to determine if
  it completed successfully.  For some protocols, checking the return
  value here may be the only error check necessary.

  This returns the internal tracked error if the decoder is in the
  error state, the same one returned by QCBORDecode_GetError().  This
  performs final checks at the end of the decode, and may also return

  **Call shape [`QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L14081):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Finish(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN
  or `QCBOR_ERR_EXTRA_BYTES`.

  This calls the destructor for the string allocator, if one is in
  use. Because of this, It can't be called multiple times like
  QCBORDecode_PartialFinish().

  Some CBOR protocols use a CBOR sequence defined in [RFC 8742]
  (https://tools.ietf.org/html/rfc8742). A CBOR sequence typically
  doesn't start out with a map or an array. The end of the CBOR is
  determined in some other way, perhaps by external framing, or by
  the occurrence of some particular CBOR data item or such. The
  buffer given to decode must start out with valid CBOR, but it can
  have extra bytes at the end that are not CBOR or CBOR that is to be
  ignored.

  QCBORDecode_Finish() should still be called when decoding CBOR
  sequences to check that the input decoded was well-formed. If the
  input was well-formed and there are extra bytes at the end @ref
  QCBOR_ERR_EXTRA_BYTES will be returned.  This can be considered a
  successful decode.  See also QCBORDecode_PartialFinish().

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2885)

  Source: [qcbor_decode.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2881) · [qcbor_decode.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1189) · [LMX adapter: document.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14061)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c46dc32f0a97fc64).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10789)

  Return number of bytes consumed so far.

  **Result:** The same as QCBORDecode_Finish();

  This is primarily for partially decoding CBOR sequences. It is the
  same as QCBORDecode_Finish() except it returns the number of bytes
  consumed and doesn't call the destructor for the string allocator
  (See `QCBORDecode_SetMemPool`()).

  When this is called before all input bytes are consumed, @ref
  QCBOR_ERR_EXTRA_BYTES will be returned as QCBORDecode_Finish()
  does. For typical use of this, that particular error is disregarded.

  Decoding with the same `QCBORDecodeContext` can continue after
  calling this and this may be called many times.

  Another way to resume decoding is to call QCBORDecode_Init() with the
  bytes not decoded, but this only works on CBOR sequences when the
  decoding stopped with no open arrays, maps or byte strings.

  **Call shape [`QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10789):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2853)

  Source: [qcbor_decode.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2849) · [qcbor_decode.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1231) · [LMX adapter: document.lm2:10773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10773)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d951d800ddd3c79e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
