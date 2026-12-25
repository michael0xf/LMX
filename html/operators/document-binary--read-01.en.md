# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_cmp.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L645) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2755) | MessagePack readers, writers, tags and trees. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L547) | Additional APR services: encoding, containers, XML and data access. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8507) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15286) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document.binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10369)

  Enter an array for decoding in bounded mode.

  **Call shape [`QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10369):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2256) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

  Source: [qcbor_spiffy_decode.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-650) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358) · [qcbor_spiffy_decode.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-705) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a6c23271a94b39e4).

  <a id="reading-method-capi_a6c23271a94b39e4"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9778)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9778):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
  ```

  **C implementation:** [qcbor_decode.c:4116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4116)

  Source: [qcbor_decode.c:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4112) · [qcbor_spiffy_decode.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-708) · [LMX adapter: document.lm2:9771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9771)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_84785822a1b275a1).

  <a id="reading-method-capi_84785822a1b275a1"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9234)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9234):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
  ```

  **C implementation:** [qcbor_decode.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4131)

  Source: [qcbor_decode.c:4127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4127) · [qcbor_spiffy_decode.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-711) · [LMX adapter: document.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9227)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_72788ab6dad08ce3).

  <a id="reading-method-capi_72788ab6dad08ce3"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10926)

  Decode some byte-string wrapped CBOR.

  **Call shape [`QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10926):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4451)

  Source: [qcbor_spiffy_decode.h:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1950) · [LMX adapter: document.lm2:10899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10899) · [qcbor_spiffy_decode.h:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2002) · [LMX adapter: document.lm2:10899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10899)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2928f73f1a1cb071).

  <a id="reading-method-capi_2928f73f1a1cb071"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10135)

  **Call shape [`QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10135):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4467)

  Source: [qcbor_spiffy_decode.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2007) · [LMX adapter: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10125)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01f4e009dbd3f7e3).

  <a id="reading-method-capi_01f4e009dbd3f7e3"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9584)

  **Call shape [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9584):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4483)

  Source: [qcbor_spiffy_decode.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2013) · [LMX adapter: document.lm2:9574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9574)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b37ed48811b60e79).

  <a id="reading-method-capi_b37ed48811b60e79"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10395)

  Enter a map for decoding and searching.

  **Call shape [`QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10395):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2251) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

  Source: [qcbor_spiffy_decode.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-796) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358) · [qcbor_spiffy_decode.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-851) · [LMX adapter: document.lm2:10358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10358)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68d6dd2a23e4c6ca).

  <a id="reading-method-capi_68d6dd2a23e4c6ca"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9755)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9755):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
  ```

  **C implementation:** [qcbor_decode.c:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4079)

  Source: [qcbor_decode.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4075) · [qcbor_spiffy_decode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-854) · [LMX adapter: document.lm2:9748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_aac9a0f6db3def5a).

  <a id="reading-method-capi_aac9a0f6db3def5a"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9211)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9211):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
  ```

  **C implementation:** [qcbor_decode.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4096)

  Source: [qcbor_decode.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4092) · [qcbor_spiffy_decode.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-857) · [LMX adapter: document.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6879d6e6fc80f44e).

  <a id="reading-method-capi_6879d6e6fc80f44e"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13974)

  Exit an array that has been enetered.

  **Call shape [`QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L13974):**

  ```lm2
  document.binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2262) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  Source: [qcbor_spiffy_decode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-714) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-732) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0aca1ce275336039).

  <a id="reading-method-capi_0aca1ce275336039"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13982)

  Exit some bstr-wrapped CBOR has been enetered.

  **Call shape [`QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L13982):**

  ```lm2
  document.binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4499)

  Source: [qcbor_decode.c:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4495) · [qcbor_spiffy_decode.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2019) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e5e2233ceb82b1b7).

  <a id="reading-method-capi_e5e2233ceb82b1b7"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13992)

  Exit a map that has been enetered.

  **Call shape [`QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L13992):**

  ```lm2
  document.binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2268) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  Source: [qcbor_spiffy_decode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-860) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-878) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d9b3ce434185c7f).

  <a id="reading-method-capi_1d9b3ce434185c7f"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9810)

  **Call shape [`QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9810):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2300) · [LMX adapter: document.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

  Source: [qcbor_spiffy_decode.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-784) · [LMX adapter: document.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfccf4ca4e04e607).

  <a id="reading-method-capi_dfccf4ca4e04e607"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9266)

  **Call shape [`QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9266):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2316) · [LMX adapter: document.lm2:9256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

  Source: [qcbor_spiffy_decode.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-790) · [LMX adapter: document.lm2:9256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_106eec530b745175).

  <a id="reading-method-capi_106eec530b745175"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10113)

  **Call shape [`QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10113):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2832) · [LMX adapter: document.lm2:10103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

  Source: [qcbor_spiffy_decode.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1777) · [LMX adapter: document.lm2:10103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ef0e3b8ac8d35bdb).

  <a id="reading-method-capi_ef0e3b8ac8d35bdb"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9562)

  **Call shape [`QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9562):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2848) · [LMX adapter: document.lm2:9552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

  Source: [qcbor_spiffy_decode.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1783) · [LMX adapter: document.lm2:9552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b341e277a9e0c08c).

  <a id="reading-method-capi_b341e277a9e0c08c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10121)

  **Call shape [`QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10121):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2879) · [LMX adapter: document.lm2:10103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

  Source: [qcbor_spiffy_decode.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1814) · [LMX adapter: document.lm2:10103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10103)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_63a3d6d4803e202d).

  <a id="reading-method-capi_63a3d6d4803e202d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9570)

  **Call shape [`QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9570):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2895) · [LMX adapter: document.lm2:9552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

  Source: [qcbor_spiffy_decode.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1820) · [LMX adapter: document.lm2:9552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9552)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b53fb4b2bbd70442).

  <a id="reading-method-capi_b53fb4b2bbd70442"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10062)

  **Call shape [`QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10062):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7309)

  Source: [qcbor_spiffy_decode.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1694) · [LMX adapter: document.lm2:10045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10045)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_911b17b72d9bfc62).

  <a id="reading-method-capi_911b17b72d9bfc62"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9519)

  **Call shape [`QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9519):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7342)

  Source: [qcbor_spiffy_decode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1703) · [LMX adapter: document.lm2:9502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9502)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a74b2b12c64faf8e).

  <a id="reading-method-capi_a74b2b12c64faf8e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10279)

  **Call shape [`QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10279):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7219)

  Source: [qcbor_spiffy_decode.h:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1646) · [LMX adapter: document.lm2:10268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10268)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2188b27a74c9fdc2).

  <a id="reading-method-capi_2188b27a74c9fdc2"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9728)

  **Call shape [`QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9728):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7248)

  Source: [qcbor_spiffy_decode.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1653) · [LMX adapter: document.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9717)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2a9603369b985c79).

  <a id="reading-method-capi_2a9603369b985c79"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10232)

  **Call shape [`QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10232):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **C implementation:** [qcbor_decode.c:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4979)

  Source: [qcbor_spiffy_decode.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1457) · [LMX adapter: document.lm2:10220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10220)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_08e421a21f242338).

  <a id="reading-method-capi_08e421a21f242338"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9681)

  **Call shape [`QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9681):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **C implementation:** [qcbor_decode.c:5002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5002)

  Source: [qcbor_spiffy_decode.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1464) · [LMX adapter: document.lm2:9669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9669)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d7edbfc5536ee5b3).

  <a id="reading-method-capi_d7edbfc5536ee5b3"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10199)

  **Call shape [`QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10199):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3036) · [LMX adapter: document.lm2:10189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10189)

  Source: [qcbor_spiffy_decode.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1937) · [LMX adapter: document.lm2:10189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10189)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c36eb74f122f813a).

  <a id="reading-method-capi_c36eb74f122f813a"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9648)

  **Call shape [`QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9648):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3052) · [LMX adapter: document.lm2:9638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9638)

  Source: [qcbor_spiffy_decode.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1943) · [LMX adapter: document.lm2:9638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9638)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5cdc575c2bfcd25f).

  <a id="reading-method-capi_5cdc575c2bfcd25f"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9883)

  **Call shape [`QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9883):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
  ```

  **C implementation:** [qcbor_decode.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4579)

  Source: [qcbor_spiffy_decode.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1144) · [LMX adapter: document.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9875)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_834b21dd3cd1a045).

  <a id="reading-method-capi_834b21dd3cd1a045"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9340)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9340):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
  ```

  **C implementation:** [qcbor_decode.c:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4593)

  Source: [qcbor_decode.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4589) · [qcbor_spiffy_decode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1149) · [LMX adapter: document.lm2:9331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9331)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a7f35d7f0e950820).

  <a id="reading-method-capi_a7f35d7f0e950820"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9831)

  **Call shape [`QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9831):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2541) · [LMX adapter: document.lm2:9823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9823)

  Source: [qcbor_spiffy_decode.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-478) · [LMX adapter: document.lm2:9823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9823)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3c090c61e6666667).

  <a id="reading-method-capi_3c090c61e6666667"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9287)

  **Call shape [`QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9287):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2555) · [LMX adapter: document.lm2:9279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9279)

  Source: [qcbor_spiffy_decode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-483) · [LMX adapter: document.lm2:9279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9279)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e2b4c2e5e0bbe7f0).

  <a id="reading-method-capi_e2b4c2e5e0bbe7f0"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10149)

  **Call shape [`QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10149):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2688) · [LMX adapter: document.lm2:10139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

  Source: [qcbor_spiffy_decode.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1254) · [LMX adapter: document.lm2:10139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7bb249e46163df25).

  <a id="reading-method-capi_7bb249e46163df25"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9598)

  **Call shape [`QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9598):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2704) · [LMX adapter: document.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

  Source: [qcbor_spiffy_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c867b9752a83652e).

  <a id="reading-method-capi_c867b9752a83652e"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10157)

  **Call shape [`QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10157):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2735) · [LMX adapter: document.lm2:10139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

  Source: [qcbor_spiffy_decode.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1290) · [LMX adapter: document.lm2:10139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10139)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a465f4c36b50bb92).

  <a id="reading-method-capi_a465f4c36b50bb92"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9606)

  **Call shape [`QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9606):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2751) · [LMX adapter: document.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

  Source: [qcbor_spiffy_decode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1296) · [LMX adapter: document.lm2:9588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9588)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6b38df4a184f64e1).

  <a id="reading-method-capi_6b38df4a184f64e1"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10082)

  **Call shape [`QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10082):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7124)

  Source: [qcbor_spiffy_decode.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1594) · [LMX adapter: document.lm2:10066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10066)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba9538e5e36ec1a0).

  <a id="reading-method-capi_ba9538e5e36ec1a0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9531)

  **Call shape [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9531):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7158)

  Source: [qcbor_spiffy_decode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1603) · [LMX adapter: document.lm2:9502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9502)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_99f1713232cc2a93).

  <a id="reading-method-capi_99f1713232cc2a93"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10288)

  **Call shape [`QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10288):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7034)

  Source: [qcbor_spiffy_decode.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1527) · [LMX adapter: document.lm2:10268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10268)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5bb981e04cc1f85).

  <a id="reading-method-capi_b5bb981e04cc1f85"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9743)

  **Call shape [`QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9743):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7063)

  Source: [qcbor_spiffy_decode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1534) · [LMX adapter: document.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9732)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48aee0961251bbd0).

  <a id="reading-method-capi_48aee0961251bbd0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9926)

  **Call shape [`QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9926):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **C implementation:** [qcbor_decode.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6635)

  Source: [qcbor_spiffy_decode.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-635) · [LMX adapter: document.lm2:9916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9916)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4a600a216af48471).

  <a id="reading-method-capi_4a600a216af48471"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9383)

  **Call shape [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9383):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **C implementation:** [qcbor_decode.c:6668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6668)

  Source: [qcbor_spiffy_decode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-641) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_811c49839eea803e).

  <a id="reading-method-capi_811c49839eea803e"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9934)

  **Call shape [`QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9934):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2466) · [LMX adapter: document.lm2:9916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9916)

  Source: [qcbor_spiffy_decode.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-594) · [LMX adapter: document.lm2:9916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9916)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0552689181f9a7f1).

  <a id="reading-method-capi_0552689181f9a7f1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9391)

  **Call shape [`QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9391):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2480) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  Source: [qcbor_spiffy_decode.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-600) · [LMX adapter: document.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db27994ce0e48d67).

  <a id="reading-method-capi_db27994ce0e48d67"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9856)

  **Call shape [`QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9856):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2500) · [LMX adapter: document.lm2:9848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9848)

  Source: [qcbor_spiffy_decode.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-547) · [LMX adapter: document.lm2:9848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9848)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2df94aaed52fd87).

  <a id="reading-method-capi_c2df94aaed52fd87"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9312)

  **Call shape [`QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9312):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2511) · [LMX adapter: document.lm2:9304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9304)

  Source: [qcbor_spiffy_decode.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-552) · [LMX adapter: document.lm2:9304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9304)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b67c2aa9cc2be09).

  <a id="reading-method-capi_3b67c2aa9cc2be09"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10263)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Call shape [`QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10263):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
  ```

  **C implementation:** [qcbor_decode.c:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4761)

  Source: [qcbor_decode.c:4757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4757) · [qcbor_spiffy_decode.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1351) · [LMX adapter: document.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10252)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_02a1ddd2f526091c).

  <a id="reading-method-capi_02a1ddd2f526091c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9712)

  Public function, see header qcbor/qcbor_spiffy_decode.h file

  **Call shape [`QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9712):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
  ```

  **C implementation:** [qcbor_decode.c:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4776)

  Source: [qcbor_decode.c:4772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4772) · [qcbor_spiffy_decode.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1357) · [LMX adapter: document.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0fa4bd328b692ff6).

  <a id="reading-method-capi_0fa4bd328b692ff6"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10248)

  Public function, see header qcbor/qcbor_decode.h

  **Call shape [`QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10248):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
  ```

  **C implementation:** [qcbor_decode.c:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4857)

  Source: [qcbor_decode.c:4853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4853) · [qcbor_spiffy_decode.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1388) · [LMX adapter: document.lm2:10237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10237)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db441bd5632fbb0b).

  <a id="reading-method-capi_db441bd5632fbb0b"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9697)

  Public function, see header qcbor/qcbor_decode.h

  **Call shape [`QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9697):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
  ```

  **C implementation:** [qcbor_decode.c:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4872)

  Source: [qcbor_decode.c:4868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4868) · [qcbor_spiffy_decode.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1394) · [LMX adapter: document.lm2:9686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9686)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5f5771a986bcb2d).

  <a id="reading-method-capi_f5f5771a986bcb2d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9968)

  **Call shape [`QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9968):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **C implementation:** [qcbor_decode.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5828)

  Source: [qcbor_spiffy_decode.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-343) · [LMX adapter: document.lm2:9957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9957)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1adb48ac336f51ca).

  <a id="reading-method-capi_1adb48ac336f51ca"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9425)

  **Call shape [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9425):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **C implementation:** [qcbor_decode.c:5861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5861)

  Source: [qcbor_spiffy_decode.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-349) · [LMX adapter: document.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec5424325926d34e).

  <a id="reading-method-capi_ec5424325926d34e"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9977)

  **Call shape [`QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9977):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2396) · [LMX adapter: document.lm2:9957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9957)

  Source: [qcbor_spiffy_decode.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-288) · [LMX adapter: document.lm2:9957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9957)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3d48bfc090753083).

  <a id="reading-method-capi_3d48bfc090753083"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9434)

  **Call shape [`QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9434):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2410) · [LMX adapter: document.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9414)

  Source: [qcbor_spiffy_decode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-294) · [LMX adapter: document.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9414)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fadd33cdeb17846d).

  <a id="reading-method-capi_fadd33cdeb17846d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9870)

  **Call shape [`QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9870):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2430) · [LMX adapter: document.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9861)

  Source: [qcbor_spiffy_decode.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-235) · [LMX adapter: document.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9861)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ee64f8dd8efc3884).

  <a id="reading-method-capi_ee64f8dd8efc3884"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9326)

  **Call shape [`QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9326):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2441) · [LMX adapter: document.lm2:9317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9317)

  Source: [qcbor_spiffy_decode.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-240) · [LMX adapter: document.lm2:9317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9317)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd03128b56f6de1f).

  <a id="reading-method-capi_cd03128b56f6de1f"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10098)

  Get an item in map by label and type.

  **Call shape [`QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10098):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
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

  Source: [qcbor_decode.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3531) · [qcbor_spiffy_decode.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-966) · [LMX adapter: document.lm2:10087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10087)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_01056ac818259299).

  <a id="reading-method-capi_01056ac818259299"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9547)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9547):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3574)

  Source: [qcbor_decode.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3570) · [qcbor_spiffy_decode.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1007) · [LMX adapter: document.lm2:9536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9536)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b66ba4262de31122).

  <a id="reading-method-capi_b66ba4262de31122"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10354)

  Get multiple labeled items from a CBOR map efficiently.

  **Call shape [`QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10354):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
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

  Source: [qcbor_decode.c:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3982) · [qcbor_spiffy_decode.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1013) · [LMX adapter: document.lm2:10347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10347)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a9f0d8abb54d91b2).

  <a id="reading-method-capi_a9f0d8abb54d91b2"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10477)

  Get a group of labeled items all at once from a map with a callback.

  **Call shape [`QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10477):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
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

  Source: [qcbor_decode.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3992) · [qcbor_spiffy_decode.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1094) · [LMX adapter: document.lm2:10466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10466)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3b10f3f342b58df9).

  <a id="reading-method-capi_3b10f3f342b58df9"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10216)

  **Call shape [`QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10216):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2984) · [LMX adapter: document.lm2:10204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10204)

  Source: [qcbor_spiffy_decode.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1899) · [LMX adapter: document.lm2:10204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10204)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea5e1eb3196af387).

  <a id="reading-method-capi_ea5e1eb3196af387"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9665)

  **Call shape [`QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9665):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3002) · [LMX adapter: document.lm2:9653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9653)

  Source: [qcbor_spiffy_decode.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1907) · [LMX adapter: document.lm2:9653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9653)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_89e0775921dbb7e4).

  <a id="reading-method-capi_89e0775921dbb7e4"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9818)

  **Call shape [`QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9818):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2347) · [LMX adapter: document.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

  Source: [qcbor_spiffy_decode.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-930) · [LMX adapter: document.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9800)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fd9c983236d57170).

  <a id="reading-method-capi_fd9c983236d57170"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9274)

  **Call shape [`QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9274):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2363) · [LMX adapter: document.lm2:9256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

  Source: [qcbor_spiffy_decode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-936) · [LMX adapter: document.lm2:9256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9256)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5e71383d045ac66).

  <a id="reading-method-capi_d5e71383d045ac66"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9761)

  **Call shape [`QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9761):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2628) · [LMX adapter: document.lm2:9748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

  Source: [qcbor_spiffy_decode.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1168) · [LMX adapter: document.lm2:9748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_695e6a75d6ff24cd).

  <a id="reading-method-capi_695e6a75d6ff24cd"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9217)

  **Call shape [`QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9217):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2636) · [LMX adapter: document.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

  Source: [qcbor_spiffy_decode.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1172) · [LMX adapter: document.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f5bd69e163543174).

  <a id="reading-method-capi_f5bd69e163543174"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10171)

  **Call shape [`QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10171):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2927) · [LMX adapter: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10161)

  Source: [qcbor_spiffy_decode.h:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1849) · [LMX adapter: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10161)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c7bc51f1783517d2).

  <a id="reading-method-capi_c7bc51f1783517d2"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9620)

  **Call shape [`QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9620):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2943) · [LMX adapter: document.lm2:9610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9610)

  Source: [qcbor_spiffy_decode.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1855) · [LMX adapter: document.lm2:9610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9610)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a140aa3aab0ab591).

  <a id="reading-method-capi_a140aa3aab0ab591"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9911)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9911):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
  ```

  **C implementation:** [qcbor_decode.c:4668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4668)

  Source: [qcbor_decode.c:4664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4664) · [qcbor_spiffy_decode.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1218) · [LMX adapter: document.lm2:9902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9902)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_04e2d4372bf0581d).

  <a id="reading-method-capi_04e2d4372bf0581d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9368)

  Public function, see header qcbor/qcbor_decode.h file

  **Call shape [`QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9368):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
  ```

  **C implementation:** [qcbor_decode.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4681)

  Source: [qcbor_decode.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4677) · [qcbor_spiffy_decode.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1223) · [LMX adapter: document.lm2:9359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9359)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7b6bcef90ca90c5c).

  <a id="reading-method-capi_7b6bcef90ca90c5c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9843)

  **Call shape [`QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9843):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2585) · [LMX adapter: document.lm2:9835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9835)

  Source: [qcbor_spiffy_decode.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-508) · [LMX adapter: document.lm2:9835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9835)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b6d5d2cfd99dec7a).

  <a id="reading-method-capi_b6d5d2cfd99dec7a"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9299)

  **Call shape [`QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9299):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2602) · [LMX adapter: document.lm2:9291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9291)

  Source: [qcbor_spiffy_decode.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-513) · [LMX adapter: document.lm2:9291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9291)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2560018ff2cb1db7).

  <a id="reading-method-capi_2560018ff2cb1db7"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10012)

  **Call shape [`QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10012):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **C implementation:** [qcbor_decode.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6223)

  Source: [qcbor_spiffy_decode.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-446) · [LMX adapter: document.lm2:10001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10001)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_310a2dfb181804d0).

  <a id="reading-method-capi_310a2dfb181804d0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9469)

  **Call shape [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9469):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **C implementation:** [qcbor_decode.c:6256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6256)

  Source: [qcbor_spiffy_decode.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-452) · [LMX adapter: document.lm2:9458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9458)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9ad6ff6216da4f4d).

  <a id="reading-method-capi_9ad6ff6216da4f4d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10021)

  **Call shape [`QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10021):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2194) · [LMX adapter: document.lm2:10001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10001)

  Source: [qcbor_spiffy_decode.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-415) · [LMX adapter: document.lm2:10001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10001)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ca8f441ec027697).

  <a id="reading-method-capi_8ca8f441ec027697"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9478)

  **Call shape [`QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9478):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2208) · [LMX adapter: document.lm2:9458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9458)

  Source: [qcbor_spiffy_decode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-421) · [LMX adapter: document.lm2:9458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9458)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_da46b3f11f7aa5ed).

  <a id="reading-method-capi_da46b3f11f7aa5ed"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9897)

  **Call shape [`QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9897):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2228) · [LMX adapter: document.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9888)

  Source: [qcbor_spiffy_decode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-375) · [LMX adapter: document.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9888)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2fb9c759a0a3e8e9).

  <a id="reading-method-capi_2fb9c759a0a3e8e9"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9354)

  **Call shape [`QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9354):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2239) · [LMX adapter: document.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9345)

  Source: [qcbor_spiffy_decode.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-380) · [LMX adapter: document.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9345)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_563fe7284d056dfe).

  <a id="reading-method-capi_563fe7284d056dfe"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10185)

  **Call shape [`QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10185):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2784) · [LMX adapter: document.lm2:10175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10175)

  Source: [qcbor_spiffy_decode.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1739) · [LMX adapter: document.lm2:10175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10175)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6ccdaf0d4de17daa).

  <a id="reading-method-capi_6ccdaf0d4de17daa"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9634)

  **Call shape [`QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9634):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2800) · [LMX adapter: document.lm2:9624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9624)

  Source: [qcbor_spiffy_decode.h:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1745) · [LMX adapter: document.lm2:9624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9624)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fb62d6ebba42dfff).

  <a id="reading-method-capi_fb62d6ebba42dfff"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9767)

  **Call shape [`QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9767):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2655) · [LMX adapter: document.lm2:9748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

  Source: [qcbor_spiffy_decode.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1191) · [LMX adapter: document.lm2:9748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9748)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_90bbd4741ef9d6a1).

  <a id="reading-method-capi_90bbd4741ef9d6a1"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9223)

  **Call shape [`QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9223):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
  ```

  **Implementation in header:** [qcbor_spiffy_decode.h:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2663) · [LMX adapter: document.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

  Source: [qcbor_spiffy_decode.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1195) · [LMX adapter: document.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9204)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_26f242b70a10b3c6).

  <a id="reading-method-capi_26f242b70a10b3c6"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10849)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10849):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4160)

  Source: [qcbor_spiffy_decode.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2068) · [LMX adapter: document.lm2:10840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10840) · [qcbor_spiffy_decode.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2070) · [LMX adapter: document.lm2:10840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10840)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5b008b01cfe3c1ed).

  <a id="reading-method-capi_5b008b01cfe3c1ed"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10787)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10787):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
  ```

  **C implementation:** [qcbor_decode.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4299)

  Source: [qcbor_spiffy_decode.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2074) · [LMX adapter: document.lm2:10780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10780) · [qcbor_spiffy_decode.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2076) · [LMX adapter: document.lm2:10780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10780)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a15f3ff18fbde70).

  <a id="reading-method-capi_7a15f3ff18fbde70"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9952)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9952):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6404)

  Source: [qcbor_spiffy_decode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2112) · [LMX adapter: document.lm2:9939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9939) · [qcbor_spiffy_decode.h:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2114) · [LMX adapter: document.lm2:9939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9939)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f7b3fd051f9181b8).

  <a id="reading-method-capi_f7b3fd051f9181b8"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9409)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9409):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6433)

  Source: [qcbor_spiffy_decode.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2120) · [LMX adapter: document.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396) · [qcbor_spiffy_decode.h:2122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2122) · [LMX adapter: document.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9396)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eebb4071c7a5f6cc).

  <a id="reading-method-capi_eebb4071c7a5f6cc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9996)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9996):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Almost-public method to decode a number and convert to int64_t (semi-private).

  </details>

  **C implementation:** [qcbor_decode.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5617)

  Source: [qcbor_decode.c:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5605) · [qcbor_spiffy_decode.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2087) · [LMX adapter: document.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9982)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1d18962b5ec167d0).

  <a id="reading-method-capi_1d18962b5ec167d0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9453)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9453):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Almost-public method to decode a number and convert to int64_t (semi-private).

  </details>

  **C implementation:** [qcbor_decode.c:5645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5645)

  Source: [qcbor_decode.c:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5633) · [qcbor_spiffy_decode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2095) · [LMX adapter: document.lm2:9439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9439)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f6d5c30954f1a357).

  <a id="reading-method-capi_f6d5c30954f1a357"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9795)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9795):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
  ```

  **C implementation:** [qcbor_decode.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3944)

  Source: [qcbor_spiffy_decode.h:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2158) · [LMX adapter: document.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9783) · [qcbor_spiffy_decode.h:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2160) · [LMX adapter: document.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9783)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c80661fbe60b893c).

  <a id="reading-method-capi_c80661fbe60b893c"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9251)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9251):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
  ```

  **C implementation:** [qcbor_decode.c:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3969)

  Source: [qcbor_spiffy_decode.h:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2165) · [LMX adapter: document.lm2:9239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9239) · [qcbor_spiffy_decode.h:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2167) · [LMX adapter: document.lm2:9239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9239)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2428de3807fdc886).

  <a id="reading-method-capi_2428de3807fdc886"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10040)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10040):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6028)

  Source: [qcbor_spiffy_decode.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2051) · [LMX adapter: document.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10026) · [qcbor_spiffy_decode.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2053) · [LMX adapter: document.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10026)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b2b95ee9d6aa6758).

  <a id="reading-method-capi_b2b95ee9d6aa6758"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9497)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9497):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6057)

  Source: [qcbor_spiffy_decode.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2060) · [LMX adapter: document.lm2:9483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9483) · [qcbor_spiffy_decode.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2062) · [LMX adapter: document.lm2:9483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9483)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3a96df8b7b7e60e0).

  <a id="reading-method-capi_3a96df8b7b7e60e0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1716)

  Reads an array from the backend

  **Call shape [`cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1716):**

  ```lm2
  document.binary\cmp\cmp_read_array(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2416)

  Source: [cmp.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-311) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707) · [cmp.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-312) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_22f8817c61e3d3ba).

  <a id="reading-method-capi_22f8817c61e3d3ba"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1732)

  Reads a map from the backend

  **Call shape [`cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1732):**

  ```lm2
  document.binary\cmp\cmp_read_map(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2434)

  Source: [cmp.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-314) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707) · [cmp.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-315) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2240241f04c0eaf3).

  <a id="reading-method-capi_2240241f04c0eaf3"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6361)

  Reads the start of an array, returning its element count.

  **Call shape [`mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6361):**

  ```lm2
  document.binary\mpack\mpack_expect_array(input_reader)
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

  Source: [mpack-expect.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-758) · [LMX adapter: document.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6355) · [mpack-expect.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-773) · [LMX adapter: document.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6355)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9f6760b4349cb649).

  <a id="reading-method-capi_9f6760b4349cb649"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4550)

  **Call shape [`mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4550):**

  ```lm2
  document.binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
  ```

  **C implementation:** [mpack-expect.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-454)

  Source: [mpack-expect.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-912) · [LMX adapter: document.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4536) · [mpack-expect.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-914) · [LMX adapter: document.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4536)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7ef73a778685a783).

  <a id="reading-method-capi_7ef73a778685a783"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4602)

  Reads the start of an array of the exact size given.

  **Call shape [`mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4602):**

  ```lm2
  document.binary\mpack\mpack_expect_array_match(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to the element count of the array.
  mpack_done_array() must be called once all elements have been read.

  mpack_error_type if the value is not an array or if its size does
  not match the given count.

  </details>

  **C implementation:** [mpack-expect.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-419)

  Source: [mpack-expect.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-805) · [LMX adapter: document.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4595) · [mpack-expect.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-814) · [LMX adapter: document.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4595)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d2dfe3f11d0f4cc4).

  <a id="reading-method-capi_d2dfe3f11d0f4cc4"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4636)

  Reads the start of an array with a number of elements at most `max_count`, returning its element count.

  **Call shape [`mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4636):**

  ```lm2
  document.binary\mpack\mpack_expect_array_max(input_reader input_max_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to the element count of the array.
  mpack_done_array() must be called once all elements have been read.

  Zero is returned if an error occurs.

  mpack_error_type if the value is not an array or if its size is
  greater than max_count.

  </details>

  **Implementation in header:** [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4628)

  Source: [mpack-expect.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-789) · [LMX adapter: document.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4628) · [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4628)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6da1293e72cb83a7).

  <a id="reading-method-capi_6da1293e72cb83a7"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4695)

  Reads a nil node or the start of an array with a number of elements at most max_count, returning whether an array was read and placing its number of key/value pairs in count.

  **Result:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4695):**

  ```lm2
  document.binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an array was read, a number of values follow equal to the element count
  of the array. `mpack_done_array`() should also be called once all elements
  have been read (only if an array was read.)

  mpack_error_type if the value is not a nil or array.

  </details>

  **C implementation:** [mpack-expect.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-441)

  Source: [mpack-expect.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-839) · [LMX adapter: document.lm2:4682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4682) · [mpack-expect.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-852) · [LMX adapter: document.lm2:4682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4682)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb47e23f4183e06d).

  <a id="reading-method-capi_fb47e23f4183e06d"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4362)

  Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.

  **Result:** `true` if an array was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4362):**

  ```lm2
  document.binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_1e82a50ef8dea3e4"></a>
  **LMX example · `mpack_expect_array_or_nil`**

  Record the answer from `mpack_expect_array_or_nil` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool document.binary\mpack\mpack_expect_array_or_nil(reader count)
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

  Source: [mpack-expect.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-816) · [LMX adapter: document.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4351) · [mpack-expect.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-837) · [LMX adapter: document.lm2:4351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4351)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1e82a50ef8dea3e4).

  <a id="reading-method-capi_1e82a50ef8dea3e4"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4720)

  Reads the start of an array with a number of elements in the given range, returning its element count.

  **Call shape [`mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4720):**

  ```lm2
  document.binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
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

  Source: [mpack-expect.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-775) · [LMX adapter: document.lm2:4711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4711) · [mpack-expect.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-787) · [LMX adapter: document.lm2:4711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4711)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c3868ed453f38fb).

  <a id="reading-method-capi_5c3868ed453f38fb"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pMantissa`, `MantissaBuffer` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document.binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11100)

  Decode the next item as a big float.

  **Call shape [`QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11100):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7191)

  Source: [qcbor_spiffy_decode.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1612) · [LMX adapter: document.lm2:11083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083) · [qcbor_spiffy_decode.h:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1640) · [LMX adapter: document.lm2:11083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c235b44fb7f0aa02).

  <a id="reading-method-capi_c235b44fb7f0aa02"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10811)

  Decode the next item as a big float with a big number mantissa.

  **Call shape [`QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10811):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_BIGFLOAT and QCBORDecode_GetBigFloat().

  </details>

  **C implementation:** [qcbor_decode.c:7277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7277)

  Source: [qcbor_spiffy_decode.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1660) · [LMX adapter: document.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792) · [qcbor_spiffy_decode.h:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1686) · [LMX adapter: document.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_649f8d0f0917d253).

  <a id="reading-method-capi_649f8d0f0917d253"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11037)

  Decode the next item as a big number.

  **Call shape [`QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11037):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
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

  Source: [qcbor_spiffy_decode.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1402) · [LMX adapter: document.lm2:11025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11025) · [qcbor_spiffy_decode.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1451) · [LMX adapter: document.lm2:11025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11025)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3aed8a430d485ca3).

  <a id="reading-method-capi_3aed8a430d485ca3"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10599)

  Decode the next item as a Boolean.

  **Call shape [`QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10599):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4567)

  Source: [qcbor_decode.c:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4563) · [qcbor_spiffy_decode.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1127) · [LMX adapter: document.lm2:10590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10590)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_27686f8d5cf74f40).

  <a id="reading-method-capi_27686f8d5cf74f40"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11116)

  Decode the next item as a decimal fraction.

  **Call shape [`QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11116):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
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

  Source: [qcbor_spiffy_decode.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1474) · [LMX adapter: document.lm2:11083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083) · [qcbor_spiffy_decode.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1521) · [LMX adapter: document.lm2:11083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11083)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1cd7f8e99f6b4afb).

  <a id="reading-method-capi_1cd7f8e99f6b4afb"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10835)

  Decode the next item as a decimal fraction with a big number mantissa.

  **Call shape [`QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10835):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **C implementation:** [qcbor_decode.c:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-7092)

  Source: [qcbor_spiffy_decode.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1541) · [LMX adapter: document.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792) · [qcbor_spiffy_decode.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1586) · [LMX adapter: document.lm2:10792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10792)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_674286e72af02209).

  <a id="reading-method-capi_674286e72af02209"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10571)

  Decode next item into a double floating-point value.

  **Call shape [`QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10571):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2494) · [LMX adapter: document.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10563)

  Source: [qcbor_spiffy_decode.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-521) · [LMX adapter: document.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10563) · [qcbor_spiffy_decode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-543) · [LMX adapter: document.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10563)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e27c798bae766011).

  <a id="reading-method-capi_e27c798bae766011"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10663)

  Decode next item into a double floating-point with basic conversion.

  **Call shape [`QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10663):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2457) · [LMX adapter: document.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653)

  Source: [qcbor_spiffy_decode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-557) · [LMX adapter: document.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653) · [qcbor_spiffy_decode.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-589) · [LMX adapter: document.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2722a07809cd7d6a).

  <a id="reading-method-capi_2722a07809cd7d6a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10673)

  Decode next item as a double floating-point value with conversion.

  **Call shape [`QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10673):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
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

  Source: [qcbor_spiffy_decode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-606) · [LMX adapter: document.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653) · [qcbor_spiffy_decode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-630) · [LMX adapter: document.lm2:10653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10653)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_fbc597a058dd8249).

  <a id="reading-method-capi_fbc597a058dd8249"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10585)

  Decode next item into a signed 64-bit integer.

  **Call shape [`QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10585):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2424) · [LMX adapter: document.lm2:10576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10576)

  Source: [qcbor_spiffy_decode.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-209) · [LMX adapter: document.lm2:10576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10576) · [qcbor_spiffy_decode.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-231) · [LMX adapter: document.lm2:10576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10576)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9d8eceb67b66215c).

  <a id="reading-method-capi_9d8eceb67b66215c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10703)

  Decode next item into a signed 64-bit integer with basic conversions.

  **Call shape [`QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10703):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2387) · [LMX adapter: document.lm2:10694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694)

  Source: [qcbor_spiffy_decode.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-245) · [LMX adapter: document.lm2:10694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694) · [qcbor_spiffy_decode.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-283) · [LMX adapter: document.lm2:10694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_970e70b4591166b4).

  <a id="reading-method-capi_970e70b4591166b4"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10714)

  Decode next item into a signed 64-bit integer with conversions.

  **Call shape [`QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10714):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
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

  Source: [qcbor_spiffy_decode.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-300) · [LMX adapter: document.lm2:10694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694) · [qcbor_spiffy_decode.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-338) · [LMX adapter: document.lm2:10694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10694)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1b8edb11b428be).

  <a id="reading-method-capi_ff1b8edb11b428be"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10633)

  Decode next item into an unsigned 64-bit integer.

  **Call shape [`QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10633):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_NUMBER_SIGN_CONVERSION is set if the input is a negative
  integer.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  See also QCBORDecode_GetUInt64Convert() and QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2222) · [LMX adapter: document.lm2:10625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10625)

  Source: [qcbor_spiffy_decode.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-355) · [LMX adapter: document.lm2:10625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10625) · [qcbor_spiffy_decode.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-371) · [LMX adapter: document.lm2:10625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10625)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51538dae0c49d0db).

  <a id="reading-method-capi_51538dae0c49d0db"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10747)

  Decode next item as an unsigned 64-bit integer with basic conversions.

  **Call shape [`QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10747):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2185) · [LMX adapter: document.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735)

  Source: [qcbor_spiffy_decode.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-385) · [LMX adapter: document.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735) · [qcbor_spiffy_decode.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-410) · [LMX adapter: document.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_801c46144f508163).

  <a id="reading-method-capi_801c46144f508163"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10758)

  Decode next item into an unsigned 64-bit integer with conversions

  **Call shape [`QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10758):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
  ```

  **C implementation:** [qcbor_decode.c:6195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6195)

  Source: [qcbor_spiffy_decode.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-427) · [LMX adapter: document.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735) · [qcbor_spiffy_decode.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-441) · [LMX adapter: document.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10735)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ec2820adcacffe4e).

  <a id="reading-method-capi_ec2820adcacffe4e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10689)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10689):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6376)

  Source: [qcbor_spiffy_decode.h:2105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2105) · [LMX adapter: document.lm2:10678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10678) · [qcbor_spiffy_decode.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2107) · [LMX adapter: document.lm2:10678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10678)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5664cafa407a243a).

  <a id="reading-method-capi_5664cafa407a243a"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10730)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10730):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Almost-public method to decode a number and convert to int64_t (semi-private).

  </details>

  **C implementation:** [qcbor_decode.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5590)

  Source: [qcbor_decode.c:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5579) · [qcbor_spiffy_decode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2080) · [LMX adapter: document.lm2:10719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10719)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0522e8e7ca85bde7).

  <a id="reading-method-capi_0522e8e7ca85bde7"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10775)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10775):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
  ```

  **C implementation:** [qcbor_decode.c:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-6000)

  Source: [qcbor_spiffy_decode.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2043) · [LMX adapter: document.lm2:10763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10763) · [qcbor_spiffy_decode.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2045) · [LMX adapter: document.lm2:10763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10763)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ae754ec887b38f9d).

  <a id="reading-method-capi_ae754ec887b38f9d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9005)

  **Call shape [`QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9005):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431) · [LMX adapter: document.lm2:8997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8997)

  Source: [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1431) · [LMX adapter: document.lm2:8997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8997)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_184149f1790c3fd9).

  <a id="reading-method-capi_184149f1790c3fd9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9020)

  Convert int64_t to smaller integers safely.

  **Result:** 0 on success -1 if not

  When decoding an integer, the CBOR decoder will return the value as
  an int64_t unless the integer is in the range of `INT64_MAX` and

  **Call shape [`QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9020):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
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

  **Implementation in header:** [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420) · [LMX adapter: document.lm2:9010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9010)

  Source: [qcbor_decode.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1376) · [LMX adapter: document.lm2:9010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9010) · [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1420) · [LMX adapter: document.lm2:9010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9010)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_546e7d5689646c22).

  <a id="reading-method-capi_546e7d5689646c22"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9033)

  **Call shape [`QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9033):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442) · [LMX adapter: document.lm2:9025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9025)

  Source: [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1442) · [LMX adapter: document.lm2:9025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9025)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_845ac6e0e0f25127).

  <a id="reading-method-capi_845ac6e0e0f25127"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9047)

  https://github.com/laurencelundblade/QCBOR/pull/243 For backwards compatibility

  **Call shape [`QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9047):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470) · [LMX adapter: document.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038)

  Source: [qcbor_decode.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1463) · [LMX adapter: document.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038) · [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1470) · [LMX adapter: document.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9038)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_234fe67188b9f63a).

  <a id="reading-method-capi_234fe67188b9f63a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9060)

  **Call shape [`QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9060):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453) · [LMX adapter: document.lm2:9052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9052)

  Source: [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1453) · [LMX adapter: document.lm2:9052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9052)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_52eb45f95e93d967).

  <a id="reading-method-capi_52eb45f95e93d967"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9073)

  **Call shape [`QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9073):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492) · [LMX adapter: document.lm2:9065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9065)

  Source: [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1492) · [LMX adapter: document.lm2:9065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9065)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ba828d1b854b3473).

  <a id="reading-method-capi_ba828d1b854b3473"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9086)

  **Call shape [`QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9086):**

  ```lm2
  document.binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
  ```

  **Implementation in header:** [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481) · [LMX adapter: document.lm2:9078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9078)

  Source: [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1481) · [LMX adapter: document.lm2:9078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9078)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1fc93f5293e1d3a1).

  <a id="reading-method-capi_1fc93f5293e1d3a1"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14216)

  Get a double out of the input buffer.

  **Result:** The double.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a double and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14216):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2535) · [LMX adapter: document.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14208)

  Source: [UsefulBuf.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1681) · [LMX adapter: document.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14208) · [UsefulBuf.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1693) · [LMX adapter: document.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14208)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_504386a0c9c591cd).

  <a id="reading-method-capi_504386a0c9c591cd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14228)

  Get a float out of the input buffer.

  **Result:** The float.

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a float and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14228):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2527) · [LMX adapter: document.lm2:14220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14220)

  Source: [UsefulBuf.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1666) · [LMX adapter: document.lm2:14220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14220) · [UsefulBuf.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1678) · [LMX adapter: document.lm2:14220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14220)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1317c3095427c1ab).

  <a id="reading-method-capi_1317c3095427c1ab"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14284)

  Get a `uint16_t` out of the input buffer.

  **Result:** The `uint16_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint16_t` and two bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14284):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2389) · [LMX adapter: document.lm2:14276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14276)

  Source: [UsefulBuf.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1620) · [LMX adapter: document.lm2:14276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14276) · [UsefulBuf.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1632) · [LMX adapter: document.lm2:14276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14276)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eb0e3dc508d72e21).

  <a id="reading-method-capi_eb0e3dc508d72e21"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14296)

  Get a `uint32_t` out of the input buffer.

  **Result:** The `uint32_t.`

  See UsefulInputBuf_GetByte(). This works the same, except it
  returns a `uint32_t` and four bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14296):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2427) · [LMX adapter: document.lm2:14288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14288)

  Source: [UsefulBuf.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1635) · [LMX adapter: document.lm2:14288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14288) · [UsefulBuf.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1647) · [LMX adapter: document.lm2:14288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14288)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9ba3a0ce6356a5c).

  <a id="reading-method-capi_d9ba3a0ce6356a5c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14308)

  Get a `uint64_t` out of the input buffer.

  **Result:** The uint64_t.

  See UsefulInputBuf_GetByte(). This works the same, except it returns
  a `uint64_t` and eight bytes are consumed.

  The input bytes are interpreted in network order (big endian).

  **Call shape [`UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14308):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2460) · [LMX adapter: document.lm2:14300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14300)

  Source: [UsefulBuf.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1650) · [LMX adapter: document.lm2:14300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14300) · [UsefulBuf.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1662) · [LMX adapter: document.lm2:14300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14300)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2df488b78cacc601).

  <a id="reading-method-capi_2df488b78cacc601"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L15979)

  **Call shape [`cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L15979):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_boolean(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:15972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15972)

  Source: [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:15972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15972)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a607f29694608a30).

  <a id="reading-method-capi_a607f29694608a30"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15903)

  **Call shape [`cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15903):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_double(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:15896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15896)

  Source: [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:15896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15896)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f4720e281781dbf1).

  <a id="reading-method-capi_f4720e281781dbf1"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15915)

  **Call shape [`cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15915):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_float(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15908)

  Source: [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15908)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b567ed393663c1b9).

  <a id="reading-method-capi_b567ed393663c1b9"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15847)

  **Call shape [`cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15847):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_half_float(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:15840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15840)

  Source: [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:15840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15840)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_92141182197db987).

  <a id="reading-method-capi_92141182197db987"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15925)

  Retrieves the CBOR half-precision floating point (16-bit) value that \a value points to, converts it to the float and store it in `result.` If the iterator `value` does not point to a half-precision floating point value, the behavior is undefined, so checking with \ref cbor_value_get_type or with `cbor_value_is_half_float` is recommended.

  **Call shape [`cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15925):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

  </details>

  **C implementation:** [cborparser_float.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-40)

  Source: [cborparser_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-32) · [cbor.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-601) · [LMX adapter: document.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15908)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05129816d65d6dbc).

  <a id="reading-method-capi_05129816d65d6dbc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15937)

  **Call shape [`cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15937):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_int(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:15930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15930)

  Source: [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:15930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0b05eaa3e1907afb).

  <a id="reading-method-capi_0b05eaa3e1907afb"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L15958)

  **Call shape [`cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L15958):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_int64(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:15951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15951)

  Source: [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:15951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15951)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2094ede705034a7d).

  <a id="reading-method-capi_2094ede705034a7d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L15967)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Call shape [`cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L15967):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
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

  Source: [cborparser.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-788) · [cbor.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-450) · [LMX adapter: document.lm2:15951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15951)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0a8987391e21c175).

  <a id="reading-method-capi_0a8987391e21c175"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15946)

  Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

  **Call shape [`cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15946):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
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

  Source: [cborparser.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-828) · [cbor.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-451) · [LMX adapter: document.lm2:15930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_15184935148ab459).

  <a id="reading-method-capi_15184935148ab459"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16067)

  **Call shape [`cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16067):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16060)

  Source: [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16060)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_70abbdab3e416886).

  <a id="reading-method-capi_70abbdab3e416886"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16073)

  **Call shape [`cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16073):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_uint64(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16060)

  Source: [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16060)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_466b0b88fb304026).

  <a id="reading-method-capi_466b0b88fb304026"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1657)

  Reads a boolean from the backend

  **Call shape [`cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1657):**

  ```lm2
  document.binary\cmp\cmp_read_bool(input_ctx input_b)
  ```

  **C implementation:** [cmp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2298)

  Source: [cmp.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-287) · [LMX adapter: document.lm2:1648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1648) · [cmp.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-288) · [LMX adapter: document.lm2:1648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1648)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84d40b2abdd0f6e5).

  <a id="reading-method-capi_84d40b2abdd0f6e5"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1792)

  Reads a boolean as an unsigned char from the backend; this is useful if your application uses a different boolean type.

  **Call shape [`cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1792):**

  ```lm2
  document.binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
  ```

  **C implementation:** [cmp.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2317)

  Source: [cmp.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-290) · [LMX adapter: document.lm2:1782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1782) · [cmp.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-294) · [LMX adapter: document.lm2:1782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1782)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_83de7996539440de).

  <a id="reading-method-capi_83de7996539440de"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1295)

  Reads a floating point value (either single or double-precision) from the backend

  **Call shape [`cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1295):**

  ```lm2
  document.binary\cmp\cmp_read_decimal(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2265)

  Source: [cmp.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-276) · [LMX adapter: document.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1286) · [cmp.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-281) · [LMX adapter: document.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1286)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cd203e526f8457d0).

  <a id="reading-method-capi_cd203e526f8457d0"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1302)

  **Call shape [`cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1302):**

  ```lm2
  document.binary\cmp\cmp_read_double(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2249)

  Source: [cmp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-484) · [LMX adapter: document.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1286)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3d74fceccddab0d3).

  <a id="reading-method-capi_3d74fceccddab0d3"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1315)

  **Call shape [`cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1315):**

  ```lm2
  document.binary\cmp\cmp_read_float(input_ctx input_f)
  ```

  **C implementation:** [cmp.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2233)

  Source: [cmp.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-483) · [LMX adapter: document.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1307)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91e58b5bb6d7beff).

  <a id="reading-method-capi_91e58b5bb6d7beff"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1353)

  Reads a signed integer that fits inside a signed int

  **Call shape [`cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1353):**

  ```lm2
  document.binary\cmp\cmp_read_int(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1920)

  Source: [cmp.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-252) · [LMX adapter: document.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1343) · [cmp.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-253) · [LMX adapter: document.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3514fd0c28e1008c).

  <a id="reading-method-capi_3514fd0c28e1008c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1376)

  Reads a signed integer

  **Call shape [`cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1376):**

  ```lm2
  document.binary\cmp\cmp_read_integer(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2002)

  Source: [cmp.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-258) · [LMX adapter: document.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1366) · [cmp.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-259) · [LMX adapter: document.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1366)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b54c8c3fd10a8d6).

  <a id="reading-method-capi_1b54c8c3fd10a8d6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1329)

  **Call shape [`cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1329):**

  ```lm2
  document.binary\cmp\cmp_read_s16(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1817)

  Source: [cmp.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-472) · [LMX adapter: document.lm2:1320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1320)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_27a175e70d4ebdf1).

  <a id="reading-method-capi_27a175e70d4ebdf1"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1361)

  **Call shape [`cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1361):**

  ```lm2
  document.binary\cmp\cmp_read_s32(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1832)

  Source: [cmp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-473) · [LMX adapter: document.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cbc8f9742152c0c4).

  <a id="reading-method-capi_cbc8f9742152c0c4"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1398)

  **Call shape [`cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1398):**

  ```lm2
  document.binary\cmp\cmp_read_s64(input_ctx input_l)
  ```

  **C implementation:** [cmp.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1847)

  Source: [cmp.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-474) · [LMX adapter: document.lm2:1389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1389)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0d3ffc3d55f93dea).

  <a id="reading-method-capi_0d3ffc3d55f93dea"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1429)

  **Call shape [`cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1429):**

  ```lm2
  document.binary\cmp\cmp_read_s8(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1802)

  Source: [cmp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-471) · [LMX adapter: document.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0b04e0e93a8b6347).

  <a id="reading-method-capi_0b04e0e93a8b6347"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1671)

  **Call shape [`cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1671):**

  ```lm2
  document.binary\cmp\cmp_read_u16(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2025)

  Source: [cmp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-478) · [LMX adapter: document.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1662)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b61211407a14d2e).

  <a id="reading-method-capi_1b61211407a14d2e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1694)

  **Call shape [`cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1694):**

  ```lm2
  document.binary\cmp\cmp_read_u32(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2040)

  Source: [cmp.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-479) · [LMX adapter: document.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1685)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1445d21b573fe3c2).

  <a id="reading-method-capi_1445d21b573fe3c2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1754)

  **Call shape [`cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1754):**

  ```lm2
  document.binary\cmp\cmp_read_u64(input_ctx input_l)
  ```

  **C implementation:** [cmp.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2055)

  Source: [cmp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-480) · [LMX adapter: document.lm2:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1745)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f8486ef0446b8ffb).

  <a id="reading-method-capi_f8486ef0446b8ffb"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1813)

  **Call shape [`cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1813):**

  ```lm2
  document.binary\cmp\cmp_read_u8(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2010)

  Source: [cmp.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-477) · [LMX adapter: document.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_40373d7d56baa04c).

  <a id="reading-method-capi_40373d7d56baa04c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1703)

  Reads an unsigned integer that fits inside an unsigned int

  **Call shape [`cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1703):**

  ```lm2
  document.binary\cmp\cmp_read_uint(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2131)

  Source: [cmp.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-267) · [LMX adapter: document.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1685) · [cmp.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-268) · [LMX adapter: document.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1685)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c2464ea62f5b12dc).

  <a id="reading-method-capi_c2464ea62f5b12dc"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1768)

  Reads an unsigned integer

  **Call shape [`cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1768):**

  ```lm2
  document.binary\cmp\cmp_read_uinteger(input_ctx input_u)
  ```

  **C implementation:** [cmp.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2228)

  Source: [cmp.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-273) · [LMX adapter: document.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1758) · [cmp.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-274) · [LMX adapter: document.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1758)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2392dc9b597689fa).

  <a id="reading-method-capi_2392dc9b597689fa"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6321)

  Reads a boolean.

  **Call shape [`mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6321):**

  ```lm2
  document.binary\mpack\mpack_expect_bool(input_reader)
  ```

  <a id="worked-capi_f7b8a7cc8e78cdb5"></a>
  **LMX example · `mpack_expect_bool`**

  Record the answer from `mpack_expect_bool` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool document.binary\mpack\mpack_expect_bool(reader)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  note: Integers will raise mpack_error_type; the value must be strictly a boolean.

  </details>

  **C implementation:** [mpack-expect.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-327)

  Source: [mpack-expect.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-580) · [LMX adapter: document.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6315) · [mpack-expect.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-585) · [LMX adapter: document.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6315)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f7b8a7cc8e78cdb5).

  <a id="reading-method-capi_f7b8a7cc8e78cdb5"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6177)

  Reads a number, returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6177):**

  ```lm2
  document.binary\mpack\mpack_expect_double(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a very large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-202)

  Source: [mpack-expect.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-163) · [LMX adapter: document.lm2:6170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6170) · [mpack-expect.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-172) · [LMX adapter: document.lm2:6170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6170)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c1f15de022dd6ca).

  <a id="reading-method-capi_0c1f15de022dd6ca"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3792)

  Reads a number, ensuring that it falls within the given range and returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3792):**

  ```lm2
  document.binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a very large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-300)

  Source: [mpack-expect.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-475) · [LMX adapter: document.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3782) · [mpack-expect.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-485) · [LMX adapter: document.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3782)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_014fbbff67a8ec84).

  <a id="reading-method-capi_014fbbff67a8ec84"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6184)

  Reads a double. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6184):**

  ```lm2
  document.binary\mpack\mpack_expect_double_strict(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float or double.

  </details>

  **C implementation:** [mpack-expect.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-228)

  Source: [mpack-expect.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-186) · [LMX adapter: document.lm2:6170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6170) · [mpack-expect.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-192) · [LMX adapter: document.lm2:6170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6170)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3d75b5d0d87914cc).

  <a id="reading-method-capi_3d75b5d0d87914cc"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6195)

  Reads a number, returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6195):**

  ```lm2
  document.binary\mpack\mpack_expect_float(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a double or a large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-179)

  Source: [mpack-expect.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-150) · [LMX adapter: document.lm2:6188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6188) · [mpack-expect.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-159) · [LMX adapter: document.lm2:6188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6188)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5c7c5c8dc24cefdd).

  <a id="reading-method-capi_5c7c5c8dc24cefdd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3807)

  Reads a number, ensuring that it falls within the given range and returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3807):**

  ```lm2
  document.binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a double or a large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-expect.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-297)

  Source: [mpack-expect.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-461) · [LMX adapter: document.lm2:3797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3797) · [mpack-expect.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-471) · [LMX adapter: document.lm2:3797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3797)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_037a3434d1c147ad).

  <a id="reading-method-capi_037a3434d1c147ad"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

- [`document.binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6202)

  Reads a float. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6202):**

  ```lm2
  document.binary\mpack\mpack_expect_float_strict(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float.

  </details>

  **C implementation:** [mpack-expect.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-218)

  Source: [mpack-expect.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-176) · [LMX adapter: document.lm2:6188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6188) · [mpack-expect.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-182) · [LMX adapter: document.lm2:6188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6188)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d4af8c0353aa4bdd).

  <a id="reading-method-capi_d4af8c0353aa4bdd"></a>

  [Explore: How binary, decimal and fixed-point numbers limit precision](../read.html?doc=html/reading/floating-point.en.md&lang=en)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `pDecodedItem`, `value`, `pItem`, `result` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | A byte/text range, nested CBOR or mantissa storage. Range views contain an address and length; MantissaBuffer separately supplies result memory. |
| `uTagRequirement`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `size`, `data`, `maxsize`, `buf`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document.binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11001)

  Decode the next item as a UUID.

  **Call shape [`QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11001):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_UUID.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-3021) · [LMX adapter: document.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10989)

  Source: [qcbor_spiffy_decode.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1913) · [LMX adapter: document.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10989) · [qcbor_spiffy_decode.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1932) · [LMX adapter: document.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_87927bc4249dc322).

  <a id="reading-method-capi_87927bc4249dc322"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10491)

  Decode the next item as a byte string

  **Call shape [`QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10491):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_UNEXPECTED_TYPE error is set.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2527) · [LMX adapter: document.lm2:10482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10482)

  Source: [qcbor_spiffy_decode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-460) · [LMX adapter: document.lm2:10482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10482) · [qcbor_spiffy_decode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-474) · [LMX adapter: document.lm2:10482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10482)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cef7cbad33ab23d6).

  <a id="reading-method-capi_cef7cbad33ab23d6"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10942)

  Decode the next item as a date string.

  **Call shape [`QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10942):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_DATE_STRING.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2673) · [LMX adapter: document.lm2:10930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

  Source: [qcbor_spiffy_decode.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1230) · [LMX adapter: document.lm2:10930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930) · [qcbor_spiffy_decode.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1249) · [LMX adapter: document.lm2:10930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_112f698b009792ed).

  <a id="reading-method-capi_112f698b009792ed"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10953)

  Decode the next item as a date-only string.

  **Call shape [`QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10953):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_DAYS_STRING.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2720) · [LMX adapter: document.lm2:10930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

  Source: [qcbor_spiffy_decode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1266) · [LMX adapter: document.lm2:10930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930) · [qcbor_spiffy_decode.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1285) · [LMX adapter: document.lm2:10930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1844462dfbdf800a).

  <a id="reading-method-capi_1844462dfbdf800a"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11078)

  Decode the next item as an epoch date.

  **Call shape [`QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11078):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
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

  Source: [qcbor_decode.c:4743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4743) · [qcbor_spiffy_decode.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1302) · [LMX adapter: document.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11059)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_40416f53ff21db76).

  <a id="reading-method-capi_40416f53ff21db76"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11055)

  Decode the next item as an days-count epoch date.

  **Call shape [`QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11055):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_DAYS_EPOCH.

  Public function, see header qcbor/qcbor_decode.h

  </details>

  **C implementation:** [qcbor_decode.c:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4843)

  Source: [qcbor_decode.c:4839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4839) · [qcbor_spiffy_decode.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1363) · [LMX adapter: document.lm2:11042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11042)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_5fc43eeaea282276).

  <a id="reading-method-capi_5fc43eeaea282276"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11021)

  Decode the next item as a MIME message.

  **Call shape [`QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11021):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2960) · [LMX adapter: document.lm2:11006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11006)

  Source: [qcbor_spiffy_decode.h:1861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1861) · [LMX adapter: document.lm2:11006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11006) · [qcbor_spiffy_decode.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1893) · [LMX adapter: document.lm2:11006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-11006)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b045a9ddc743e7a).

  <a id="reading-method-capi_4b045a9ddc743e7a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10304)

  Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.

  **Result:** See error table of decoding errors set by QCBORDecode_VGetNext().

  This is the same as QCBORDecode_VGetNext() except it
  doesn't set the internal decoding error and will attempt to decode
  even if the decoder is in the error state.

  **Call shape [`QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10304):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2705)

  Source: [qcbor_decode.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2701) · [qcbor_decode.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-982) · [LMX adapter: document.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10293)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b0a224d1ec3e7b28).

  <a id="reading-method-capi_b0a224d1ec3e7b28"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10436)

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

  **Call shape [`QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10436):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORTagListOut.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2783)

  Source: [qcbor_decode.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2779) · [qcbor_decode.h:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1587) · [LMX adapter: document.lm2:10416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10416)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cb8e2c52bfe288b2).

  <a id="reading-method-capi_cb8e2c52bfe288b2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10523)

  Returns the tag numbers for an item.

  **Result:** The nth tag number or CBOR_TAG_INVALID64.

  When QCBOR decodes an item that is a tag, it will fully decode tags
  it is able to. Tags that it is unable to process are put in a list
  in the QCBORItem.

  Tags nest. Here the tag with index 0 has the data item as its content. The
  tag with index 1 has the tag at index 0 has its content and so forth.

  Deep tag nesting is rare so this implementation imposes a limit of

  **Call shape [`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10523):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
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

  Source: [qcbor_decode.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2898) · [qcbor_decode.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1129) · [LMX adapter: document.lm2:10509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10509)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5ae757195ca7bc1).

  <a id="reading-method-capi_d5ae757195ca7bc1"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13870)

  Returns the tag numbers for last-decoded item.

  **Result:** The nth tag number or CBOR_TAG_INVALID64.

  This returns tags of the most recently decoded item.  See
  QCBORDecode_GetNthTag(). This is particularly of use for spiffy
  decode functions that don't return a `QCBORItem`.

  This does not work for QCBORDecode_GetNext(),
  QCBORDecode_PeekNext(), QCBORDecode_VPeekNext() or
  QCBORDecode_VGetNextConsume() but these all return a

  **Call shape [`QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13870):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORItem, so it is not necessary.

  If a decoding error is set, then this returns CBOR_TAG_INVALID64.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2929)

  Source: [qcbor_decode.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2925) · [qcbor_decode.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1166) · [LMX adapter: document.lm2:13858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13858)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cc95a573f602c605).

  <a id="reading-method-capi_cc95a573f602c605"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L13999)

  Decode the next item as a null.

  **Call shape [`QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L13999):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetNull(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  null. The reason to call this is to see if an error is returned
  or not indicating whether the item is a CBOR null. If it is not
  then the `QCBOR_ERR_UNEXPECTED_TYPE` error is set.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2617) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  Source: [qcbor_spiffy_decode.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1154) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1165) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_db2cb44ee7e57ee0).

  <a id="reading-method-capi_db2cb44ee7e57ee0"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10648)

  Decode the next item as a CBOR simple value.

  **Call shape [`QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10648):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4657)

  Source: [qcbor_decode.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4653) · [qcbor_spiffy_decode.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1199) · [LMX adapter: document.lm2:10638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10638)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fda14ebdc9eacf6).

  <a id="reading-method-capi_9fda14ebdc9eacf6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10504)

  Decode the next item as a text string.

  **Call shape [`QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10504):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_UNEXPECTED_TYPE error is set.

  This does no translation of line endings. See QCBOREncode_AddText()
  for a discussion of line endings in CBOR.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2571) · [LMX adapter: document.lm2:10495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10495)

  Source: [qcbor_spiffy_decode.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-488) · [LMX adapter: document.lm2:10495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10495) · [qcbor_spiffy_decode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-504) · [LMX adapter: document.lm2:10495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10495)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c752c68d97cb1a7c).

  <a id="reading-method-capi_c752c68d97cb1a7c"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L10985)

  Decode the next item as a URI.

  **Call shape [`QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L10985):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_URI.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2769) · [LMX adapter: document.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10973)

  Source: [qcbor_spiffy_decode.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1715) · [LMX adapter: document.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10973) · [qcbor_spiffy_decode.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1734) · [LMX adapter: document.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10973)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c29ae75e9a8d8d5a).

  <a id="reading-method-capi_c29ae75e9a8d8d5a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14006)

  Decode the next item as a CBOR "undefined" item.

  **Call shape [`QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14006):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  undefined. The reason to call this is to see if an error is
  returned or not indicating whether the item is a CBOR undefed
  item. If it is not then the `QCBOR_ERR_UNEXPECTED_TYPE` error is
  set.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2644) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  Source: [qcbor_spiffy_decode.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1176) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965) · [qcbor_spiffy_decode.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1188) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7d2eb9efd5c3f890).

  <a id="reading-method-capi_7d2eb9efd5c3f890"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10545)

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

  **Call shape [`QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10545):**

  ```lm2
  document.binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2826)

  Source: [qcbor_decode.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2822) · [qcbor_decode.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1556) · [LMX adapter: document.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10528)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_571879618416c0c7).

  <a id="reading-method-capi_571879618416c0c7"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10312)

  Get the next data item without consuming it without use of internal error state.

  **Call shape [`QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10312):**

  ```lm2
  document.binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2721)

  Source: [qcbor_decode.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2717) · [qcbor_decode.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1052) · [LMX adapter: document.lm2:10293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10293)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f87265f93f97a317).

  <a id="reading-method-capi_f87265f93f97a317"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13887)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13887):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
  ```

  **C implementation:** [qcbor_decode.c:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-5035)

  Source: [qcbor_spiffy_decode.h:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2173) · [LMX adapter: document.lm2:13875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13875) · [qcbor_spiffy_decode.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2175) · [LMX adapter: document.lm2:13875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13875)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_302e9db6f3f24ce6).

  <a id="reading-method-capi_302e9db6f3f24ce6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9141)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9141):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
  ```

  **C implementation:** [qcbor_decode.c:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-4888)

  Source: [qcbor_spiffy_decode.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2151) · [LMX adapter: document.lm2:9131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9131) · [qcbor_spiffy_decode.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2153) · [LMX adapter: document.lm2:9131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9131)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f0cecab83943d12d).

  <a id="reading-method-capi_f0cecab83943d12d"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10558)

  Deprecated -- Configure list of caller-selected tags to be recognized.

  **Call shape [`QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10558):**

  ```lm2
  document.binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Deprecated public function, see header file

  </details>

  **C implementation:** [qcbor_decode.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-698)

  Source: [qcbor_decode.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-694) · [qcbor_decode.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1542) · [LMX adapter: document.lm2:10550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10550)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0167fbf710a5c6d6).

  <a id="reading-method-capi_0167fbf710a5c6d6"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10323)

  Get the next item (integer, byte string, array...) in the preorder traversal of the CBOR tree.

  **Upstream example:**

  ```c
  Data Item           Nesting Level
  integer                     0
  byte string                 0
  ```

  **Call shape [`QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10323):**

  ```lm2
  document.binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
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

  Source: [qcbor_decode.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2762) · [qcbor_decode.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-799) · [LMX adapter: document.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_0abfc7e49af93ae4).

  <a id="reading-method-capi_0abfc7e49af93ae4"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10330)

  Get the next item, fully consuming it if it is a map or array.

  **Call shape [`QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10330):**

  ```lm2
  document.binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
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

  Source: [qcbor_decode.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3199) · [qcbor_decode.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-999) · [LMX adapter: document.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d45699224b6002f6).

  <a id="reading-method-capi_d45699224b6002f6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10343)

  Get the next data item without consuming it.

  **Call shape [`QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10343):**

  ```lm2
  document.binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pDecodedItem.

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2739)

  Source: [qcbor_decode.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2735) · [qcbor_decode.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1025) · [LMX adapter: document.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10316)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_a3fcb4a007d8fc69).

  <a id="reading-method-capi_a3fcb4a007d8fc69"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14324)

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

  **Call shape [`UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14324):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2377) · [LMX adapter: document.lm2:14312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14312)

  Source: [UsefulBuf.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1598) · [LMX adapter: document.lm2:14312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14312) · [UsefulBuf.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1617) · [LMX adapter: document.lm2:14312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14312)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b5256344326e9b1d).

  <a id="reading-method-capi_b5256344326e9b1d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13494)

  Get pointer to bytes out of the input buffer.

  **Result:** Pointer to bytes.

  This consumes `uNum` bytes from the input buffer. This returns a
  pointer to the start of the `uNum` bytes.

  If there are not `uNum` bytes in the input buffer, `NULL` will be
  returned and the error state is entered.

  This advances the position cursor by `uNum` bytes.

  **Call shape [`UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13494):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
  ```

  <a id="worked-capi_2af1126e5036cbb9"></a>
  **LMX example · `UsefulInputBuf_GetBytes`**

  Save the address returned by `UsefulInputBuf_GetBytes` and check it before accessing the data.

  ```lm2
  const: address :@ document.binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf uNum)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  The core of UsefulInputBuf -- consume bytes without going off end of buffer.

  Code Reviewers: THIS FUNCTION DOES POINTER MATH

  </details>

  **C implementation:** [UsefulBuf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-455)

  Source: [UsefulBuf.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-448) · [UsefulBuf.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1560) · [LMX adapter: document.lm2:13483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2af1126e5036cbb9).

  <a id="reading-method-capi_2af1126e5036cbb9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L630)

  Decode an EBCDIC string to plain text

  **Result:** the length of the plain text string

  **Call shape [`apr_base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L630):**

  ```lm2
  document.binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
  ```

  **C implementation:** [apr_base64.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-165)

  Source: [apr_base64.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-99) · [LMX adapter: document.lm2:621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-621) · [apr_base64.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-105) · [LMX adapter: document.lm2:621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_998d539a33ca6761).

  <a id="reading-method-capi_998d539a33ca6761"></a>

  [Explore: How binary data travels through a text-only channel](../read.html?doc=html/reading/base64.en.md&lang=en)

