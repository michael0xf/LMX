# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L644) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2566) | MessagePack readers, writers, tags and trees. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L547) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8297) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15115) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10178)

  Enter an array for decoding in bounded mode.

  **Call shape [`QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10178):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2256)

  Source: [qcbor_spiffy_decode.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L650) · [qcbor_spiffy_decode.h:705](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a6c23271a94b39e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L705)

- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9595)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9595):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4116)

  Source: [qcbor_decode.c:4112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4112) · [qcbor_spiffy_decode.h:708](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_84785822a1b275a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterArrayFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L708)

- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9059)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9059):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4131)

  Source: [qcbor_decode.c:4127](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4127) · [qcbor_spiffy_decode.h:711](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L711)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_72788ab6dad08ce3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterArrayFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L711)

- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10735)

  Decode some byte-string wrapped CBOR.

  **Call shape [`QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10735):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4451)

  Source: [qcbor_spiffy_decode.h:1950](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1950) · [qcbor_spiffy_decode.h:2002](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2002)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2928f73f1a1cb071).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterBstrWrapped](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2002)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9943)

  **Call shape [`QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9943):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4467)

  Source: [qcbor_spiffy_decode.h:2007](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2007)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01f4e009dbd3f7e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterBstrWrappedFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2007)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9399)

  **Call shape [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9399):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4483)

  Source: [qcbor_spiffy_decode.h:2013](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2013)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b37ed48811b60e79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterBstrWrappedFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2013)

- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10204)

  Enter a map for decoding and searching.

  **Call shape [`QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10204):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2251)

  Source: [qcbor_spiffy_decode.h:796](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L796) · [qcbor_spiffy_decode.h:851](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68d6dd2a23e4c6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L851)

- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9572)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9572):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4079)

  Source: [qcbor_decode.c:4075](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4075) · [qcbor_spiffy_decode.h:854](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L854)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aac9a0f6db3def5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterMapFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L854)

- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9036)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9036):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4096)

  Source: [qcbor_decode.c:4092](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4092) · [qcbor_spiffy_decode.h:857](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L857)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6879d6e6fc80f44e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_EnterMapFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L857)

- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13804)

  Exit an array that has been enetered.

  **Call shape [`QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13804):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2262)

  Source: [qcbor_spiffy_decode.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L714) · [qcbor_spiffy_decode.h:732](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L732)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0aca1ce275336039).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_ExitArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L732)

- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13812)

  Exit some bstr-wrapped CBOR has been enetered.

  **Call shape [`QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13812):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4499)

  Source: [qcbor_decode.c:4495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4495) · [qcbor_spiffy_decode.h:2019](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2019)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e5e2233ceb82b1b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_ExitBstrWrapped](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2033)

- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13822)

  Exit a map that has been enetered.

  **Call shape [`QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13822):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2268)

  Source: [qcbor_spiffy_decode.h:860](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L860) · [qcbor_spiffy_decode.h:878](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d9b3ce434185c7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_ExitMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L878)

- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9626)

  **Call shape [`QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9626):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2300)

  Source: [qcbor_spiffy_decode.h:784](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L784)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfccf4ca4e04e607).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetArrayFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L784)

- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9090)

  **Call shape [`QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9090):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2316)

  Source: [qcbor_spiffy_decode.h:790](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_106eec530b745175).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetArrayFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L790)

- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9921)

  **Call shape [`QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9921):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2832)

  Source: [qcbor_spiffy_decode.h:1777](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1777)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ef0e3b8ac8d35bdb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64InMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1777)

- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9377)

  **Call shape [`QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9377):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2848)

  Source: [qcbor_spiffy_decode.h:1783](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1783)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b341e277a9e0c08c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64InMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1783)

- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L9929)

  **Call shape [`QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L9929):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2879)

  Source: [qcbor_spiffy_decode.h:1814](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1814)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_63a3d6d4803e202d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64URLInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1814)

- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9385)

  **Call shape [`QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9385):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2895)

  Source: [qcbor_spiffy_decode.h:1820](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1820)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b53fb4b2bbd70442).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64URLInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1820)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L9870)

  **Call shape [`QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L9870):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7309)

  Source: [qcbor_spiffy_decode.h:1694](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1694)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_911b17b72d9bfc62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatBigInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1694)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9335)

  **Call shape [`QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9335):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7342)

  Source: [qcbor_spiffy_decode.h:1703](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1703)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a74b2b12c64faf8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatBigInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1703)

- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10088)

  **Call shape [`QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10088):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7219)

  Source: [qcbor_spiffy_decode.h:1646](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1646)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2188b27a74c9fdc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1646)

- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9544)

  **Call shape [`QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9544):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7248)

  Source: [qcbor_spiffy_decode.h:1653](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1653)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2a9603369b985c79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1653)

- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10040)

  **Call shape [`QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10040):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4979)

  Source: [qcbor_spiffy_decode.h:1457](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1457)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_08e421a21f242338).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBignumInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1457)

- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9496)

  **Call shape [`QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9496):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5002)

  Source: [qcbor_spiffy_decode.h:1464](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1464)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d7edbfc5536ee5b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBignumInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1464)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10007)

  **Call shape [`QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10007):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3036)

  Source: [qcbor_spiffy_decode.h:1937](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1937)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c36eb74f122f813a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBinaryUUIDInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1937)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9463)

  **Call shape [`QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9463):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3052)

  Source: [qcbor_spiffy_decode.h:1943](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1943)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5cdc575c2bfcd25f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBinaryUUIDInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1943)

- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9698)

  **Call shape [`QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9698):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4579)

  Source: [qcbor_spiffy_decode.h:1144](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_834b21dd3cd1a045).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBoolInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1144)

- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9163)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9163):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4593)

  Source: [qcbor_decode.c:4589](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4589) · [qcbor_spiffy_decode.h:1149](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a7f35d7f0e950820).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBoolInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1149)

- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9647)

  **Call shape [`QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9647):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2541)

  Source: [qcbor_spiffy_decode.h:478](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3c090c61e6666667).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetByteStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L478)

- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9111)

  **Call shape [`QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9111):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2555)

  Source: [qcbor_spiffy_decode.h:483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e2b4c2e5e0bbe7f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetByteStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L483)

- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9957)

  **Call shape [`QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9957):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2688)

  Source: [qcbor_spiffy_decode.h:1254](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1254)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7bb249e46163df25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDateStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1254)

- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9413)

  **Call shape [`QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9413):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2704)

  Source: [qcbor_spiffy_decode.h:1260](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1260)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c867b9752a83652e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDateStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1260)

- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9965)

  **Call shape [`QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9965):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2735)

  Source: [qcbor_spiffy_decode.h:1290](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1290)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a465f4c36b50bb92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDaysStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1290)

- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9421)

  **Call shape [`QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9421):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2751)

  Source: [qcbor_spiffy_decode.h:1296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1296)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6b38df4a184f64e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDaysStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1296)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L9890)

  **Call shape [`QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L9890):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7124)

  Source: [qcbor_spiffy_decode.h:1594](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1594)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba9538e5e36ec1a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionBigInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1594)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9346)

  **Call shape [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9346):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7158)

  Source: [qcbor_spiffy_decode.h:1603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1603)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_99f1713232cc2a93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionBigInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1603)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10097)

  **Call shape [`QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10097):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7034)

  Source: [qcbor_spiffy_decode.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1527)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5bb981e04cc1f85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1527)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9560)

  **Call shape [`QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9560):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7063)

  Source: [qcbor_spiffy_decode.h:1534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1534)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48aee0961251bbd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1534)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9740)

  **Call shape [`QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9740):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6635)

  Source: [qcbor_spiffy_decode.h:635](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4a600a216af48471).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertAllInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L635)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9205)

  **Call shape [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9205):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6668)

  Source: [qcbor_spiffy_decode.h:641](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_811c49839eea803e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertAllInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L641)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9748)

  **Call shape [`QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9748):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2466)

  Source: [qcbor_spiffy_decode.h:594](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0552689181f9a7f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L594)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9213)

  **Call shape [`QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9213):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2480)

  Source: [qcbor_spiffy_decode.h:600](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db27994ce0e48d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L600)

- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9672)

  **Call shape [`QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9672):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2500)

  Source: [qcbor_spiffy_decode.h:547](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2df94aaed52fd87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L547)

- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9136)

  **Call shape [`QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9136):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2511)

  Source: [qcbor_spiffy_decode.h:552](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b67c2aa9cc2be09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L552)

- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10071)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Call shape [`QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10071):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4761)

  Source: [qcbor_decode.c:4757](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4757) · [qcbor_spiffy_decode.h:1351](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1351)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_02a1ddd2f526091c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDateInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1351)

- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9527)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Call shape [`QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9527):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4776)

  Source: [qcbor_decode.c:4772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4772) · [qcbor_spiffy_decode.h:1357](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1357)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0fa4bd328b692ff6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDateInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1357)

- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10056)

  Public function, see header qcbor/qcbor_decode.h

  **Call shape [`QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10056):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4857)

  Source: [qcbor_decode.c:4853](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4853) · [qcbor_spiffy_decode.h:1388](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1388)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db441bd5632fbb0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDaysInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1388)

- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9512)

  Public function, see header qcbor/qcbor_decode.h

  **Call shape [`QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9512):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4872)

  Source: [qcbor_decode.c:4868](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4868) · [qcbor_spiffy_decode.h:1394](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1394)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5f5771a986bcb2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDaysInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1394)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9781)

  **Call shape [`QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9781):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5828)

  Source: [qcbor_spiffy_decode.h:343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1adb48ac336f51ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertAllInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L343)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9246)

  **Call shape [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9246):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5861)

  Source: [qcbor_spiffy_decode.h:349](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec5424325926d34e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertAllInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L349)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9789)

  **Call shape [`QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9789):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2396)

  Source: [qcbor_spiffy_decode.h:288](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3d48bfc090753083).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L288)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9254)

  **Call shape [`QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9254):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2410)

  Source: [qcbor_spiffy_decode.h:294](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fadd33cdeb17846d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L294)

- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9685)

  **Call shape [`QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9685):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2430)

  Source: [qcbor_spiffy_decode.h:235](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ee64f8dd8efc3884).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64InMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L235)

- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9149)

  **Call shape [`QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9149):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2441)

  Source: [qcbor_spiffy_decode.h:240](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd03128b56f6de1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64InMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L240)

- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L9906)

  Get an item in map by label and type.

  **Call shape [`QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L9906):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3535)

  Source: [qcbor_decode.c:3531](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3531) · [qcbor_spiffy_decode.h:966](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01056ac818259299).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1001)

- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9362)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9362):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3574)

  Source: [qcbor_decode.c:3570](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3570) · [qcbor_spiffy_decode.h:1007](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1007)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b66ba4262de31122).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1007)

- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10163)

  Get multiple labeled items from a CBOR map efficiently.

  **Call shape [`QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10163):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3986)

  Source: [qcbor_decode.c:3982](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3982) · [qcbor_spiffy_decode.h:1013](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1013)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a9f0d8abb54d91b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemsInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1072)

- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10287)

  Get a group of labeled items all at once from a map with a callback.

  **Call shape [`QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10287):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3996)

  Source: [qcbor_decode.c:3992](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3992) · [qcbor_spiffy_decode.h:1094](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1094)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b10f3f342b58df9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetItemsInMapWithCallback](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1119)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10024)

  **Call shape [`QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10024):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2984)

  Source: [qcbor_spiffy_decode.h:1899](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1899)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea5e1eb3196af387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMIMEMessageInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1899)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9480)

  **Call shape [`QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9480):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3002)

  Source: [qcbor_spiffy_decode.h:1907](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1907)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_89e0775921dbb7e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMIMEMessageInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1907)

- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9634)

  **Call shape [`QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9634):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2347)

  Source: [qcbor_spiffy_decode.h:930](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fd9c983236d57170).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMapFromMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L930)

- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9098)

  **Call shape [`QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9098):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2363)

  Source: [qcbor_spiffy_decode.h:936](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5e71383d045ac66).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMapFromMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L936)

- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9578)

  **Call shape [`QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9578):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2628)

  Source: [qcbor_spiffy_decode.h:1168](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1168)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_695e6a75d6ff24cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetNullInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1168)

- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9042)

  **Call shape [`QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9042):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2636)

  Source: [qcbor_spiffy_decode.h:1172](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1172)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5bd69e163543174).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetNullInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1172)

- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L9979)

  **Call shape [`QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L9979):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2927)

  Source: [qcbor_spiffy_decode.h:1849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1849)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c7bc51f1783517d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetRegexInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1849)

- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435)

  **Call shape [`QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9435):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2943)

  Source: [qcbor_spiffy_decode.h:1855](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1855)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a140aa3aab0ab591).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetRegexInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1855)

- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9725)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9725):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4668)

  Source: [qcbor_decode.c:4664](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4664) · [qcbor_spiffy_decode.h:1218](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1218)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_04e2d4372bf0581d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetSimpleInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1218)

- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9190)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9190):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4681)

  Source: [qcbor_decode.c:4677](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4677) · [qcbor_spiffy_decode.h:1223](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1223)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7b6bcef90ca90c5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetSimpleInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1223)

- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9659)

  **Call shape [`QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9659):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2585)

  Source: [qcbor_spiffy_decode.h:508](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b6d5d2cfd99dec7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetTextStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L508)

- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9123)

  **Call shape [`QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9123):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2602)

  Source: [qcbor_spiffy_decode.h:513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2560018ff2cb1db7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetTextStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L513)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9823)

  **Call shape [`QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9823):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6223)

  Source: [qcbor_spiffy_decode.h:446](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_310a2dfb181804d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertAllInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L446)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9288)

  **Call shape [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9288):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6256)

  Source: [qcbor_spiffy_decode.h:452](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9ad6ff6216da4f4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertAllInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L452)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9831)

  **Call shape [`QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9831):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2194)

  Source: [qcbor_spiffy_decode.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ca8f441ec027697).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L415)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9296)

  **Call shape [`QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9296):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2208)

  Source: [qcbor_spiffy_decode.h:421](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_da46b3f11f7aa5ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L421)

- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9711)

  **Call shape [`QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9711):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2228)

  Source: [qcbor_spiffy_decode.h:375](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2fb9c759a0a3e8e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64InMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L375)

- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9176)

  **Call shape [`QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9176):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2239)

  Source: [qcbor_spiffy_decode.h:380](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_563fe7284d056dfe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64InMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L380)

- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L9993)

  **Call shape [`QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L9993):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2784)

  Source: [qcbor_spiffy_decode.h:1739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1739)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6ccdaf0d4de17daa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetURIInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1739)

- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9449)

  **Call shape [`QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9449):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2800)

  Source: [qcbor_spiffy_decode.h:1745](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1745)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fb62d6ebba42dfff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetURIInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1745)

- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9584)

  **Call shape [`QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9584):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2655)

  Source: [qcbor_spiffy_decode.h:1191](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_90bbd4741ef9d6a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUndefinedInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1191)

- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9048)

  **Call shape [`QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9048):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2663)

  Source: [qcbor_spiffy_decode.h:1195](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_26f242b70a10b3c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUndefinedInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1195)

- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10658)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10658):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4160)

  Source: [qcbor_spiffy_decode.h:2068](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2068) · [qcbor_spiffy_decode.h:2070](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2070)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5b008b01cfe3c1ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_EnterBoundedMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2070)

- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10596)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10596):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4299)

  Source: [qcbor_spiffy_decode.h:2074](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2074) · [qcbor_spiffy_decode.h:2076](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2076)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a15f3ff18fbde70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_ExitBoundedMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2076)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9766)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9766):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6404)

  Source: [qcbor_spiffy_decode.h:2112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2112) · [qcbor_spiffy_decode.h:2114](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2114)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f7b3fd051f9181b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetDoubleConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2114)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9231)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9231):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6433)

  Source: [qcbor_spiffy_decode.h:2120](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2120) · [qcbor_spiffy_decode.h:2122](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2122)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eebb4071c7a5f6cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetDoubleConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2122)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9808)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9808):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5617)

  Source: [qcbor_decode.c:5605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5605) · [qcbor_spiffy_decode.h:2087](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2087)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d18962b5ec167d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2089)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9273)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9273):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5645)

  Source: [qcbor_decode.c:5633](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5633) · [qcbor_spiffy_decode.h:2095](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2095)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f6d5c30954f1a357).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2097)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9611)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9611):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3944)

  Source: [qcbor_spiffy_decode.h:2158](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2158) · [qcbor_spiffy_decode.h:2160](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2160)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c80661fbe60b893c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetTaggedStringInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2160)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9075)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9075):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3969)

  Source: [qcbor_spiffy_decode.h:2165](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2165) · [qcbor_spiffy_decode.h:2167](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2167)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2428de3807fdc886).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetTaggedStringInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2167)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9849)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9849):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6028)

  Source: [qcbor_spiffy_decode.h:2051](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2051) · [qcbor_spiffy_decode.h:2053](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2053)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b2b95ee9d6aa6758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetUInt64ConvertInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2053)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9314)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9314):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6057)

  Source: [qcbor_spiffy_decode.h:2060](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2060) · [qcbor_spiffy_decode.h:2062](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2062)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3a96df8b7b7e60e0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetUInt64ConvertInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2062)

- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1647)

  Reads an array from the backend

  **Call shape [`cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1647):**

  ```lm2
  document\binary\cmp\cmp_read_array(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2416)

  Source: [cmp.h:311](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L311) · [cmp.h:312](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_22f8817c61e3d3ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)

- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1661)

  Reads a map from the backend

  **Call shape [`cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1661):**

  ```lm2
  document\binary\cmp\cmp_read_map(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2434)

  Source: [cmp.h:314](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L314) · [cmp.h:315](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2240241f04c0eaf3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)

- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6411)

  Reads the start of an array, returning its element count.

  **Call shape [`mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6411):**

  ```lm2
  document\binary\mpack\mpack_expect_array(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-411)

  Source: [mpack-expect.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L758) · [mpack-expect.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9f6760b4349cb649).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)

- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4366)

  **Call shape [`mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4366):**

  ```lm2
  document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-454)

  Source: [mpack-expect.h:912](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L912) · [mpack-expect.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7ef73a778685a783).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_alloc_impl](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)

- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4419)

  Reads the start of an array of the exact size given.

  **Call shape [`mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4419):**

  ```lm2
  document\binary\mpack\mpack_expect_array_match(input_reader input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-419)

  Source: [mpack-expect.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L805) · [mpack-expect.h:814](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d2dfe3f11d0f4cc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)

- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4453)

  Reads the start of an array with a number of elements at most `max_count`, returning its element count.

  **Call shape [`mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4453):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801)

  Source: [mpack-expect.h:789](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L789) · [mpack-expect.h:801](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6da1293e72cb83a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)

- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4509)

  Reads a nil node or the start of an array with a number of elements at most max_count, returning whether an array was read and placing its number of key/value pairs in count.

  **Result:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4509):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-441)

  Source: [mpack-expect.h:839](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L839) · [mpack-expect.h:852](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb47e23f4183e06d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_max_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)

- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4183)

  Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.

  **Result:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4183):**

  ```lm2
  document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-424)

  Source: [mpack-expect.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L816) · [mpack-expect.h:837](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1e82a50ef8dea3e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)

- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4534)

  Reads the start of an array with a number of elements in the given range, returning its element count.

  **Call shape [`mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4534):**

  ```lm2
  document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-304)

  Source: [mpack-expect.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L775) · [mpack-expect.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c3868ed453f38fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pMantissa`, `MantissaBuffer` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L10910)

  Decode the next item as a big float.

  **Call shape [`QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L10910):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7191)

  Source: [qcbor_spiffy_decode.h:1612](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1612) · [qcbor_spiffy_decode.h:1640](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1640)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c235b44fb7f0aa02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1640)

- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10620)

  Decode the next item as a big float with a big number mantissa.

  **Call shape [`QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10620):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7277)

  Source: [qcbor_spiffy_decode.h:1660](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1660) · [qcbor_spiffy_decode.h:1686](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1686)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_649f8d0f0917d253).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBigFloatBig](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1686)

- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L10846)

  Decode the next item as a big number.

  **Call shape [`QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L10846):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4957)

  Source: [qcbor_spiffy_decode.h:1402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1402) · [qcbor_spiffy_decode.h:1451](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1451)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3aed8a430d485ca3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1451)

- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10409)

  Decode the next item as a Boolean.

  **Call shape [`QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10409):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4567)

  Source: [qcbor_decode.c:4563](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4563) · [qcbor_spiffy_decode.h:1127](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1127)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_27686f8d5cf74f40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBool](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1141)

- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L10926)

  Decode the next item as a decimal fraction.

  **Call shape [`QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L10926):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7006)

  Source: [qcbor_spiffy_decode.h:1474](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1474) · [qcbor_spiffy_decode.h:1521](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1521)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1cd7f8e99f6b4afb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFraction](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1521)

- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10644)

  Decode the next item as a decimal fraction with a big number mantissa.

  **Call shape [`QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10644):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7092)

  Source: [qcbor_spiffy_decode.h:1541](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1541) · [qcbor_spiffy_decode.h:1586](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1586)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_674286e72af02209).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDecimalFractionBig](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1586)

- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10381)

  Decode next item into a double floating-point value.

  **Call shape [`QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10381):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2494)

  Source: [qcbor_spiffy_decode.h:521](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L521) · [qcbor_spiffy_decode.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e27c798bae766011).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L543)

- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10473)

  Decode next item into a double floating-point with basic conversion.

  **Call shape [`QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10473):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2457)

  Source: [qcbor_spiffy_decode.h:557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L557) · [qcbor_spiffy_decode.h:589](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2722a07809cd7d6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L589)

- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10483)

  Decode next item as a double floating-point value with conversion.

  **Call shape [`QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10483):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6606)

  Source: [qcbor_spiffy_decode.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L606) · [qcbor_spiffy_decode.h:630](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fbc597a058dd8249).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDoubleConvertAll](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L630)

- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10395)

  Decode next item into a signed 64-bit integer.

  **Call shape [`QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10395):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2424)

  Source: [qcbor_spiffy_decode.h:209](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L209) · [qcbor_spiffy_decode.h:231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9d8eceb67b66215c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L231)

- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10513)

  Decode next item into a signed 64-bit integer with basic conversions.

  **Call shape [`QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10513):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2387)

  Source: [qcbor_spiffy_decode.h:245](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L245) · [qcbor_spiffy_decode.h:283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_970e70b4591166b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L283)

- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10524)

  Decode next item into a signed 64-bit integer with conversions.

  **Call shape [`QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10524):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5800)

  Source: [qcbor_spiffy_decode.h:300](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L300) · [qcbor_spiffy_decode.h:338](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1b8edb11b428be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetInt64ConvertAll](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L338)

- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10443)

  Decode next item into an unsigned 64-bit integer.

  **Call shape [`QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10443):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2222)

  Source: [qcbor_spiffy_decode.h:355](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L355) · [qcbor_spiffy_decode.h:371](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51538dae0c49d0db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L371)

- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10557)

  Decode next item as an unsigned 64-bit integer with basic conversions.

  **Call shape [`QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10557):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2185)

  Source: [qcbor_spiffy_decode.h:385](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L385) · [qcbor_spiffy_decode.h:410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_801c46144f508163).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L410)

- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10568)

  Decode next item into an unsigned 64-bit integer with conversions

  **Call shape [`QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10568):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6195)

  Source: [qcbor_spiffy_decode.h:427](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L427) · [qcbor_spiffy_decode.h:441](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec2820adcacffe4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUInt64ConvertAll](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L441)

- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10499)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10499):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6376)

  Source: [qcbor_spiffy_decode.h:2105](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2105) · [qcbor_spiffy_decode.h:2107](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2107)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5664cafa407a243a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetDoubleConvert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2107)

- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10540)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10540):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5590)

  Source: [qcbor_decode.c:5579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L5579) · [qcbor_spiffy_decode.h:2080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2080)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0522e8e7ca85bde7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2082)

- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10584)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10584):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6000)

  Source: [qcbor_spiffy_decode.h:2043](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2043) · [qcbor_spiffy_decode.h:2045](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2045)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ae754ec887b38f9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetUInt64Convert](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2045)

- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L8836)

  **Call shape [`QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L8836):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431)

  Source: [qcbor_decode.h:1431](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1431)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_184149f1790c3fd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L8851)

  Convert int64_t to smaller integers safely.

  **Result:** 0 on success -1 if not

  When decoding an integer, the CBOR decoder will return the value as
  an int64_t unless the integer is in the range of `INT64_MAX` and

  **Call shape [`QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L8851):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420)

  Source: [qcbor_decode.h:1376](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1376) · [qcbor_decode.h:1420](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1420)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_546e7d5689646c22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L8863)

  **Call shape [`QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L8863):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442)

  Source: [qcbor_decode.h:1442](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1442)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_845ac6e0e0f25127).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L8876)

  https://github.com/laurencelundblade/QCBOR/pull/243 For backwards compatibility

  **Call shape [`QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L8876):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470)

  Source: [qcbor_decode.h:1463](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1463) · [qcbor_decode.h:1470](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1470)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_234fe67188b9f63a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L8888)

  **Call shape [`QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L8888):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453)

  Source: [qcbor_decode.h:1453](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1453)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_52eb45f95e93d967).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L8900)

  **Call shape [`QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L8900):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492)

  Source: [qcbor_decode.h:1492](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1492)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba828d1b854b3473).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L8912)

  **Call shape [`QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L8912):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481)

  Source: [qcbor_decode.h:1481](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1481)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1fc93f5293e1d3a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14046)

  Get a double out of the input buffer.

  **Result:** The double.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a double and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14046):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2535)

  Source: [UsefulBuf.h:1681](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1681) · [UsefulBuf.h:1693](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1693)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_504386a0c9c591cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1693)

- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14058)

  Get a float out of the input buffer.

  **Result:** The float.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a float and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14058):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2527)

  Source: [UsefulBuf.h:1666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1666) · [UsefulBuf.h:1678](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1678)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1317c3095427c1ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1678)

- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14114)

  Get a `uint16_t` out of the input buffer.

  **Result:** The `uint16_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint16_t` and two bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14114):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2389)

  Source: [UsefulBuf.h:1620](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1620) · [UsefulBuf.h:1632](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1632)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eb0e3dc508d72e21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUint16](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1632)

- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14126)

  Get a `uint32_t` out of the input buffer.

  **Result:** The `uint32_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a `uint32_t` and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14126):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2427)

  Source: [UsefulBuf.h:1635](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1635) · [UsefulBuf.h:1647](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1647)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9ba3a0ce6356a5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1647)

- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14138)

  Get a `uint64_t` out of the input buffer.

  **Result:** The uint64_t.

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint64_t` and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14138):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2460)

  Source: [UsefulBuf.h:1650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1650) · [UsefulBuf.h:1662](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1662)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2df488b78cacc601).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1662)

- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L15831)

  **Call shape [`cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L15831):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393)

  Source: [cbor.h:393](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a607f29694608a30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)

- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15755)

  **Call shape [`cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15755):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_double(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626)

  Source: [cbor.h:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f4720e281781dbf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)

- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15767)

  **Call shape [`cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15767):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_float(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614)

  Source: [cbor.h:614](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b567ed393663c1b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)

- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15700)

  **Call shape [`cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15700):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602)

  Source: [cbor.h:602](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_92141182197db987).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)

- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15777)

  Retrieves the CBOR half-precision floating point (16-bit) value that \a value points to, converts it to the float and store it in `result.` If the iterator `value` does not point to a half-precision floating point value, the behavior is undefined, so checking with \ref cbor_value_get_type or with `cbor_value_is_half_float` is recommended.

  **Call shape [`cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15777):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser_float.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-40)

  Source: [cborparser_float.c:32](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser_float.c#L32) · [cbor.h:601](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05129816d65d6dbc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_half_float_as_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)

- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15789)

  **Call shape [`cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15789):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441)

  Source: [cbor.h:441](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0b05eaa3e1907afb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)

- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L15810)

  **Call shape [`cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L15810):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432)

  Source: [cbor.h:432](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2094ede705034a7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int64](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)

- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L15819)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Call shape [`cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L15819):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-803)

  Source: [cborparser.c:788](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L788) · [cbor.h:450](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0a8987391e21c175).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int64_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)

- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15798)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Call shape [`cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15798):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-843)

  Source: [cborparser.c:828](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L828) · [cbor.h:451](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_15184935148ab459).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)

- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L15919)

  **Call shape [`cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L15919):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418)

  Source: [cbor.h:418](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_70abbdab3e416886).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_raw_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)

- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L15925)

  **Call shape [`cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L15925):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425)

  Source: [cbor.h:425](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_466b0b88fb304026).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_uint64](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)

- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1597)

  Reads a boolean from the backend

  **Call shape [`cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1597):**

  ```lm2
  document\binary\cmp\cmp_read_bool(input_ctx input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2298)

  Source: [cmp.h:287](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L287) · [cmp.h:288](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84d40b2abdd0f6e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)

- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1713)

  Reads a boolean as an unsigned char from the backend; this is useful if your application uses a different boolean type.

  **Call shape [`cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1713):**

  ```lm2
  document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2317)

  Source: [cmp.h:290](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L290) · [cmp.h:294](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_83de7996539440de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bool_as_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)

- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1282)

  Reads a floating point value (either single or double-precision) from the backend

  **Call shape [`cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1282):**

  ```lm2
  document\binary\cmp\cmp_read_decimal(input_ctx input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2265)

  Source: [cmp.h:276](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L276) · [cmp.h:281](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cd203e526f8457d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_decimal](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)

- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1288)

  **Call shape [`cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1288):**

  ```lm2
  document\binary\cmp\cmp_read_double(input_ctx input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2249)

  Source: [cmp.h:484](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3d74fceccddab0d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)

- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1300)

  **Call shape [`cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1300):**

  ```lm2
  document\binary\cmp\cmp_read_float(input_ctx input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2233)

  Source: [cmp.h:483](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91e58b5bb6d7beff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)

- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1332)

  Reads a signed integer that fits inside a signed int

  **Call shape [`cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1332):**

  ```lm2
  document\binary\cmp\cmp_read_int(input_ctx input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1920)

  Source: [cmp.h:252](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L252) · [cmp.h:253](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3514fd0c28e1008c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)

- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1351)

  Reads a signed integer

  **Call shape [`cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1351):**

  ```lm2
  document\binary\cmp\cmp_read_integer(input_ctx input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2002)

  Source: [cmp.h:258](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L258) · [cmp.h:259](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b54c8c3fd10a8d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_integer](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)

- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1312)

  **Call shape [`cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1312):**

  ```lm2
  document\binary\cmp\cmp_read_s16(input_ctx input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1817)

  Source: [cmp.h:472](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_27a175e70d4ebdf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)

- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1338)

  **Call shape [`cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1338):**

  ```lm2
  document\binary\cmp\cmp_read_s32(input_ctx input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1832)

  Source: [cmp.h:473](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cbc8f9742152c0c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)

- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1369)

  **Call shape [`cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1369):**

  ```lm2
  document\binary\cmp\cmp_read_s64(input_ctx input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1847)

  Source: [cmp.h:474](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0d3ffc3d55f93dea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)

- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1394)

  **Call shape [`cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1394):**

  ```lm2
  document\binary\cmp\cmp_read_s8(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1802)

  Source: [cmp.h:471](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0b04e0e93a8b6347).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)

- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1609)

  **Call shape [`cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1609):**

  ```lm2
  document\binary\cmp\cmp_read_u16(input_ctx input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2025)

  Source: [cmp.h:478](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b61211407a14d2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)

- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1628)

  **Call shape [`cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1628):**

  ```lm2
  document\binary\cmp\cmp_read_u32(input_ctx input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2040)

  Source: [cmp.h:479](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1445d21b573fe3c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)

- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1680)

  **Call shape [`cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1680):**

  ```lm2
  document\binary\cmp\cmp_read_u64(input_ctx input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2055)

  Source: [cmp.h:480](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f8486ef0446b8ffb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)

- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1730)

  **Call shape [`cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1730):**

  ```lm2
  document\binary\cmp\cmp_read_u8(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2010)

  Source: [cmp.h:477](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_40373d7d56baa04c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)

- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1635)

  Reads an unsigned integer that fits inside an unsigned int

  **Call shape [`cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1635):**

  ```lm2
  document\binary\cmp\cmp_read_uint(input_ctx input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2131)

  Source: [cmp.h:267](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L267) · [cmp.h:268](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c2464ea62f5b12dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)

- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1692)

  Reads an unsigned integer

  **Call shape [`cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1692):**

  ```lm2
  document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2228)

  Source: [cmp.h:273](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L273) · [cmp.h:274](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2392dc9b597689fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)

- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6371)

  Reads a boolean.

  **Call shape [`mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6371):**

  ```lm2
  document\binary\mpack\mpack_expect_bool(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-327)

  Source: [mpack-expect.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L580) · [mpack-expect.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f7b8a7cc8e78cdb5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)

- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6227)

  Reads a number, returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6227):**

  ```lm2
  document\binary\mpack\mpack_expect_double(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-202)

  Source: [mpack-expect.h:163](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L163) · [mpack-expect.h:172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c1f15de022dd6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)

- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3615)

  Reads a number, ensuring that it falls within the given range and returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3615):**

  ```lm2
  document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-300)

  Source: [mpack-expect.h:475](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L475) · [mpack-expect.h:485](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_014fbbff67a8ec84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_double_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)

- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6234)

  Reads a double. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6234):**

  ```lm2
  document\binary\mpack\mpack_expect_double_strict(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-228)

  Source: [mpack-expect.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L186) · [mpack-expect.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3d75b5d0d87914cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_double_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)

- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6245)

  Reads a number, returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6245):**

  ```lm2
  document\binary\mpack\mpack_expect_float(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-179)

  Source: [mpack-expect.h:150](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L150) · [mpack-expect.h:159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c7c5c8dc24cefdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)

- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3631)

  Reads a number, ensuring that it falls within the given range and returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3631):**

  ```lm2
  document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-297)

  Source: [mpack-expect.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L461) · [mpack-expect.h:471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_037a3434d1c147ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_float_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)

- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6252)

  Reads a float. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6252):**

  ```lm2
  document\binary\mpack\mpack_expect_float_strict(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-218)

  Source: [mpack-expect.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L176) · [mpack-expect.h:182](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d4af8c0353aa4bdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_float_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pDecodedItem`, `value`, `pItem`, `result` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size`, `data`, `maxsize`, `buf`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L10810)

  Decode the next item as a UUID.

  **Call shape [`QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L10810):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3021)

  Source: [qcbor_spiffy_decode.h:1913](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1913) · [qcbor_spiffy_decode.h:1932](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1932)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_87927bc4249dc322).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetBinaryUUID](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1932)

- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10301)

  Decode the next item as a byte string

  **Call shape [`QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10301):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2527)

  Source: [qcbor_spiffy_decode.h:460](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L460) · [qcbor_spiffy_decode.h:474](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cef7cbad33ab23d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetByteString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L474)

- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10751)

  Decode the next item as a date string.

  **Call shape [`QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10751):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2673)

  Source: [qcbor_spiffy_decode.h:1230](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1230) · [qcbor_spiffy_decode.h:1249](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1249)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_112f698b009792ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDateString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1249)

- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10762)

  Decode the next item as a date-only string.

  **Call shape [`QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10762):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2720)

  Source: [qcbor_spiffy_decode.h:1266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1266) · [qcbor_spiffy_decode.h:1285](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1285)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1844462dfbdf800a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetDaysString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1285)

- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L10887)

  Decode the next item as an epoch date.

  **Call shape [`QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L10887):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4747)

  Source: [qcbor_decode.c:4743](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4743) · [qcbor_spiffy_decode.h:1302](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_40416f53ff21db76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDate](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1346)

- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L10864)

  Decode the next item as an days-count epoch date.

  **Call shape [`QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L10864):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4843)

  Source: [qcbor_decode.c:4839](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4839) · [qcbor_spiffy_decode.h:1363](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1363)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5fc43eeaea282276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetEpochDays](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1383)

- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L10830)

  Decode the next item as a MIME message.

  **Call shape [`QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L10830):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2960)

  Source: [qcbor_spiffy_decode.h:1861](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1861) · [qcbor_spiffy_decode.h:1893](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1893)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b045a9ddc743e7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMIMEMessage](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1893)

- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10113)

  Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.

  **Result:** See error table of decoding errors set by QCBORDecode_VGetNext().

  This is the same as QCBORDecode_VGetNext() except it
  doesn't set the internal decoding error and will attempt to decode
  even if the decoder is in the error state.

  **Call shape [`QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10113):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2705)

  Source: [qcbor_decode.c:2701](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2701) · [qcbor_decode.h:982](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L982)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b0a224d1ec3e7b28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10246)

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

  **Call shape [`QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10246):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2783)

  Source: [qcbor_decode.c:2779](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2779) · [qcbor_decode.h:1587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1587)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cb8e2c52bfe288b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10333)

  Returns the tag numbers for an item.

  **Result:** The nth tag number or CBOR_TAG_INVALID64.

  When QCBOR decodes an item that is a tag, it will fully decode tags
  it is able to. Tags that it is unable to process are put in a list
  in the QCBORItem.

  Tags nest. Here the tag with index 0 has the data item as its content. The
  tag with index 1 has the tag at index 0 has its content and so forth.

  Deep tag nesting is rare so this implementation imposes a limit of

  **Call shape [`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10333):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2902)

  Source: [qcbor_decode.c:2898](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2898) · [qcbor_decode.h:1129](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5ae757195ca7bc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13700)

  Returns the tag numbers for last-decoded item.

  **Result:** The nth tag number or CBOR_TAG_INVALID64.

  This returns tags of the most recently decoded item.  See
  QCBORDecode_GetNthTag(). This is particularly of use for spiffy
  decode functions that don't return a `QCBORItem`.

  This does not work for QCBORDecode_GetNext(),
  QCBORDecode_PeekNext(), QCBORDecode_VPeekNext() or
  QCBORDecode_VGetNextConsume() but these all return a

  **Call shape [`QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13700):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2929)

  Source: [qcbor_decode.c:2925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2925) · [qcbor_decode.h:1166](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1166)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cc95a573f602c605).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L13829)

  Decode the next item as a null.

  **Call shape [`QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L13829):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNull(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2617)

  Source: [qcbor_spiffy_decode.h:1154](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1154) · [qcbor_spiffy_decode.h:1165](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1165)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db2cb44ee7e57ee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetNull](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1165)

- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10458)

  Decode the next item as a CBOR simple value.

  **Call shape [`QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10458):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4657)

  Source: [qcbor_decode.c:4653](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L4653) · [qcbor_spiffy_decode.h:1199](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fda14ebdc9eacf6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetSimple](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1215)

- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10314)

  Decode the next item as a text string.

  **Call shape [`QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10314):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2571)

  Source: [qcbor_spiffy_decode.h:488](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L488) · [qcbor_spiffy_decode.h:504](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c752c68d97cb1a7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetTextString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L504)

- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L10794)

  Decode the next item as a URI.

  **Call shape [`QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L10794):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2769)

  Source: [qcbor_spiffy_decode.h:1715](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1715) · [qcbor_spiffy_decode.h:1734](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1734)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c29ae75e9a8d8d5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetURI](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1734)

- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L13836)

  Decode the next item as a CBOR "undefined" item.

  **Call shape [`QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L13836):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2644)

  Source: [qcbor_spiffy_decode.h:1176](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1176) · [qcbor_spiffy_decode.h:1188](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1188)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7d2eb9efd5c3f890).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetUndefined](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1188)

- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10355)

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

  **Call shape [`QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10355):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2826)

  Source: [qcbor_decode.c:2822](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2822) · [qcbor_decode.h:1556](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1556)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_571879618416c0c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10121)

  Get the next data item without consuming it without use of internal error state.

  **Call shape [`QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10121):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2721)

  Source: [qcbor_decode.c:2717](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2717) · [qcbor_decode.h:1052](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f87265f93f97a317).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13717)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13717):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5035)

  Source: [qcbor_spiffy_decode.h:2173](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2173) · [qcbor_spiffy_decode.h:2175](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2175)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_302e9db6f3f24ce6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetMIME](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2175)

- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L8966)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L8966):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4888)

  Source: [qcbor_spiffy_decode.h:2151](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2151) · [qcbor_spiffy_decode.h:2153](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2153)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f0cecab83943d12d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetTaggedString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2153)

- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10368)

  Deprecated -- Configure list of caller-selected tags to be recognized.

  **Call shape [`QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10368):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-698)

  Source: [qcbor_decode.c:694](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L694) · [qcbor_decode.h:1542](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1542)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0167fbf710a5c6d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10132)

  Get the next item (integer, byte string, array...) in the preorder traversal of the CBOR tree.

  **Upstream example:**

  ```c
  Data Item           Nesting Level
  integer                     0
  byte string                 0
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10132):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2766)

  Source: [qcbor_decode.c:2762](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2762) · [qcbor_decode.h:799](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L799)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0abfc7e49af93ae4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10139)

  Get the next item, fully consuming it if it is a map or array.

  **Call shape [`QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10139):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3203)

  Source: [qcbor_decode.c:3199](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3199) · [qcbor_decode.h:999](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L999)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d45699224b6002f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10152)

  Get the next data item without consuming it.

  **Call shape [`QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10152):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2739)

  Source: [qcbor_decode.c:2735](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2735) · [qcbor_decode.h:1025](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1025)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a3fcb4a007d8fc69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14154)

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

  **Call shape [`UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14154):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2377)

  Source: [UsefulBuf.h:1598](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1598) · [UsefulBuf.h:1617](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1617)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5256344326e9b1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetByte](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1617)

- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13322)

  Get pointer to bytes out of the input buffer.

  **Result:** Pointer to bytes.

  This consumes `uNum` bytes from the input buffer. This returns a
  pointer to the start of the `uNum` bytes.

  If there are not `uNum` bytes in the input buffer, `NULL` will be
  returned and the error state is entered.

  This advances the position cursor by `uNum` bytes.

  **Call shape [`UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13322):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-455)

  Source: [UsefulBuf.c:448](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L448) · [UsefulBuf.h:1560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1560)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2af1126e5036cbb9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1576)

- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L629)

  Decode an EBCDIC string to plain text

  **Result:** the length of the plain text string

  **Call shape [`apr_base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L629):**

  ```lm2
  document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_base64.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-165)

  Source: [apr_base64.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L99) · [apr_base64.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_998d539a33ca6761).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15688)

  **Call shape [`cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15688):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555)

  Source: [cbor.h:555](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_745d8feb8134ec17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_byte_string_chunk](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)

- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16079)

  **Call shape [`cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16079):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_next_byte(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362)

  Source: [cbor.h:362](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_50ebc140b4cc9e85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_next_byte](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)

- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L15937)

  **Call shape [`cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L15937):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403)

  Source: [cbor.h:403](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b5abf7e95ffd8633).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_simple_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)

- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L15875)

  **Call shape [`cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L15875):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520)

  Source: [cbor.h:520](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2346d1c8bc5f4324).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_string_chunk_size](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)

- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L15907)

  **Call shape [`cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L15907):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473)

  Source: [cbor.h:473](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c2df0e994bc29db2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_string_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)

- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15712)

  **Call shape [`cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15712):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459)

  Source: [cbor.h:459](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_475fe9fe7f66dbfe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)

- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15639)

  **Call shape [`cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15639):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549)

  Source: [cbor.h:549](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7bd60831b10373ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_text_string_chunk](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)

- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1154)

  Reads packed binary data from the backend

  **Call shape [`cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1154):**

  ```lm2
  document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2396)

  Source: [cmp.h:308](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L308) · [cmp.h:309](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7220f2a38690864d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)

- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1654)

  Reads the size of packed binary data from the backend

  **Call shape [`cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1654):**

  ```lm2
  document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2378)

  Source: [cmp.h:305](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L305) · [cmp.h:306](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84ad69c964891e61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bin_size](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)

- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1546)

  Reads an extended type from the backend

  **Call shape [`cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1546):**

  ```lm2
  document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2690)

  Source: [cmp.h:320](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L320) · [cmp.h:321](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a0537806914a32c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)

- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1507)

  **Call shape [`cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1507):**

  ```lm2
  document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2627)

  Source: [cmp.h:501](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2bb7e4a7d205b27a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)

- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1491)

  **Call shape [`cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1491):**

  ```lm2
  document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2610)

  Source: [cmp.h:500](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b59c60a9923f76a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)

- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1554)

  **Call shape [`cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1554):**

  ```lm2
  document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2655)

  Source: [cmp.h:503](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_129ac3d148b97f9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)

- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1521)

  **Call shape [`cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1521):**

  ```lm2
  document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2638)

  Source: [cmp.h:502](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3cee855ee91387f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)

- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1584)

  **Call shape [`cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1584):**

  ```lm2
  document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2599)

  Source: [cmp.h:499](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_60f435cd58d7a79c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)

- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1568)

  **Call shape [`cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1568):**

  ```lm2
  document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2582)

  Source: [cmp.h:498](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_54b7c40f758854bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)

- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1529)

  Reads the extended type's marker from the backend

  **Call shape [`cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1529):**

  ```lm2
  document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2666)

  Source: [cmp.h:317](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L317) · [cmp.h:318](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fef7bf9cb72772a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)

- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1449)

  **Call shape [`cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1449):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2467)

  Source: [cmp.h:488](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2926223a009f50f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext1](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)

- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1456)

  **Call shape [`cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1456):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2571)

  Source: [cmp.h:496](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f2b5e983bb08fc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)

- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1411)

  **Call shape [`cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1411):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2556)

  Source: [cmp.h:495](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a90b7bcad1e71f92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)

- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1417)

  **Call shape [`cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1417):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2452)

  Source: [cmp.h:487](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d079766e66ff1e7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext1_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)

- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1463)

  **Call shape [`cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1463):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2493)

  Source: [cmp.h:490](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7ba8c85e586a504e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext2](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)

- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1423)

  **Call shape [`cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1423):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2478)

  Source: [cmp.h:489](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_849012147dd26c29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext2_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)

- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1470)

  **Call shape [`cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1470):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2519)

  Source: [cmp.h:492](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b913f724dc83d07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)

- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1429)

  **Call shape [`cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1429):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2504)

  Source: [cmp.h:491](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e2daa0b1e32d56f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext4_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)

- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1477)

  **Call shape [`cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1477):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2545)

  Source: [cmp.h:494](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a53d847888eb325b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)

- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1435)

  **Call shape [`cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1435):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2530)

  Source: [cmp.h:493](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e4ec09e597106dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)

- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2184)

  "Reads" (more like "skips") a NULL value from the backend

  **Call shape [`cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2184):**

  ```lm2
  document\binary\cmp\cmp_read_nil(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2285)

  Source: [cmp.h:284](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L284) · [cmp.h:285](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3a911def11096667).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)

- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1169)

  Reads a string from the backend; according to the spec, the string's data ought to be encoded using UTF-8,

  **Call shape [`cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1169):**

  ```lm2
  document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2355)

  Source: [cmp.h:299](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L299) · [cmp.h:303](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_504de11b9f9bc047).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)

- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1668)

  Reads a string's size from the backend

  **Call shape [`cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1668):**

  ```lm2
  document\binary\cmp\cmp_read_str_size(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2336)

  Source: [cmp.h:296](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L296) · [cmp.h:297](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9bb4d90b6f6703fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_str_size](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)

- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6489)

  mpack_done_bin(mpack_reader_t* reader)

  **Call shape [`mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6489):**

  ```lm2
  document\binary\mpack\mpack_done_bin(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794)

  Source: [mpack-reader.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L787) · [mpack-reader.h:794](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L794)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_76e486aef97526b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6495)

  mpack_done_ext(mpack_reader_t* reader)

  **Call shape [`mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6495):**

  ```lm2
  document\binary\mpack\mpack_done_ext(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808)

  Source: [mpack-reader.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L799) · [mpack-reader.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d9269ae8662241ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6507)

  mpack_done_str(mpack_reader_t* reader)

  **Call shape [`mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6507):**

  ```lm2
  document\binary\mpack\mpack_done_str(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783)

  Source: [mpack-reader.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L776) · [mpack-reader.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d5c5547070ece5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6417)

  Reads the start of a binary blob, returning its size in bytes.

  **Call shape [`mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6417):**

  ```lm2
  document\binary\mpack\mpack_expect_bin(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-555)

  Source: [mpack-expect.h:1093](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1093) · [mpack-expect.h:1102](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_61ba915b28277fbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)

- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4348)

  Reads a binary blob with the given total maximum size, allocating storage for it.

  **Call shape [`mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4348):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-717)

  Source: [mpack-expect.h:1161](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1161) · [mpack-expect.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bec8d8708d6a29a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)

- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L3968)

  Reads a binary blob into the given buffer, returning its size in bytes.

  **Call shape [`mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L3968):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-563)

  Source: [mpack-expect.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1140) · [mpack-expect.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80f6b11f7740e8a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)

- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4484)

  Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.

  **Call shape [`mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4484):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115)

  Source: [mpack-expect.h:1104](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1104) · [mpack-expect.h:1115](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9df0f8b5a44253a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)

- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4426)

  Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.

  **Call shape [`mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4426):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135)

  Source: [mpack-expect.h:1124](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1124) · [mpack-expect.h:1135](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cda85440eb3820c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)

- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4090)

  Reads a binary blob with the exact given size into the given buffer.

  **Call shape [`mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4090):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-580)

  Source: [mpack-expect.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1149) · [mpack-expect.h:1159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0d3fce4a8d03949e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_size_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)

- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L3981)

  Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.

  **Call shape [`mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L3981):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-620)

  Source: [mpack-expect.h:1010](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1010) · [mpack-expect.h:1017](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_091135d7919d9047).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)

- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4296)

  Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

  **Call shape [`mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4296):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-661)

  Source: [mpack-expect.h:1033](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1033) · [mpack-expect.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41830da222113804).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)

- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3495)

  Reads a string, ensuring it exactly matches the given null-terminated string.

  **Call shape [`mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3495):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079)

  Source: [mpack-expect.h:1072](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1072) · [mpack-expect.h:1079](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0bd03dc4b30e7eec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_cstr_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)

- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4103)

  Reads the start of an extension blob, returning its size in bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4103):**

  ```lm2
  document\binary\mpack\mpack_expect_ext(input_reader input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-588)

  Source: [mpack-expect.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1176) · [mpack-expect.h:1200](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a8726fbcbe222ffa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)

- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4138)

  Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into `type.`

  **Call shape [`mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4138):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-743)

  Source: [mpack-expect.h:1296](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1296) · [mpack-expect.h:1318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4361cac24b2e205b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)

- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4120)

  Reads an extension blob into the given buffer, returning its size in bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4120):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-599)

  Source: [mpack-expect.h:1270](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1270) · [mpack-expect.h:1292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc65c45bc0a16276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)

- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4168)

  Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4168):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228)

  Source: [mpack-expect.h:1202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1202) · [mpack-expect.h:1228](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_48979184e1fc201f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)

- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4153)

  Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4153):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263)

  Source: [mpack-expect.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1237) · [mpack-expect.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_35c52940cbb864c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Call template: `document\binary\QCBORDecode_GetNthTag`

Decode CBOR bytes D9 03 E8 01 and recover tag number 1000 from the integer item 1.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\binary\qcbor\QCBORDecodeContext: pCtx
        @document\binary\qcbor\const_QCBORItem: pItem
        uint32_t: uIndex
        return: uint64_t
        run:
            return: document\binary\QCBORDecode_GetNthTag(pCtx pItem uIndex)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pCtx` | A live QCBORDecodeContext initialized for normal decoding over bytes 0xd9,0x03,0xe8,0x01, after one successful QCBORDecode_GetNext. |
| `pItem` | The successfully decoded QCBORItem carrying integer value 1 and its unprocessed tag. |
| `uIndex` | `0` — Index of the innermost retained tag. |

Conditions of this example:

- Tag support must be enabled; do not compile this test with QCBOR_DISABLE_TAGS.
- Keep the decode context and decoded item paired; large tag values can be mapped through context-owned state.
- The fixture owns the context, item and encoded bytes. Finish decoding and release any configured string allocator after the assertion.

The check expects the native result: `1000`.

[LMX example](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L58) · [LMX test](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L73)

Test execution status: `NOT_RUN`.

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pItem`, `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pEncodedCBOR` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13731)

  Tell whether cursor is at end of the input.

  **Result:** Error code possibly indicating end of input.

  This returns the same as QCBORDecode_GetError() except that @ref
  QCBOR_ERR_NO_MORE_ITEMS is returned if the travseral cursor is at
  the end of the CBOR input bytes (not the end of an entered array or
  map).

  **Call shape [`QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13731):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3218)

  Source: [qcbor_decode.c:3214](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3214) · [qcbor_decode.h:1113](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68f759436cc20ed5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13750)

  Get and reset the decoding error.

  **Result:** The decoding error.

  This returns the same as QCBORDecode_GetError() and also resets the
  error state to `QCBOR_SUCCESS`.

  **Call shape [`QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13750):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1662)

  Source: [qcbor_decode.h:1304](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1304) · [qcbor_decode.h:1314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1314)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_437e63fdca1688e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10262)

  Get the encoded bytes that make up an array.

  **Call shape [`QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10262):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2291)

  Source: [qcbor_spiffy_decode.h:736](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L736) · [qcbor_spiffy_decode.h:779](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fd894c50f7b67a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L779)

- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10692)

  Decode the next item as base64 encoded text.

  **Call shape [`QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10692):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2817)

  Source: [qcbor_spiffy_decode.h:1751](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1751) · [qcbor_spiffy_decode.h:1772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1772)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48275e1d7760fb04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1772)

- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10704)

  Decode the next item as base64URL encoded text.

  **Call shape [`QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10704):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2864)

  Source: [qcbor_spiffy_decode.h:1788](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1788) · [qcbor_spiffy_decode.h:1809](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1809)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ec51c10b8f23db6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetB64URL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1809)

- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13765)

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

  **Call shape [`QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13765):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetError(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1656)

  Source: [qcbor_decode.h:1273](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1273) · [qcbor_decode.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d98dfc818f786412).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10271)

  Get the bytes that make up a map.

  **Call shape [`QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10271):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2338)

  Source: [qcbor_spiffy_decode.h:881](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L881) · [qcbor_spiffy_decode.h:925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L925)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3033a66d80253bbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L925)

- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10778)

  Decode the next item as a regular expression.

  **Call shape [`QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10778):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_spiffy_decode.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2912)

  Source: [qcbor_spiffy_decode.h:1825](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1825) · [qcbor_spiffy_decode.h:1844](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1844)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9032818cd0eabe55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_GetRegex](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L1844)

- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L8992)

  Initialize the CBOR decoder context.

  **Call shape [`QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L8992):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-656)

  Source: [qcbor_decode.c:652](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L652) · [qcbor_decode.h:666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_65483e9b2ce7864a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8360)

  Whether an error indicates non-well-formed CBOR.

  **Result:** `true` if the error code indicates non-well-formed CBOR.

  **Call shape [`QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8360):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1670)

  Source: [qcbor_decode.h:1317](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1317) · [qcbor_decode.h:1324](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f90a71f4dabd3f9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8373)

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

  **Call shape [`QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8373):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1681)

  Source: [qcbor_decode.h:1327](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1327) · [qcbor_decode.h:1347](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1347)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a39bb14e002db6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10674)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10674):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3637)

  Source: [qcbor_spiffy_decode.h:2274](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2274) · [qcbor_spiffy_decode.h:2276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2276)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_56d2907f64f7d6f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_GetArrayOrMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2276)

- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10221)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10221):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3736)

  Source: [qcbor_decode.c:3725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3725) · [qcbor_spiffy_decode.h:2282](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2282)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8203417f995bc9ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Private_SearchAndGetArrayOrMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L2284)

- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13777)

  Retrieve the undecoded input buffer.

  **Result:** The input that was given to QCBORDecode_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Call shape [`QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13777):**

  ```lm2
  document\binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1650)

  Source: [qcbor_decode.h:1260](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1260) · [qcbor_decode.h:1270](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1270)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76ff5b7be265bff9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L13846)

  Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.

  **Call shape [`QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L13846):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Rewind(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3263)

  Source: [qcbor_decode.c:3259](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3259) · [qcbor_spiffy_decode.h:942](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L942)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ccbcbd1666b2789f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: QCBORDecode_Rewind](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_spiffy_decode.h#L959)

- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L8929)

  Manually set error condition, or set user-defined error.

  **Call shape [`QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L8929):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1693)

  Source: [qcbor_decode.h:1350](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1350) · [qcbor_decode.h:1371](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1371)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d11ccf369440d35e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9024)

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

  **Call shape [`QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9024):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3105)

  Source: [qcbor_decode.c:3101](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L3101) · [qcbor_decode.h:707](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d264ed79f438c7c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L8952)

  Sets up a custom string allocator for indefinite-length strings

  **Call shape [`QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L8952):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-680)

  Source: [qcbor_decode.c:676](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L676) · [qcbor_decode.h:759](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L759)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_825025ca7b5c0f11).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13791)

  Get the current traversal cursort offset in the input CBOR.

  **Result:** The traversal cursor offset or `UINT32_MAX.`

  The position returned is always the start of the next item that
  would be next decoded with QCBORDecode_VGetNext(). The cursor
  returned may be at the end of the input in which case the next call
  to QCBORDecode_VGetNext() will result in the @ref
  QCBOR_ERR_NO_MORE_ITEMS. See also QCBORDecode_AtEnd().

  If the decoder is in error state from previous decoding,

  **Call shape [`QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13791):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Tell(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [qcbor_decode.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1639)

  Source: [qcbor_decode.h:1067](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1067) · [qcbor_decode.h:1110](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_41e3bf8a693424ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14095)

  Gets the input buffer length.

  **Result:** The length of the input buffer.

  This returns the length of the input buffer set by
  UsefulInputBuf_Init() or UsefulInputBuf_SetBufferLength().

  **Call shape [`UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14095):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2303)

  Source: [UsefulBuf.h:1729](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1729) · [UsefulBuf.h:1739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1739)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1c6121a2b0dd5203).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetBufferLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1739)

- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14076)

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

  **Call shape [`UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14076):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2544)

  Source: [UsefulBuf.h:1697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1697) · [UsefulBuf.h:1726](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1726)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2d0dbd661db758ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetError](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1726)

- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13307)

  Get `UsefulBuf` out of the input buffer.

  **Result:** A `UsefulBufC` with ptr and length of bytes consumed.

  This consumes `uNum` bytes from the input buffer and returns the
  pointer and length for them as a `UsefulBufC`. The length
  returned will always be `uNum.` The position cursor is advanced by

  **Call shape [`UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13307):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2363)

  Source: [UsefulBuf.h:1579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1579) · [UsefulBuf.h:1595](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1595)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6e946bb768439007).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_GetUsefulBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1595)

- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14034)

  Retrieve the undecoded input buffer.

  **Result:** The input that was given to UsefulInputBuf_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Call shape [`UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14034):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2555)

  Source: [UsefulBuf.h:1767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1767) · [UsefulBuf.h:1776](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1776)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eaf8b62e34182793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_RetrieveUndecodedInput](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1776)

- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14234)

  Returns position of end of data in the `UsefulOutBuf`.

  **Result:** position of end of data.

  On a freshly initialized `UsefulOutBuf` with no data added, this
  will return 0. After 10 bytes have been added, it will return 10
  and so on.

  Generally, there is no need to call this for most uses of @ref
  UsefulOutBuf.

  **Call shape [`UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14234):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1985)

  Source: [UsefulBuf.h:925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L925) · [UsefulBuf.h:939](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L939)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3013db0c49bfb591).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_GetEndPosition](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L939)

- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14213)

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

  **Call shape [`UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14213):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2242)

  Source: [UsefulBuf.h:1251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1251) · [UsefulBuf.h:1269](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1269)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3e8da9021385465d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_GetError](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1269)

- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14172)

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

  **Call shape [`UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14172):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2266)

  Source: [UsefulBuf.h:1314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1314) · [UsefulBuf.h:1340](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1340)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_10d674f84e16eeaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_GetOutPlace](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1340)

- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L583)

  Decode a string to plain text

  **Result:** the length of the plain text string

  **Call shape [`apr_base64_decode`](../../docs/core_catalog/bindings/document.lm2#L583):**

  ```lm2
  document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_base64.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-145)

  Source: [apr_base64.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L91) · [apr_base64.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a9549b41b334e9a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L557)

  Determine the maximum buffer length required to decode the plain text string given the encoded string.

  **Result:** the maximum required buffer length for the plain text string

  **Call shape [`apr_base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L557):**

  ```lm2
  document\binary\apr_util\base64_decode_len(input_coded_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_base64.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-132)

  Source: [apr_base64.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L83) · [apr_base64.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_00006c3595fd9839).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L15984)

  **Call shape [`cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L15984):**

  ```lm2
  document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-348)

  Source: [cbor.h:356](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f644a2459f438ebc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_parser_init_reader](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)

- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L15895)

  **Call shape [`cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L15895):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570)

  Source: [cbor.h:570](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f3637be11f866796).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_array_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)

- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L15901)

  **Call shape [`cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L15901):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583)

  Source: [cbor.h:583](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8136ee58bd80c5ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_map_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)

- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16102)

  **Call shape [`cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16102):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_type(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381)

  Source: [cbor.h:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5c03f8959c5fb01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)

- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1382)

  Reads a signed integer that fits inside a signed char

  **Call shape [`cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1382):**

  ```lm2
  document\binary\cmp\cmp_read_char(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1862)

  Source: [cmp.h:246](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L246) · [cmp.h:247](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_10dc3be6cc15a17a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)

- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1358)

  Reads a signed integer that fits inside a signed long

  **Call shape [`cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1358):**

  ```lm2
  document\binary\cmp\cmp_read_long(input_ctx input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1958)

  Source: [cmp.h:255](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L255) · [cmp.h:256](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_66826444ede93677).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)

- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1388)

  **Call shape [`cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1388):**

  ```lm2
  document\binary\cmp\cmp_read_nfix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1770)

  Source: [cmp.h:468](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f813f73ae5de48f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_nfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)

- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1182)

  Reads an object from the backend

  **Call shape [`cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1182):**

  ```lm2
  document\binary\cmp\cmp_read_object(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2701)

  Source: [cmp.h:323](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L323) · [cmp.h:324](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a9b0ed096c10b257).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)

- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1724)

  **Call shape [`cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1724):**

  ```lm2
  document\binary\cmp\cmp_read_pfix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1755)

  Source: [cmp.h:467](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cec189b9f883e14b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_pfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)

- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1400)

  **Call shape [`cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1400):**

  ```lm2
  document\binary\cmp\cmp_read_sfix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1785)

  Source: [cmp.h:470](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9f5da3766fb9eceb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_sfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)

- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1319)

  Reads a signed integer that fits inside a signed short

  **Call shape [`cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1319):**

  ```lm2
  document\binary\cmp\cmp_read_short(input_ctx input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1888)

  Source: [cmp.h:249](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L249) · [cmp.h:250](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d523b9e2044b9340).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)

- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1737)

  Reads an unsigned integer that fits inside an unsigned char

  **Call shape [`cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1737):**

  ```lm2
  document\binary\cmp\cmp_read_uchar(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2070)

  Source: [cmp.h:261](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L261) · [cmp.h:262](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92e1efb8f0fc47e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)

- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1743)

  **Call shape [`cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1743):**

  ```lm2
  document\binary\cmp\cmp_read_ufix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2006)

  Source: [cmp.h:476](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c857101430b93cef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ufix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)

- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1699)

  Reads an unsigned integer that fits inside an unsigned long

  **Call shape [`cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1699):**

  ```lm2
  document\binary\cmp\cmp_read_ulong(input_ctx input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2175)

  Source: [cmp.h:270](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L270) · [cmp.h:271](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ce937626b4f2408a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)

- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1616)

  Reads an unsigned integer that fits inside an unsigned short

  **Call shape [`cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1616):**

  ```lm2
  document\binary\cmp\cmp_read_ushort(input_ctx input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2096)

  Source: [cmp.h:264](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L264) · [cmp.h:265](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3565f87b8344c943).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)

- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6477)

  Reads and discards the next object. This will read and discard all contained data as well if it is a compound type.

  **Call shape [`mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6477):**

  ```lm2
  document\binary\mpack\mpack_discard(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-reader.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-991)

  Source: [mpack-reader.h:813](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L813) · [mpack-reader.h:817](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_46747a9af8028c51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6483)

  Finishes reading an array.

  **Call shape [`mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6483):**

  ```lm2
  document\binary\mpack\mpack_done_array(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761)

  Source: [mpack-reader.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L756) · [mpack-reader.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b5547c56cca24bd5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6501)

  mpack_done_map(mpack_reader_t* reader)

  **Call shape [`mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6501):**

  ```lm2
  document\binary\mpack\mpack_done_map(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772)

  Source: [mpack-reader.h:765](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L765) · [mpack-reader.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L772)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_aa81a29cab74ad25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L3887)

  Finishes reading the given type.

  **Call shape [`mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L3887):**

  ```lm2
  document\binary\mpack\mpack_done_type(input_reader input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-reader.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1082)

  **Implementation in header:** [mpack-reader.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-750)

  Source: [mpack-reader.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L742) · [mpack-reader.h:748](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_90826e0023519bcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3547)

  Expects a string matching one of the strings in the given array, returning its array index.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3547):**

  ```lm2
  document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-771)

  Source: [mpack-expect.h:1349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1349) · [mpack-expect.h:1381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7aff0bee924c185).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_enum](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)

- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3557)

  Expects a string matching one of the strings in the given array returning its array index, or `count` if no strings match.

  **Result:** The index of the matched string, or `count` if it does not
  match or an error occurs

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3557):**

  ```lm2
  document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-794)

  Source: [mpack-expect.h:1383](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1383) · [mpack-expect.h:1416](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d666452d7ad60b87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_enum_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)

- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6513)

  Reads a boolean, raising `mpack_error_type` if its value is not `false.`

  **Call shape [`mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6513):**

  ```lm2
  document\binary\mpack\mpack_expect_false(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-339)

  Source: [mpack-expect.h:592](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L592) · [mpack-expect.h:595](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1463c23e7fbfb69b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)

- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6272)

  Reads a 16-bit signed integer.

  **Call shape [`mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6272):**

  ```lm2
  document\binary\mpack\mpack_expect_i16(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-140)

  Source: [mpack-expect.h:119](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L119) · [mpack-expect.h:127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a3a6feee3452cf2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)

- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3657)

  Reads a 16-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3657):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418)

  Source: [mpack-expect.h:409](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L409) · [mpack-expect.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_87e689fb634e9887).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i16_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)

- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3672)

  Reads a 16-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3672):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-292)

  Source: [mpack-expect.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L350) · [mpack-expect.h:358](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6047ed46ee3f45d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i16_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)

- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6282)

  Reads a 32-bit signed integer.

  **Call shape [`mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6282):**

  ```lm2
  document\binary\mpack\mpack_expect_i32(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-153)

  Source: [mpack-expect.h:129](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L129) · [mpack-expect.h:137](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bb4ab89d1895a207).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)

- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3685)

  Reads a 32-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3685):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431)

  Source: [mpack-expect.h:422](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L422) · [mpack-expect.h:431](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9d4a18b8308423c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i32_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)

- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3700)

  Reads a 32-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3700):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-293)

  Source: [mpack-expect.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L360) · [mpack-expect.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_667c1e9bbb335a78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i32_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)

- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6292)

  Reads a 64-bit signed integer.

  **Call shape [`mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6292):**

  ```lm2
  document\binary\mpack\mpack_expect_i64(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-166)

  Source: [mpack-expect.h:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L139) · [mpack-expect.h:147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20876c501cd88a1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)

- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3713)

  Reads a 64-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3713):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444)

  Source: [mpack-expect.h:435](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L435) · [mpack-expect.h:444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1570642d089f3d89).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i64_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)

- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3739)

  Reads a 64-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3739):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-294)

  Source: [mpack-expect.h:370](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L370) · [mpack-expect.h:378](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb257899bf67ab6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i64_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)

- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6308)

  Reads an 8-bit signed integer.

  **Call shape [`mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6308):**

  ```lm2
  document\binary\mpack\mpack_expect_i8(input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-127)

  Source: [mpack-expect.h:109](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L109) · [mpack-expect.h:117](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_506a0204980a8777).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)

- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3752)

  Reads an 8-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3752):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405)

  Source: [mpack-expect.h:396](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L396) · [mpack-expect.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_314b963af18503c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i8_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)

- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3767)

  Reads an 8-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3767):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-expect.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-291)

  Source: [mpack-expect.h:340](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L340) · [mpack-expect.h:348](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5a3e8af6a0752132).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i8_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)

- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13742)

  Check that a decode completed successfully.

  **Result:** The internal tracked decode error or `QCBOR_SUCCESS`.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  This should always be called at the end of a decode to determine if
  it completed successfully.  For some protocols, checking the return
  value here may be the only error check necessary.

  This returns the internal tracked error if the decoder is in the
  error state, the same one returned by QCBORDecode_GetError().  This
  performs final checks at the end of the decode, and may also return

  **Call shape [`QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13742):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Finish(input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2885)

  Source: [qcbor_decode.c:2881](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2881) · [qcbor_decode.h:1189](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c46dc32f0a97fc64).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10430)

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

  **Call shape [`QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10430):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qcbor_decode.c:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2853)

  Source: [qcbor_decode.c:2849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_decode.c#L2849) · [qcbor_decode.h:1231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_decode.h#L1231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d951d800ddd3c79e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor](https://github.com/laurencelundblade/QCBOR)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