- [`document.binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15835)

  **Call shape [`cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15835):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Implementation in header:** [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15823)

  Source: [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15823)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_745d8feb8134ec17).

  <a id="reading-method-capi_745d8feb8134ec17"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16230)

  **Call shape [`cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16230):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_next_byte(input_it)
  ```

  **Implementation in header:** [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16225)

  Source: [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16225)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_50ebc140b4cc9e85).

  <a id="reading-method-capi_50ebc140b4cc9e85"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16085)

  **Call shape [`cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16085):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16078)

  Source: [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16078)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_b5abf7e95ffd8633).

  <a id="reading-method-capi_b5abf7e95ffd8633"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16023)

  **Call shape [`cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16023):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
  ```

  **Implementation in header:** [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16016)

  Source: [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16016)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2346d1c8bc5f4324).

  <a id="reading-method-capi_2346d1c8bc5f4324"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16055)

  **Call shape [`cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16055):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_string_length(input_value input_length)
  ```

  **Implementation in header:** [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  Source: [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c2df0e994bc29db2).

  <a id="reading-method-capi_c2df0e994bc29db2"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15859)

  **Call shape [`cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15859):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_tag(input_value input_result)
  ```

  **Implementation in header:** [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:15852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15852)

  Source: [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:15852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15852)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_475fe9fe7f66dbfe).

  <a id="reading-method-capi_475fe9fe7f66dbfe"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15785)

  **Call shape [`cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15785):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Implementation in header:** [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15774)

  Source: [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15774)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7bd60831b10373ad).

  <a id="reading-method-capi_7bd60831b10373ad"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1156)

  Reads packed binary data from the backend

  **Call shape [`cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1156):**

  ```lm2
  document.binary\cmp\cmp_read_bin(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2396)

  Source: [cmp.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-308) · [LMX adapter: document.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1144) · [cmp.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-309) · [LMX adapter: document.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7220f2a38690864d).

  <a id="reading-method-capi_7220f2a38690864d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1724)

  Reads the size of packed binary data from the backend

  **Call shape [`cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1724):**

  ```lm2
  document.binary\cmp\cmp_read_bin_size(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2378)

  Source: [cmp.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-305) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707) · [cmp.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-306) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_84ad69c964891e61).

  <a id="reading-method-capi_84ad69c964891e61"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1600)

  Reads an extended type from the backend

  **Call shape [`cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1600):**

  ```lm2
  document.binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2690)

  Source: [cmp.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-320) · [LMX adapter: document.lm2:1586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1586) · [cmp.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-321) · [LMX adapter: document.lm2:1586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1586)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a0537806914a32c).

  <a id="reading-method-capi_8a0537806914a32c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1557)

  **Call shape [`cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1557):**

  ```lm2
  document.binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2627)

  Source: [cmp.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-501) · [LMX adapter: document.lm2:1544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1544)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2bb7e4a7d205b27a).

  <a id="reading-method-capi_2bb7e4a7d205b27a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1539)

  **Call shape [`cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1539):**

  ```lm2
  document.binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2610)

  Source: [cmp.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-500) · [LMX adapter: document.lm2:1529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1529)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b59c60a9923f76a9).

  <a id="reading-method-capi_b59c60a9923f76a9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1610)

  **Call shape [`cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1610):**

  ```lm2
  document.binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2655)

  Source: [cmp.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-503) · [LMX adapter: document.lm2:1586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1586)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_129ac3d148b97f9c).

  <a id="reading-method-capi_129ac3d148b97f9c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1572)

  **Call shape [`cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1572):**

  ```lm2
  document.binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2638)

  Source: [cmp.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-502) · [LMX adapter: document.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1562)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3cee855ee91387f2).

  <a id="reading-method-capi_3cee855ee91387f2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1643)

  **Call shape [`cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1643):**

  ```lm2
  document.binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
  ```

  **C implementation:** [cmp.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2599)

  Source: [cmp.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-499) · [LMX adapter: document.lm2:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1630)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_60f435cd58d7a79c).

  <a id="reading-method-capi_60f435cd58d7a79c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1625)

  **Call shape [`cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1625):**

  ```lm2
  document.binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2582)

  Source: [cmp.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-498) · [LMX adapter: document.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1615)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_54b7c40f758854bd).

  <a id="reading-method-capi_54b7c40f758854bd"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1581)

  Reads the extended type's marker from the backend

  **Call shape [`cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1581):**

  ```lm2
  document.binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
  ```

  **C implementation:** [cmp.c:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2666)

  Source: [cmp.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-317) · [LMX adapter: document.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1562) · [cmp.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-318) · [LMX adapter: document.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1562)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fef7bf9cb72772a6).

  <a id="reading-method-capi_fef7bf9cb72772a6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1492)

  **Call shape [`cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1492):**

  ```lm2
  document.binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2467)

  Source: [cmp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-488) · [LMX adapter: document.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2926223a009f50f0).

  <a id="reading-method-capi_2926223a009f50f0"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1500)

  **Call shape [`cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1500):**

  ```lm2
  document.binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2571)

  Source: [cmp.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-496) · [LMX adapter: document.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f2b5e983bb08fc5).

  <a id="reading-method-capi_8f2b5e983bb08fc5"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1449)

  **Call shape [`cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1449):**

  ```lm2
  document.binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2556)

  Source: [cmp.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-495) · [LMX adapter: document.lm2:1441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a90b7bcad1e71f92).

  <a id="reading-method-capi_a90b7bcad1e71f92"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1456)

  **Call shape [`cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1456):**

  ```lm2
  document.binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2452)

  Source: [cmp.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-487) · [LMX adapter: document.lm2:1441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d079766e66ff1e7e).

  <a id="reading-method-capi_d079766e66ff1e7e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1508)

  **Call shape [`cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1508):**

  ```lm2
  document.binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2493)

  Source: [cmp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-490) · [LMX adapter: document.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7ba8c85e586a504e).

  <a id="reading-method-capi_7ba8c85e586a504e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1463)

  **Call shape [`cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1463):**

  ```lm2
  document.binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2478)

  Source: [cmp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-489) · [LMX adapter: document.lm2:1441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_849012147dd26c29).

  <a id="reading-method-capi_849012147dd26c29"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1516)

  **Call shape [`cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1516):**

  ```lm2
  document.binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2519)

  Source: [cmp.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-492) · [LMX adapter: document.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b913f724dc83d07).

  <a id="reading-method-capi_6b913f724dc83d07"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1470)

  **Call shape [`cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1470):**

  ```lm2
  document.binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2504)

  Source: [cmp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-491) · [LMX adapter: document.lm2:1441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e2daa0b1e32d56f).

  <a id="reading-method-capi_2e2daa0b1e32d56f"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1524)

  **Call shape [`cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1524):**

  ```lm2
  document.binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2545)

  Source: [cmp.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-494) · [LMX adapter: document.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a53d847888eb325b).

  <a id="reading-method-capi_a53d847888eb325b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1477)

  **Call shape [`cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1477):**

  ```lm2
  document.binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2530)

  Source: [cmp.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-493) · [LMX adapter: document.lm2:1441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2e4ec09e597106dd).

  <a id="reading-method-capi_2e4ec09e597106dd"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2319)

  "Reads" (more like "skips") a NULL value from the backend

  **Call shape [`cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2319):**

  ```lm2
  document.binary\cmp\cmp_read_nil(input_ctx)
  ```

  **C implementation:** [cmp.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2285)

  Source: [cmp.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-284) · [LMX adapter: document.lm2:2312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2312) · [cmp.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-285) · [LMX adapter: document.lm2:2312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2312)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3a911def11096667).

  <a id="reading-method-capi_3a911def11096667"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1173)

  Reads a string from the backend; according to the spec, the string's data ought to be encoded using UTF-8,

  **Call shape [`cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1173):**

  ```lm2
  document.binary\cmp\cmp_read_str(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2355)

  Source: [cmp.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-299) · [LMX adapter: document.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1161) · [cmp.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-303) · [LMX adapter: document.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1161)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_504de11b9f9bc047).

  <a id="reading-method-capi_504de11b9f9bc047"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1740)

  Reads a string's size from the backend

  **Call shape [`cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1740):**

  ```lm2
  document.binary\cmp\cmp_read_str_size(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2336)

  Source: [cmp.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-296) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707) · [cmp.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-297) · [LMX adapter: document.lm2:1707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9bb4d90b6f6703fd).

  <a id="reading-method-capi_9bb4d90b6f6703fd"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6439)

  mpack_done_bin(mpack_reader_t* reader)

  **Call shape [`mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6439):**

  ```lm2
  document.binary\mpack\mpack_done_bin(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading a binary data blob.

  This will track reads to ensure that the correct number of bytes are read.

  </details>

  **Implementation in header:** [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  Source: [mpack-reader.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-787) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_76e486aef97526b1).

  <a id="reading-method-capi_76e486aef97526b1"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6445)

  mpack_done_ext(mpack_reader_t* reader)

  **Call shape [`mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6445):**

  ```lm2
  document.binary\mpack\mpack_done_ext(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading an extended type binary data blob.

  This will track reads to ensure that the correct number of bytes are read.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **Implementation in header:** [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  Source: [mpack-reader.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-799) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d9269ae8662241ac).

  <a id="reading-method-capi_d9269ae8662241ac"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6457)

  mpack_done_str(mpack_reader_t* reader)

  **Call shape [`mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6457):**

  ```lm2
  document.binary\mpack\mpack_done_str(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading a string.

  This will track reads to ensure that the correct number of bytes are read.

  </details>

  **Implementation in header:** [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  Source: [mpack-reader.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-776) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d5c5547070ece5b).

  <a id="reading-method-capi_8d5c5547070ece5b"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6367)

  Reads the start of a binary blob, returning its size in bytes.

  **Call shape [`mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6367):**

  ```lm2
  document.binary\mpack\mpack_expect_bin(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not a binary blob.

  </details>

  **C implementation:** [mpack-expect.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-555)

  Source: [mpack-expect.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1093) · [LMX adapter: document.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6355) · [mpack-expect.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1102) · [LMX adapter: document.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6355)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_61ba915b28277fbb).

  <a id="reading-method-capi_61ba915b28277fbb"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4531)

  Reads a binary blob with the given total maximum size, allocating storage for it.

  **Call shape [`mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4531):**

  ```lm2
  document.binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
  ```

  **C implementation:** [mpack-expect.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-717)

  Source: [mpack-expect.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1161) · [LMX adapter: document.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4520) · [mpack-expect.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1164) · [LMX adapter: document.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bec8d8708d6a29a).

  <a id="reading-method-capi_4bec8d8708d6a29a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4140)

  Reads a binary blob into the given buffer, returning its size in bytes.

  **Call shape [`mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4140):**

  ```lm2
  document.binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For compatibility, this will accept if the underlying type is string or
  binary (since in MessagePack 1.0, strings and binary data were combined
  under the "raw" type which became string in 1.1.)

  </details>

  **C implementation:** [mpack-expect.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-563)

  Source: [mpack-expect.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1140) · [LMX adapter: document.lm2:4129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4129) · [mpack-expect.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1147) · [LMX adapter: document.lm2:4129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4129)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80f6b11f7740e8a4).

  <a id="reading-method-capi_80f6b11f7740e8a4"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4668)

  Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.

  **Call shape [`mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4668):**

  ```lm2
  document.binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not a binary blob or if its
  length does not match.

  </details>

  **Implementation in header:** [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4659)

  Source: [mpack-expect.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1104) · [LMX adapter: document.lm2:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4659) · [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4659)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9df0f8b5a44253a4).

  <a id="reading-method-capi_9df0f8b5a44253a4"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4609)

  Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.

  **Call shape [`mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4609):**

  ```lm2
  document.binary\mpack\mpack_expect_bin_size(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
  once all bytes have been read.

  mpack_error_type if the value is not a binary blob or if its size
  does not match.

  </details>

  **Implementation in header:** [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4595)

  Source: [mpack-expect.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1124) · [LMX adapter: document.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4595) · [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4595)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cda85440eb3820c2).

  <a id="reading-method-capi_cda85440eb3820c2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4265)

  Reads a binary blob with the exact given size into the given buffer.

  **Call shape [`mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4265):**

  ```lm2
  document.binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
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

  Source: [mpack-expect.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1149) · [LMX adapter: document.lm2:4255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4255) · [mpack-expect.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1159) · [LMX adapter: document.lm2:4255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4255)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0d3fce4a8d03949e).

  <a id="reading-method-capi_0d3fce4a8d03949e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4154)

  Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.

  **Call shape [`mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4154):**

  ```lm2
  document.binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Raises mpack_error_too_big if there is not enough room for the string and null-terminator.
  Raises mpack_error_type if the value is not a string or contains a null byte.

  </details>

  **C implementation:** [mpack-expect.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-620)

  Source: [mpack-expect.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1010) · [LMX adapter: document.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4144) · [mpack-expect.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1017) · [LMX adapter: document.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_091135d7919d9047).

  <a id="reading-method-capi_091135d7919d9047"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4477)

  Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

  **Call shape [`mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4477):**

  ```lm2
  document.binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  mpack_error_too_big If the string plus null-terminator is larger than the given maxsize.
  mpack_error_type If the value is not a string or contains a null byte.

  </details>

  **C implementation:** [mpack-expect.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-661)

  Source: [mpack-expect.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1033) · [LMX adapter: document.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4466) · [mpack-expect.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1045) · [LMX adapter: document.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4466)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41830da222113804).

  <a id="reading-method-capi_41830da222113804"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3673)

  Reads a string, ensuring it exactly matches the given null-terminated string.

  **Call shape [`mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3673):**

  ```lm2
  document.binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remember that maps are unordered in JSON. Don't use this for map keys
  unless the map has only a single key!

  </details>

  **Implementation in header:** [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3666)

  Source: [mpack-expect.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1072) · [LMX adapter: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3666) · [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3666)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0bd03dc4b30e7eec).

  <a id="reading-method-capi_0bd03dc4b30e7eec"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4278)

  Reads the start of an extension blob, returning its size in bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4278):**

  ```lm2
  document.binary\mpack\mpack_expect_ext(input_reader input_type)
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

  Source: [mpack-expect.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1176) · [LMX adapter: document.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4270) · [mpack-expect.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1200) · [LMX adapter: document.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4270)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a8726fbcbe222ffa).

  <a id="reading-method-capi_a8726fbcbe222ffa"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4315)

  Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into `type.`

  **Call shape [`mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4315):**

  ```lm2
  document.binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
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

  Source: [mpack-expect.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1296) · [LMX adapter: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301) · [mpack-expect.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1318) · [LMX adapter: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4361cac24b2e205b).

  <a id="reading-method-capi_4361cac24b2e205b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4296)

  Reads an extension blob into the given buffer, returning its size in bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4296):**

  ```lm2
  document.binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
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

  Source: [mpack-expect.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1270) · [LMX adapter: document.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4283) · [mpack-expect.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1292) · [LMX adapter: document.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4283)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc65c45bc0a16276).

  <a id="reading-method-capi_fc65c45bc0a16276"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4346)

  Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4346):**

  ```lm2
  document.binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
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

  **Implementation in header:** [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4334)

  Source: [mpack-expect.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1202) · [LMX adapter: document.lm2:4334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4334) · [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4334)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_48979184e1fc201f).

  <a id="reading-method-capi_48979184e1fc201f"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4330)

  Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into `type.`

  **Call shape [`mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4330):**

  ```lm2
  document.binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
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

  **Implementation in header:** [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4320)

  Source: [mpack-expect.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1237) · [LMX adapter: document.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4320) · [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4320)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_35c52940cbb864c7).

  <a id="reading-method-capi_35c52940cbb864c7"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

<a id="example-capi_d5ae757195ca7bc1"></a>
#### LMX example · `QCBORDecode_GetNthTag`

Read hexadecimal CBOR bytes `D9 03 E8 01` with `QCBORDecode_GetNext`. The last byte encodes the integer 1. Retrieve its first tag separately.

```lm2
FirstTag:
    context :@document.binary\qcbor\QCBORDecodeContext
    const: item :@document.binary\qcbor\QCBORItem
    return: uint64_t
    run:
        index :uint32_t 0
        return: document.binary\qcbor\QCBORDecode_GetNthTag(context item index)
```

The tag number is 1000. An application can use the tag to decide how to interpret the number.

[`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d5ae757195ca7bc1) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L58) · [Call check](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L73)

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

- [`document.binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13901)

  Tell whether cursor is at end of the input.

  **Result:** Error code possibly indicating end of input.

  This returns the same as QCBORDecode_GetError() except that @ref
  QCBOR_ERR_NO_MORE_ITEMS is returned if the travseral cursor is at
  the end of the CBOR input bytes (not the end of an entered array or
  map).

  **Call shape [`QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13901):**

  ```lm2
  document.binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3218)

  Source: [qcbor_decode.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3214) · [qcbor_decode.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1113) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_68f759436cc20ed5).

  <a id="reading-method-capi_68f759436cc20ed5"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13920)

  Get and reset the decoding error.

  **Result:** The decoding error.

  This returns the same as QCBORDecode_GetError() and also resets the
  error state to `QCBOR_SUCCESS`.

  **Call shape [`QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13920):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
  ```

  **Implementation in header:** [qcbor_decode.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1662) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

  Source: [qcbor_decode.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1304) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892) · [qcbor_decode.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1314) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_437e63fdca1688e8).

  <a id="reading-method-capi_437e63fdca1688e8"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10452)

  Get the encoded bytes that make up an array.

  **Call shape [`QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10452):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2291) · [LMX adapter: document.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

  Source: [qcbor_spiffy_decode.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-736) · [LMX adapter: document.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441) · [qcbor_spiffy_decode.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-779) · [LMX adapter: document.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9fd894c50f7b67a4).

  <a id="reading-method-capi_9fd894c50f7b67a4"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10883)

  Decode the next item as base64 encoded text.

  **Call shape [`QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10883):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_BASE64.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2817) · [LMX adapter: document.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

  Source: [qcbor_spiffy_decode.h:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1751) · [LMX adapter: document.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870) · [qcbor_spiffy_decode.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1772) · [LMX adapter: document.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_48275e1d7760fb04).

  <a id="reading-method-capi_48275e1d7760fb04"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10895)

  Decode the next item as base64URL encoded text.

  **Call shape [`QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10895):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_BASE64URL.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2864) · [LMX adapter: document.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

  Source: [qcbor_spiffy_decode.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1788) · [LMX adapter: document.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870) · [qcbor_spiffy_decode.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1809) · [LMX adapter: document.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10870)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8ec51c10b8f23db6).

  <a id="reading-method-capi_8ec51c10b8f23db6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13935)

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

  **Call shape [`QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13935):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetError(input_pCtx)
  ```

  **Implementation in header:** [qcbor_decode.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1656) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

  Source: [qcbor_decode.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1273) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892) · [qcbor_decode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1301) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d98dfc818f786412).

  <a id="reading-method-capi_d98dfc818f786412"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10461)

  Get the bytes that make up a map.

  **Call shape [`QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10461):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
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

  **Implementation in header:** [qcbor_spiffy_decode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2338) · [LMX adapter: document.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

  Source: [qcbor_spiffy_decode.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-881) · [LMX adapter: document.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441) · [qcbor_spiffy_decode.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-925) · [LMX adapter: document.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3033a66d80253bbf).

  <a id="reading-method-capi_3033a66d80253bbf"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10969)

  Decode the next item as a regular expression.

  **Call shape [`QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10969):**

  ```lm2
  document.binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_TYPE_REGEX.

  </details>

  **Implementation in header:** [qcbor_spiffy_decode.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2912) · [LMX adapter: document.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10957)

  Source: [qcbor_spiffy_decode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1825) · [LMX adapter: document.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10957) · [qcbor_spiffy_decode.h:1844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-1844) · [LMX adapter: document.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10957)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9032818cd0eabe55).

  <a id="reading-method-capi_9032818cd0eabe55"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9167)

  Initialize the CBOR decoder context.

  **Call shape [`QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9167):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header file

  </details>

  **C implementation:** [qcbor_decode.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-656)

  Source: [qcbor_decode.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-652) · [qcbor_decode.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-666) · [LMX adapter: document.lm2:9146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9146)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_65483e9b2ce7864a).

  <a id="reading-method-capi_65483e9b2ce7864a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8671)

  Whether an error indicates non-well-formed CBOR.

  **Result:** `true` if the error code indicates non-well-formed CBOR.

  **Call shape [`QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8671):**

  ```lm2
  document.binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
  ```

  **Implementation in header:** [qcbor_decode.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1670) · [LMX adapter: document.lm2:8664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

  Source: [qcbor_decode.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1317) · [LMX adapter: document.lm2:8664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664) · [qcbor_decode.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1324) · [LMX adapter: document.lm2:8664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f90a71f4dabd3f9b).

  <a id="reading-method-capi_f90a71f4dabd3f9b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8684)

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

  **Call shape [`QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8684):**

  ```lm2
  document.binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBORError.

  </details>

  **Implementation in header:** [qcbor_decode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1681) · [LMX adapter: document.lm2:8664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

  Source: [qcbor_decode.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1327) · [LMX adapter: document.lm2:8664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664) · [qcbor_decode.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1347) · [LMX adapter: document.lm2:8664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8664)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a39bb14e002db6a).

  <a id="reading-method-capi_7a39bb14e002db6a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10865)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10865):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
  ```

  **C implementation:** [qcbor_decode.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3637)

  Source: [qcbor_spiffy_decode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2274) · [LMX adapter: document.lm2:10854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10854) · [qcbor_spiffy_decode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2276) · [LMX adapter: document.lm2:10854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10854)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_56d2907f64f7d6f7).

  <a id="reading-method-capi_56d2907f64f7d6f7"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10411)

  Semi-private funcion used by public inline functions. See qcbor_decode.c

  **Call shape [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10411):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Semi-private. Get pointer, length and item count of an array or map.

  </details>

  **C implementation:** [qcbor_decode.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3736)

  Source: [qcbor_decode.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3725) · [qcbor_spiffy_decode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-2282) · [LMX adapter: document.lm2:10400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10400)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8203417f995bc9ca).

  <a id="reading-method-capi_8203417f995bc9ca"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13947)

  Retrieve the undecoded input buffer.

  **Result:** The input that was given to QCBORDecode_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Call shape [`QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13947):**

  ```lm2
  document.binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
  ```

  **Implementation in header:** [qcbor_decode.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1650) · [LMX adapter: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13939)

  Source: [qcbor_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1260) · [LMX adapter: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13939) · [qcbor_decode.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1270) · [LMX adapter: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13939)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76ff5b7be265bff9).

  <a id="reading-method-capi_76ff5b7be265bff9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14016)

  Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.

  **Call shape [`QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14016):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Rewind(input_pCtx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3263)

  Source: [qcbor_decode.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3259) · [qcbor_spiffy_decode.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=en#line-942) · [LMX adapter: document.lm2:13965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13965)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ccbcbd1666b2789f).

  <a id="reading-method-capi_ccbcbd1666b2789f"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9103)

  Manually set error condition, or set user-defined error.

  **Call shape [`QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9103):**

  ```lm2
  document.binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  QCBOR_ERR_LAST_USER_DEFINED, but it is OK to set QCBOR-defined
  error codes too.

  </details>

  **Implementation in header:** [qcbor_decode.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1693) · [LMX adapter: document.lm2:9091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9091)

  Source: [qcbor_decode.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1350) · [LMX adapter: document.lm2:9091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9091) · [qcbor_decode.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1371) · [LMX adapter: document.lm2:9091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9091)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d11ccf369440d35e).

  <a id="reading-method-capi_d11ccf369440d35e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9199)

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

  **Call shape [`QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9199):**

  ```lm2
  document.binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3105)

  Source: [qcbor_decode.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-3101) · [qcbor_decode.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-707) · [LMX adapter: document.lm2:9172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9172)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d264ed79f438c7c1).

  <a id="reading-method-capi_d264ed79f438c7c1"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9126)

  Sets up a custom string allocator for indefinite-length strings

  **Call shape [`QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9126):**

  ```lm2
  document.binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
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

  Source: [qcbor_decode.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-676) · [qcbor_decode.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-759) · [LMX adapter: document.lm2:9108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9108)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_825025ca7b5c0f11).

  <a id="reading-method-capi_825025ca7b5c0f11"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13961)

  Get the current traversal cursort offset in the input CBOR.

  **Result:** The traversal cursor offset or `UINT32_MAX.`

  The position returned is always the start of the next item that
  would be next decoded with QCBORDecode_VGetNext(). The cursor
  returned may be at the end of the input in which case the next call
  to QCBORDecode_VGetNext() will result in the @ref
  QCBOR_ERR_NO_MORE_ITEMS. See also QCBORDecode_AtEnd().

  If the decoder is in error state from previous decoding,

  **Call shape [`QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13961):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Tell(input_pCtx)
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

  **Implementation in header:** [qcbor_decode.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1639) · [LMX adapter: document.lm2:13951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13951)

  Source: [qcbor_decode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1067) · [LMX adapter: document.lm2:13951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13951) · [qcbor_decode.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1110) · [LMX adapter: document.lm2:13951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13951)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_41e3bf8a693424ba).

  <a id="reading-method-capi_41e3bf8a693424ba"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14265)

  Gets the input buffer length.

  **Result:** The length of the input buffer.

  This returns the length of the input buffer set by
  UsefulInputBuf_Init() or UsefulInputBuf_SetBufferLength().

  **Call shape [`UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14265):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
  ```

  <a id="worked-capi_1c6121a2b0dd5203"></a>
  **LMX example · `UsefulInputBuf_GetBufferLength`**

  Compare the result of `UsefulInputBuf_GetBufferLength` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [UsefulBuf.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2303) · [LMX adapter: document.lm2:14250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

  Source: [UsefulBuf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1729) · [LMX adapter: document.lm2:14250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250) · [UsefulBuf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1739) · [LMX adapter: document.lm2:14250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14250)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1c6121a2b0dd5203).

  <a id="reading-method-capi_1c6121a2b0dd5203"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14246)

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

  **Call shape [`UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14246):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if the error state has been entered. (The others can't stand
  in because they don't return a clearly distinct error value.)

  </details>

  **Implementation in header:** [UsefulBuf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2544) · [LMX adapter: document.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14232)

  Source: [UsefulBuf.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1697) · [LMX adapter: document.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14232) · [UsefulBuf.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1726) · [LMX adapter: document.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14232)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_2d0dbd661db758ed).

  <a id="reading-method-capi_2d0dbd661db758ed"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13479)

  Get `UsefulBuf` out of the input buffer.

  **Result:** A `UsefulBufC` with ptr and length of bytes consumed.

  This consumes `uNum` bytes from the input buffer and returns the
  pointer and length for them as a `UsefulBufC`. The length
  returned will always be `uNum.` The position cursor is advanced by

  **Call shape [`UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13479):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uNum bytes.

  If there are not `uNum` bytes in the input buffer, @ref
  NULLUsefulBufC will be returned and the error state is entered.

  </details>

  **Implementation in header:** [UsefulBuf.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2363) · [LMX adapter: document.lm2:13468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13468)

  Source: [UsefulBuf.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1579) · [LMX adapter: document.lm2:13468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13468) · [UsefulBuf.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1595) · [LMX adapter: document.lm2:13468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13468)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6e946bb768439007).

  <a id="reading-method-capi_6e946bb768439007"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14204)

  Retrieve the undecoded input buffer.

  **Result:** The input that was given to UsefulInputBuf_Init().

  A simple convenience method, should it be useful to get the original input back.

  **Call shape [`UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14204):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2555) · [LMX adapter: document.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14196)

  Source: [UsefulBuf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1767) · [LMX adapter: document.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14196) · [UsefulBuf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1776) · [LMX adapter: document.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14196)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_eaf8b62e34182793).

  <a id="reading-method-capi_eaf8b62e34182793"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14404)

  Returns position of end of data in the `UsefulOutBuf`.

  **Result:** position of end of data.

  On a freshly initialized `UsefulOutBuf` with no data added, this
  will return 0. After 10 bytes have been added, it will return 10
  and so on.

  Generally, there is no need to call this for most uses of @ref
  UsefulOutBuf.

  **Call shape [`UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14404):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1985) · [LMX adapter: document.lm2:14395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395)

  Source: [UsefulBuf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-925) · [LMX adapter: document.lm2:14395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395) · [UsefulBuf.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-939) · [LMX adapter: document.lm2:14395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14395)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3013db0c49bfb591).

  <a id="reading-method-capi_3013db0c49bfb591"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14383)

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

  **Call shape [`UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14383):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2242) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

  Source: [UsefulBuf.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1251) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365) · [UsefulBuf.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1269) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14365)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3e8da9021385465d).

  <a id="reading-method-capi_3e8da9021385465d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14342)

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

  **Call shape [`UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14342):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2266) · [LMX adapter: document.lm2:14329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329)

  Source: [UsefulBuf.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1314) · [LMX adapter: document.lm2:14329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329) · [UsefulBuf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1340) · [LMX adapter: document.lm2:14329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14329)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_10d674f84e16eeaa).

  <a id="reading-method-capi_10d674f84e16eeaa"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L584)

  Decode a string to plain text

  **Result:** the length of the plain text string

  **Call shape [`apr_base64_decode`](../../docs/core_catalog/bindings/document.lm2#L584):**

  ```lm2
  document.binary\apr_util\base64_decode(input_plain_dst input_coded_src)
  ```

  **C implementation:** [apr_base64.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-145)

  Source: [apr_base64.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-91) · [LMX adapter: document.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-575) · [apr_base64.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-97) · [LMX adapter: document.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-575)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a9549b41b334e9a4).

  <a id="reading-method-capi_a9549b41b334e9a4"></a>

  [Explore: How binary data travels through a text-only channel](../read.html?doc=html/reading/base64.en.md&lang=en)

- [`document.binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L558)

  Determine the maximum buffer length required to decode the plain text string given the encoded string.

  **Result:** the maximum required buffer length for the plain text string

  **Call shape [`apr_base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L558):**

  ```lm2
  document.binary\apr_util\base64_decode_len(input_coded_src)
  ```

  **C implementation:** [apr_base64.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-132)

  Source: [apr_base64.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-83) · [LMX adapter: document.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-551) · [apr_base64.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-89) · [LMX adapter: document.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_00006c3595fd9839).

  <a id="reading-method-capi_00006c3595fd9839"></a>

  [Explore: How binary data travels through a text-only channel](../read.html?doc=html/reading/base64.en.md&lang=en)

- [`document.binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16135)

  **Call shape [`cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16135):**

  ```lm2
  document.binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
  ```

  **C implementation:** [cborparser.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-348)

  Source: [cbor.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-356) · [LMX adapter: document.lm2:16122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16122)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f644a2459f438ebc).

  <a id="reading-method-capi_f644a2459f438ebc"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16043)

  **Call shape [`cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16043):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_array_length(input_value input_length)
  ```

  **Implementation in header:** [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  Source: [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f3637be11f866796).

  <a id="reading-method-capi_f3637be11f866796"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16049)

  **Call shape [`cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16049):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_map_length(input_value input_length)
  ```

  **Implementation in header:** [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  Source: [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8136ee58bd80c5ba).

  <a id="reading-method-capi_8136ee58bd80c5ba"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16253)

  **Call shape [`cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16253):**

  ```lm2
  document.binary\tinycbor\cbor_value_get_type(input_value)
  ```

  **Implementation in header:** [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16248)

  Source: [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16248)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5c03f8959c5fb01).

  <a id="reading-method-capi_e5c03f8959c5fb01"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1413)

  Reads a signed integer that fits inside a signed char

  **Call shape [`cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1413):**

  ```lm2
  document.binary\cmp\cmp_read_char(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1862)

  Source: [cmp.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-246) · [LMX adapter: document.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1403) · [cmp.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-247) · [LMX adapter: document.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_10dc3be6cc15a17a).

  <a id="reading-method-capi_10dc3be6cc15a17a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1385)

  Reads a signed integer that fits inside a signed long

  **Call shape [`cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1385):**

  ```lm2
  document.binary\cmp\cmp_read_long(input_ctx input_d)
  ```

  **C implementation:** [cmp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1958)

  Source: [cmp.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-255) · [LMX adapter: document.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1366) · [cmp.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-256) · [LMX adapter: document.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1366)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_66826444ede93677).

  <a id="reading-method-capi_66826444ede93677"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1421)

  **Call shape [`cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1421):**

  ```lm2
  document.binary\cmp\cmp_read_nfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1770)

  Source: [cmp.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-468) · [LMX adapter: document.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8f813f73ae5de48f).

  <a id="reading-method-capi_8f813f73ae5de48f"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1187)

  Reads an object from the backend

  **Call shape [`cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1187):**

  ```lm2
  document.binary\cmp\cmp_read_object(input_ctx input_obj)
  ```

  **C implementation:** [cmp.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2701)

  Source: [cmp.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-323) · [LMX adapter: document.lm2:1178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1178) · [cmp.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-324) · [LMX adapter: document.lm2:1178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1178)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a9b0ed096c10b257).

  <a id="reading-method-capi_a9b0ed096c10b257"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1805)

  **Call shape [`cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1805):**

  ```lm2
  document.binary\cmp\cmp_read_pfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1755)

  Source: [cmp.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-467) · [LMX adapter: document.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cec189b9f883e14b).

  <a id="reading-method-capi_cec189b9f883e14b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1437)

  **Call shape [`cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1437):**

  ```lm2
  document.binary\cmp\cmp_read_sfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1785)

  Source: [cmp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-470) · [LMX adapter: document.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9f5da3766fb9eceb).

  <a id="reading-method-capi_9f5da3766fb9eceb"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1338)

  Reads a signed integer that fits inside a signed short

  **Call shape [`cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1338):**

  ```lm2
  document.binary\cmp\cmp_read_short(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1888)

  Source: [cmp.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-249) · [LMX adapter: document.lm2:1320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1320) · [cmp.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-250) · [LMX adapter: document.lm2:1320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1320)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d523b9e2044b9340).

  <a id="reading-method-capi_d523b9e2044b9340"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1822)

  Reads an unsigned integer that fits inside an unsigned char

  **Call shape [`cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1822):**

  ```lm2
  document.binary\cmp\cmp_read_uchar(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2070)

  Source: [cmp.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-261) · [LMX adapter: document.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1796) · [cmp.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-262) · [LMX adapter: document.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92e1efb8f0fc47e9).

  <a id="reading-method-capi_92e1efb8f0fc47e9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1830)

  **Call shape [`cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1830):**

  ```lm2
  document.binary\cmp\cmp_read_ufix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2006)

  Source: [cmp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-476) · [LMX adapter: document.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c857101430b93cef).

  <a id="reading-method-capi_c857101430b93cef"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1777)

  Reads an unsigned integer that fits inside an unsigned long

  **Call shape [`cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1777):**

  ```lm2
  document.binary\cmp\cmp_read_ulong(input_ctx input_u)
  ```

  **C implementation:** [cmp.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2175)

  Source: [cmp.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-270) · [LMX adapter: document.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1758) · [cmp.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-271) · [LMX adapter: document.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1758)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ce937626b4f2408a).

  <a id="reading-method-capi_ce937626b4f2408a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1680)

  Reads an unsigned integer that fits inside an unsigned short

  **Call shape [`cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1680):**

  ```lm2
  document.binary\cmp\cmp_read_ushort(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2096)

  Source: [cmp.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-264) · [LMX adapter: document.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1662) · [cmp.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-265) · [LMX adapter: document.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1662)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3565f87b8344c943).

  <a id="reading-method-capi_3565f87b8344c943"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6427)

  Reads and discards the next object. This will read and discard all contained data as well if it is a compound type.

  **Call shape [`mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6427):**

  ```lm2
  document.binary\mpack\mpack_discard(input_reader)
  ```

  **C implementation:** [mpack-reader.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-991)

  Source: [mpack-reader.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-813) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-reader.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-817) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_46747a9af8028c51).

  <a id="reading-method-capi_46747a9af8028c51"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6433)

  Finishes reading an array.

  **Call shape [`mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6433):**

  ```lm2
  document.binary\mpack\mpack_done_array(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will track reads to ensure that the correct number of elements are read.

  </details>

  **Implementation in header:** [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  Source: [mpack-reader.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-756) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b5547c56cca24bd5).

  <a id="reading-method-capi_b5547c56cca24bd5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6451)

  mpack_done_map(mpack_reader_t* reader)

  **Call shape [`mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6451):**

  ```lm2
  document.binary\mpack\mpack_done_map(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finishes reading a map.

  This will track reads to ensure that the correct number of elements are read.

  </details>

  **Implementation in header:** [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  Source: [mpack-reader.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-765) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_aa81a29cab74ad25).

  <a id="reading-method-capi_aa81a29cab74ad25"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4058)

  Finishes reading the given type.

  **Call shape [`mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4058):**

  ```lm2
  document.binary\mpack\mpack_done_type(input_reader input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will track reads to ensure that the correct number of elements
  or bytes are read.

  </details>

  **C implementation:** [mpack-reader.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1082)

  **Implementation in header:** [mpack-reader.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-750) · [LMX adapter: document.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4051)

  Source: [mpack-reader.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-742) · [LMX adapter: document.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4051) · [mpack-reader.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-748) · [LMX adapter: document.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4051)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_90826e0023519bcc).

  <a id="reading-method-capi_90826e0023519bcc"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3725)

  Expects a string matching one of the strings in the given array, returning its array index.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
  ```

  **Call shape [`mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3725):**

  ```lm2
  document.binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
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

  Source: [mpack-expect.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1349) · [LMX adapter: document.lm2:3714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3714) · [mpack-expect.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1381) · [LMX adapter: document.lm2:3714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3714)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7aff0bee924c185).

  <a id="reading-method-capi_a7aff0bee924c185"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3735)

  Expects a string matching one of the strings in the given array returning its array index, or `count` if no strings match.

  **Result:** The index of the matched string, or `count` if it does not
  match or an error occurs

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
  ```

  **Call shape [`mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3735):**

  ```lm2
  document.binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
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

  Source: [mpack-expect.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1383) · [LMX adapter: document.lm2:3714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3714) · [mpack-expect.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1416) · [LMX adapter: document.lm2:3714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3714)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d666452d7ad60b87).

  <a id="reading-method-capi_d666452d7ad60b87"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6463)

  Reads a boolean, raising `mpack_error_type` if its value is not `false.`

  **Call shape [`mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6463):**

  ```lm2
  document.binary\mpack\mpack_expect_false(input_reader)
  ```

  **C implementation:** [mpack-expect.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-339)

  Source: [mpack-expect.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-592) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421) · [mpack-expect.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-595) · [LMX adapter: document.lm2:6421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1463c23e7fbfb69b).

  <a id="reading-method-capi_1463c23e7fbfb69b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6222)

  Reads a 16-bit signed integer.

  **Call shape [`mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6222):**

  ```lm2
  document.binary\mpack\mpack_expect_i16(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-140)

  Source: [mpack-expect.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-119) · [LMX adapter: document.lm2:6216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6216) · [mpack-expect.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-127) · [LMX adapter: document.lm2:6216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6216)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a3a6feee3452cf2c).

  <a id="reading-method-capi_a3a6feee3452cf2c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3833)

  Reads a 16-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3833):**

  ```lm2
  document.binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3825)

  Source: [mpack-expect.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-409) · [LMX adapter: document.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3825) · [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3825)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_87e689fb634e9887).

  <a id="reading-method-capi_87e689fb634e9887"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3847)

  Reads a 16-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3847):**

  ```lm2
  document.binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-292)

  Source: [mpack-expect.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-350) · [LMX adapter: document.lm2:3838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3838) · [mpack-expect.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-358) · [LMX adapter: document.lm2:3838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3838)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6047ed46ee3f45d2).

  <a id="reading-method-capi_6047ed46ee3f45d2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6232)

  Reads a 32-bit signed integer.

  **Call shape [`mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6232):**

  ```lm2
  document.binary\mpack\mpack_expect_i32(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-153)

  Source: [mpack-expect.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-129) · [LMX adapter: document.lm2:6226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6226) · [mpack-expect.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-137) · [LMX adapter: document.lm2:6226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6226)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bb4ab89d1895a207).

  <a id="reading-method-capi_bb4ab89d1895a207"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3860)

  Reads a 32-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3860):**

  ```lm2
  document.binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3852)

  Source: [mpack-expect.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-422) · [LMX adapter: document.lm2:3852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3852) · [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3852)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9d4a18b8308423c7).

  <a id="reading-method-capi_9d4a18b8308423c7"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3874)

  Reads a 32-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3874):**

  ```lm2
  document.binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-293)

  Source: [mpack-expect.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-360) · [LMX adapter: document.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3865) · [mpack-expect.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-368) · [LMX adapter: document.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3865)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_667c1e9bbb335a78).

  <a id="reading-method-capi_667c1e9bbb335a78"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6242)

  Reads a 64-bit signed integer.

  **Call shape [`mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6242):**

  ```lm2
  document.binary\mpack\mpack_expect_i64(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-166)

  Source: [mpack-expect.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-139) · [LMX adapter: document.lm2:6236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6236) · [mpack-expect.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-147) · [LMX adapter: document.lm2:6236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20876c501cd88a1d).

  <a id="reading-method-capi_20876c501cd88a1d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3887)

  Reads a 64-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3887):**

  ```lm2
  document.binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3879)

  Source: [mpack-expect.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-435) · [LMX adapter: document.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3879) · [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3879)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1570642d089f3d89).

  <a id="reading-method-capi_1570642d089f3d89"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3912)

  Reads a 64-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3912):**

  ```lm2
  document.binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-294)

  Source: [mpack-expect.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-370) · [LMX adapter: document.lm2:3903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3903) · [mpack-expect.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-378) · [LMX adapter: document.lm2:3903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3903)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb257899bf67ab6f).

  <a id="reading-method-capi_cb257899bf67ab6f"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6258)

  Reads an 8-bit signed integer.

  **Call shape [`mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6258):**

  ```lm2
  document.binary\mpack\mpack_expect_i8(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit signed int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-127)

  Source: [mpack-expect.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-109) · [LMX adapter: document.lm2:6252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6252) · [mpack-expect.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-117) · [LMX adapter: document.lm2:6252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6252)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_506a0204980a8777).

  <a id="reading-method-capi_506a0204980a8777"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3925)

  Reads an 8-bit signed integer, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3925):**

  ```lm2
  document.binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3917)

  Source: [mpack-expect.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-396) · [LMX adapter: document.lm2:3917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3917) · [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3917)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_314b963af18503c1).

  <a id="reading-method-capi_314b963af18503c1"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3939)

  Reads an 8-bit signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3939):**

  ```lm2
  document.binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit signed int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-291)

  Source: [mpack-expect.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-340) · [LMX adapter: document.lm2:3930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3930) · [mpack-expect.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-348) · [LMX adapter: document.lm2:3930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3930)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5a3e8af6a0752132).

  <a id="reading-method-capi_5a3e8af6a0752132"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13912)

  Check that a decode completed successfully.

  **Result:** The internal tracked decode error or `QCBOR_SUCCESS`.

  Please see `Decode`-Errors-Overview "Decode Errors Overview".

  This should always be called at the end of a decode to determine if
  it completed successfully.  For some protocols, checking the return
  value here may be the only error check necessary.

  This returns the internal tracked error if the decoder is in the
  error state, the same one returned by QCBORDecode_GetError().  This
  performs final checks at the end of the decode, and may also return

  **Call shape [`QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13912):**

  ```lm2
  document.binary\qcbor\QCBORDecode_Finish(input_pCtx)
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

  Source: [qcbor_decode.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2881) · [qcbor_decode.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1189) · [LMX adapter: document.lm2:13892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13892)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c46dc32f0a97fc64).

  <a id="reading-method-capi_c46dc32f0a97fc64"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10620)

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

  **Call shape [`QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10620):**

  ```lm2
  document.binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function, see header qcbor/qcbor_decode.h file

  </details>

  **C implementation:** [qcbor_decode.c:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2853)

  Source: [qcbor_decode.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=en#line-2849) · [qcbor_decode.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=en#line-1231) · [LMX adapter: document.lm2:10604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-10604)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d951d800ddd3c79e).

  <a id="reading-method-capi_d951d800ddd3c79e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
