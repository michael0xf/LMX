# Byte buffers

Byte buffers — the MPack and QCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2753) | MessagePack readers, writers, tags and trees. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8525) | CBOR encoding and decoding with semantic tags. |

<a id="purpose-buffers"></a>
## Byte buffers

A buffer is described by an address and length; a slice changes the available range. UsefulBuf operations copy and compare bytes, while numeric load/store helpers account for format byte order.

### Ranges, slices and copying

| Arguments | Meaning and use |
| --- | --- |
| `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `UB`, `Dest`, `UBC`, `Src`, `UB1`, `UB2`, `pDest`, `ptr` | A UsefulBuf range contains an address and length. Dest is the copy destination and Src the source; UB1/UB2 are compared as byte ranges. |
| `uOffset`, `uAmount` | A byte offset, slice length or new buffer length. Realloc variants take the old allocation, used length and required capacity. |
| `BytesToSearch`, `BytesToFind`, `szString`, `value`, `d`, `f`, `u32`, `u64` | A searched/search range, string or scalar to convert between a number and its bit representation. |

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8797)

  Deprecated function; use UsefulBuf_Unconst() instead

  **Call shape [`UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8797):**

  ```lm2
  document\binary\qcbor\UsefulBufC_Unconst(input_UBC)
  ```

  **Implementation in header:** [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791)

  Source: [UsefulBuf.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-696) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791) · [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfdf32dc9e30824c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:697 (qcbor: UsefulBufC_Unconst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791)

- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8845)

  Copy a `double` to a `uint64_t.`

  **Result:** A `uint64_t` with the double bits.

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8845):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
  ```

  **Implementation in header:** [UsefulBuf.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1953) · [LMX adapter: document.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8837)

  Source: [UsefulBuf.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-728) · [LMX adapter: document.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8837) · [UsefulBuf.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-739) · [LMX adapter: document.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8837)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b715c57f13a7bf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:739 (qcbor: UsefulBufUtil_CopyDoubleToUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-739) · [LMX adapter: document.lm2:8837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8837)

- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8858)

  Copy a `float` to a `uint32_t.`

  **Result:** A `uint32_t` with the float bits.

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8858):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
  ```

  **Implementation in header:** [UsefulBuf.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1946) · [LMX adapter: document.lm2:8850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8850)

  Source: [UsefulBuf.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-714) · [LMX adapter: document.lm2:8850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8850) · [UsefulBuf.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-725) · [LMX adapter: document.lm2:8850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8850)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e16f6e2fe5fb164a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:725 (qcbor: UsefulBufUtil_CopyFloatToUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-725) · [LMX adapter: document.lm2:8850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8850)

- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14482)

  Copy a `uint32_t` to a `float.`

  **Result:** The value as a `float.`

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14482):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
  ```

  **Implementation in header:** [UsefulBuf.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1967) · [LMX adapter: document.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14474)

  Source: [UsefulBuf.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-742) · [LMX adapter: document.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14474) · [UsefulBuf.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-753) · [LMX adapter: document.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14474)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea9a170f317f4156).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:753 (qcbor: UsefulBufUtil_CopyUint32ToFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-753) · [LMX adapter: document.lm2:14474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14474)

- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14495)

  Copy a `uint64_t` to a `double.`

  **Result:** The value as a `double.`

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14495):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
  ```

  **Implementation in header:** [UsefulBuf.h:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1960) · [LMX adapter: document.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14487)

  Source: [UsefulBuf.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-756) · [LMX adapter: document.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14487) · [UsefulBuf.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-767) · [LMX adapter: document.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14487)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd6d3460d6c03efb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:767 (qcbor: UsefulBufUtil_CopyUint64ToDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-767) · [LMX adapter: document.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14487)

- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8787)

  Compare one `UsefulBufC` to another.

  **Result:** 0, positive or negative value.

  Returns a negative value if `UB1` if is less than `UB2.` `UB1` is
  less than `UB2` if it is shorter or the first byte that is not the
  same is less.

  Returns 0 if the inputs are the same.

  Returns a positive value if `UB2` is less than `UB1.`

  All that is of significance is that the result is positive, negative
  or 0. (This doesn't return the difference between the first
  non-matching byte like `memcmp`() ).

  **Call shape [`UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8787):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  </details>

  **C implementation:** [UsefulBuf.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-95)

  Source: [UsefulBuf.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-92) · [UsefulBuf.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-606) · [LMX adapter: document.lm2:8774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8774)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2ae643063f79042).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:626 (qcbor: UsefulBuf_Compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-626) · [LMX adapter: document.lm2:8774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8774)

- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8820)

  Convert a non-const `UsefulBuf` to a const `UsefulBufC`.

  **Result:** A `UsefulBufC` struct.

  **Call shape [`UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8820):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Const(input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1818) · [LMX adapter: document.lm2:8813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8813)

  Source: [UsefulBuf.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-405) · [LMX adapter: document.lm2:8813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8813) · [UsefulBuf.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-412) · [LMX adapter: document.lm2:8813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8813)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9bccb28bb47a3268).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:412 (qcbor: UsefulBuf_Const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-412) · [LMX adapter: document.lm2:8813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8813)

- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8925)

  Copy one `UsefulBuf` into another.

  **Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
  on failure.

  This fails if `Src.len` is greater than `Dest.len.`

  Note that like `memcpy`(), the pointers are not checked and this
  will crash rather than return `NULLUsefulBufC` if they are @c
  NULL or invalid.

  The results are undefined if `Dest` and `Src` overlap.

  **Call shape [`UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8925):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
  ```

  **Implementation in header:** [UsefulBuf.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1851) · [LMX adapter: document.lm2:8914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8914)

  Source: [UsefulBuf.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-526) · [LMX adapter: document.lm2:8914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8914) · [UsefulBuf.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-543) · [LMX adapter: document.lm2:8914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8914)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c8e093749f219639).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:543 (qcbor: UsefulBuf_Copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-543) · [LMX adapter: document.lm2:8914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8914)

- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8963)

  Copy one `UsefulBuf` into another at an offset.

  **Result:** Pointer and length of the copy or `NULLUsefulBufC`.

  This fails and returns `NULLUsefulBufC` if `offset` is beyond the
  size of `Dest.`

  This fails and returns `NULLUsefulBufC` if the `Src` length
  plus `uOffset` is greater than the length of `Dest.`

  The results are undefined if `Dest` and `Src` overlap.

  This assumes that there is valid data in `Dest` up to @c
  uOffset. The `UsefulBufC` returned starts at the beginning of @c
  Dest and goes to `Src.len` @c + `uOffset.`

  **Call shape [`UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8963):**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  </details>

  **C implementation:** [UsefulBuf.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-76)

  Source: [UsefulBuf.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-73) · [UsefulBuf.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-502) · [LMX adapter: document.lm2:8948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8948)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3352a2a4d7e95321).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:523 (qcbor: UsefulBuf_CopyOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-523) · [LMX adapter: document.lm2:8948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8948)

- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8943)

  Copy a pointer into a `UsefulBuf`.

  **Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
  on failure.

  This fails and returns `NULLUsefulBufC` if `uLen` is greater
  than `pDest`->len.

  Note that like `memcpy`(), the pointers are not checked and this
  will crash, rather than return 1 if they are `NULL` or invalid.

  **Call shape [`UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8943):**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
  ```

  **Implementation in header:** [UsefulBuf.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1869) · [LMX adapter: document.lm2:8930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8930)

  Source: [UsefulBuf.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-558) · [LMX adapter: document.lm2:8930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8930) · [UsefulBuf.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-574) · [LMX adapter: document.lm2:8930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8930)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1f9d7b8469ffcbd8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:574 (qcbor: UsefulBuf_CopyPtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-574) · [LMX adapter: document.lm2:8930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8930)

- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8695)

  Find one `UsefulBufC` in another.

  **Result:** Position of found bytes or `SIZE_MAX` if not found.

  **Call shape [`UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8695):**

  ```lm2
  document\binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
  ```

  <a id="worked-capi_23e430ef57d7f276"></a>
  **LMX example · `UsefulBuf_FindBytes`**

  Compare the result of `UsefulBuf_FindBytes` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := document\binary\qcbor\UsefulBuf_FindBytes(BytesToSearch BytesToFind)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  </details>

  **C implementation:** [UsefulBuf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-137)

  Source: [UsefulBuf.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-134) · [UsefulBuf.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-650) · [LMX adapter: document.lm2:8686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8686)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_23e430ef57d7f276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:658 (qcbor: UsefulBuf_FindBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-658) · [LMX adapter: document.lm2:8686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8686)

- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8832)

  Convert a NULL-terminated string to a `UsefulBufC`.

  **Result:** A `UsefulBufC` struct.

  **Call shape [`UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8832):**

  ```lm2
  document\binary\qcbor\UsefulBuf_FromSZ(input_szString)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UsefulBufC.ptr points to the string so its lifetime must be
  maintained.

  The terminating \0 (NULL) is NOT included in the length.

  </details>

  **Implementation in header:** [UsefulBuf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1842) · [LMX adapter: document.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8825)

  Source: [UsefulBuf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-487) · [LMX adapter: document.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8825) · [UsefulBuf.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-499) · [LMX adapter: document.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8825)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b643648dbec04c9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:499 (qcbor: UsefulBuf_FromSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-499) · [LMX adapter: document.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8825)

- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8886)

  Returns a truncation of a `UsefulBufC`.

  **Result:** A `UsefulBufC` that is the head of UB.

  **Call shape [`UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8886):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
  ```

  **Implementation in header:** [UsefulBuf.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1878) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877)

  Source: [UsefulBuf.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-579) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877) · [UsefulBuf.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-587) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_92847b32252a79db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:587 (qcbor: UsefulBuf_Head)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-587) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877)

- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8909)

  Convert an offset to a pointer with bounds checking.

  **Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

  **Call shape [`UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8909):**

  ```lm2
  document\binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
  ```

  **Implementation in header:** [UsefulBuf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1933) · [LMX adapter: document.lm2:8900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8900)

  Source: [UsefulBuf.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-672) · [LMX adapter: document.lm2:8900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8900) · [UsefulBuf.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-680) · [LMX adapter: document.lm2:8900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8900)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76db48a509829d46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:680 (qcbor: UsefulBuf_OffsetToPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-680) · [LMX adapter: document.lm2:8900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8900)

- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8872)

  Convert a pointer to an offset with bounds checking.

  **Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

  **Call shape [`UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8872):**

  ```lm2
  document\binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
  ```

  **Implementation in header:** [UsefulBuf.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1910) · [LMX adapter: document.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8863)

  Source: [UsefulBuf.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-661) · [LMX adapter: document.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8863) · [UsefulBuf.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-669) · [LMX adapter: document.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8863)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_725fdb1a84fd8a09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:669 (qcbor: UsefulBuf_PointerToOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-669) · [LMX adapter: document.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8863)

- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8977)

  Set all bytes in a `UsefulBuf` to a value, for example to 0.

  **Call shape [`UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8977):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Set(input_pDest input_value)
  ```

  **Implementation in header:** [UsefulBuf.h:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1857) · [LMX adapter: document.lm2:8968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8968)

  Source: [UsefulBuf.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-546) · [LMX adapter: document.lm2:8968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8968) · [UsefulBuf.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-555) · [LMX adapter: document.lm2:8968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8968)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4e760c14a9b7c179).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:555 (qcbor: UsefulBuf_Set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-555) · [LMX adapter: document.lm2:8968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8968)

- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8896)

  Returns bytes from the end of a `UsefulBufC`.

  **Result:** A `UsefulBufC` that is the tail of `UB` or `NULLUsefulBufC`
  if `uAmount` is greater than the length of the `UsefulBufC`.

  If `UB.ptr` is `NULL`, but `UB.len` is not zero, then the result will
  be a `UsefulBufC` with a `NULL` `ptr` and `len` with the length
  of the tail.

  **Call shape [`UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8896):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
  ```

  **Implementation in header:** [UsefulBuf.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1892) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877)

  Source: [UsefulBuf.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-590) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877) · [UsefulBuf.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-603) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd2e1d39eaa3fdf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:603 (qcbor: UsefulBuf_Tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-603) · [LMX adapter: document.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8877)

- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8808)

  Convert a const `UsefulBufC` to a non-const `UsefulBuf`.

  **Result:** A non-const `UsefulBuf` struct.

  Use of this is not necessary for the intended use mode of @ref
  UsefulBufC and `UsefulBuf`.  In that mode, the `UsefulBuf` is
  created to describe a buffer that has not had any data put in
  it. Then the data is put in it.  Then a `UsefulBufC` is create
  to describe the part with the data in it. This goes from non-const
  to const, so this function is not needed.

  If the -Wcast-qual warning is enabled, this function can be used to
  avoid that warning.

  **Call shape [`UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8808):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Unconst(input_UBC)
  ```

  **Implementation in header:** [UsefulBuf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1827) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791)

  Source: [UsefulBuf.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-415) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791) · [UsefulBuf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-432) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_69cbcf69bbae1829).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:432 (qcbor: UsefulBuf_Unconst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-432) · [LMX adapter: document.lm2:8791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8791)

- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13579)

  Copies the valid data into a supplied buffer

  **Result:** Pointer and length of copied data or `NULLUsefulBufC`
  if it will not fit in the `Dest` buffer or the error
  state was entered.

  This is the same as UsefulOutBuf_OutUBuf() except it copies the
  data to `Dest.`

  **Call shape [`UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13579):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  Copy out the data accumulated in to the output buffer.

  </details>

  **C implementation:** [UsefulBuf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-407)

  Source: [UsefulBuf.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-402) · [UsefulBuf.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1379) · [LMX adapter: document.lm2:13569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13569)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9d6ac398d215cb9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1392 (qcbor: UsefulOutBuf_CopyOut)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1392) · [LMX adapter: document.lm2:13569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13569)

### Memory and support buffers

| Arguments | Meaning and use |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `uLen`, `UB`, `Storage` | A UsefulBuf range contains an address and length. Dest is the copy destination and Src the source; UB1/UB2 are compared as byte ranges. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | A byte offset, slice length or new buffer length. Realloc variants take the old allocation, used length and required capacity. |
| `s1`, `s2` | A searched/search range, string or scalar to convert between a number and its bit representation. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track records unfinished MessagePack containers; type/count describes expected content, and cancel selects cancellation on completion. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13492)

  Check if there are unconsumed bytes.

  **Result:** 1 if `uLen` bytes are available after the cursor, and 0 if not.

  **Call shape [`UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13492):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
  ```

  **Implementation in header:** [UsefulBuf.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2345) · [LMX adapter: document.lm2:13483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483)

  Source: [UsefulBuf.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1527) · [LMX adapter: document.lm2:13483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483) · [UsefulBuf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1535) · [LMX adapter: document.lm2:13483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8aa3c2ed845bd439).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1535 (qcbor: UsefulInputBuf_BytesAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1535) · [LMX adapter: document.lm2:13483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13483)

- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14303)

  Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.

  **Result:** Number of bytes unconsumed or 0 on error.

  Returns 0 if the cursor is invalid or corruption of the

  **Call shape [`UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14303):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
  ```

  <a id="worked-capi_1ff3f3cbafe681ee"></a>
  **LMX example · `UsefulInputBuf_BytesUnconsumed`**

  Compare the result of `UsefulInputBuf_BytesUnconsumed` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  UsefulInputBuf structure is detected.

  </details>

  **Implementation in header:** [UsefulBuf.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2319) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296)

  Source: [UsefulBuf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1513) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296) · [UsefulBuf.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1524) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1ff3f3cbafe681ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1524 (qcbor: UsefulInputBuf_BytesUnconsumed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1524) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296)

- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13464)

  Initialize the `UsefulInputBuf` structure before use.

  **Call shape [`UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13464):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2289) · [LMX adapter: document.lm2:13457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13457)

  Source: [UsefulBuf.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1477) · [LMX adapter: document.lm2:13457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13457) · [UsefulBuf.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1483) · [LMX adapter: document.lm2:13457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13457)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_090b7ece90da8e86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1483 (qcbor: UsefulInputBuf_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1483) · [LMX adapter: document.lm2:13457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13457)

- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13551)

  Convert an offset to a pointer with bounds checking.

  **Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

  **Call shape [`UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13551):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
  ```

  **Implementation in header:** [UsefulBuf.h:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2357) · [LMX adapter: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13542)

  Source: [UsefulBuf.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1549) · [LMX adapter: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13542) · [UsefulBuf.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1557) · [LMX adapter: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13542)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_295e955ec2ea11c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1557 (qcbor: UsefulInputBuf_OffsetToPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1557) · [LMX adapter: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13542)

- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13478)

  Convert a pointer to an offset with bounds checking.

  **Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

  **Call shape [`UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13478):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
  ```

  **Implementation in header:** [UsefulBuf.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2351) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13469)

  Source: [UsefulBuf.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1538) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13469) · [UsefulBuf.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1546) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13469)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f66f3cde0c13c06d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1546 (qcbor: UsefulInputBuf_PointerToOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1546) · [LMX adapter: document.lm2:13469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13469)

- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13564)

  Sets the current position in input buffer.

  **Call shape [`UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13564):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
  ```

  **Implementation in header:** [UsefulBuf.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2309) · [LMX adapter: document.lm2:13555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13555)

  Source: [UsefulBuf.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1498) · [LMX adapter: document.lm2:13555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13555) · [UsefulBuf.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1510) · [LMX adapter: document.lm2:13555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13555)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7c0917e9544d7865).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1510 (qcbor: UsefulInputBuf_Seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1510) · [LMX adapter: document.lm2:13555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13555)

- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13508)

  Alters the input buffer length (use with caution).

  **Call shape [`UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13508):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UsefulInputBuf method that can violate the safety of input
  buffer parsing.

  </details>

  **Implementation in header:** [UsefulBuf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2550) · [LMX adapter: document.lm2:13496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13496)

  Source: [UsefulBuf.h:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1742) · [LMX adapter: document.lm2:13496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13496) · [UsefulBuf.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1764) · [LMX adapter: document.lm2:13496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13496)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_95c7ba6872b8f74d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1764 (qcbor: UsefulInputBuf_SetBufferLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1764) · [LMX adapter: document.lm2:13496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13496)

- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14318)

  Returns current position in input buffer.

  **Result:** Integer position of the cursor.

  The position that the next bytes will be returned from.

  **Call shape [`UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14318):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2297) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296)

  Source: [UsefulBuf.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1486) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296) · [UsefulBuf.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1495) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_417b88f3c419c22d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1495 (qcbor: UsefulInputBuf_Tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1495) · [LMX adapter: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14296)

- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13593)

  Initialize and supply the actual output buffer.

  **Call shape [`UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13593):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  Code Reviewers: THIS FUNCTION DOES POINTER MATH

  </details>

  **C implementation:** [UsefulBuf.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-162)

  Source: [UsefulBuf.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-157) · [UsefulBuf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-879) · [LMX adapter: document.lm2:13583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13583)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_06369861423ea7f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:895 (qcbor: UsefulOutBuf_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-895) · [LMX adapter: document.lm2:13583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13583)

- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14407)

  Returns the resulting valid data in a UsefulOutBuf

  **Result:** The valid data in `UsefulOutBuf` or

  **Call shape [`UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14407):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULLUsefulBufC if there was an error adding data.

  The storage for the returned data is the `Storage` parameter
  passed to UsefulOutBuf_Init(). See also UsefulOutBuf_CopyOut().

  This can be called anytime and many times to get intermediate
  results. It doesn't change the data or reset the current position,
  so further data can be added.

  Public function -- see UsefulBuf.h

  </details>

  **C implementation:** [UsefulBuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-387)

  Source: [UsefulBuf.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-384) · [UsefulBuf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1361) · [LMX adapter: document.lm2:14400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14400)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_810db30a2202313c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1376 (qcbor: UsefulOutBuf_OutUBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1376) · [LMX adapter: document.lm2:14400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14400)

- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14469)

  Reset a `UsefulOutBuf` for re use.

  **Call shape [`UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14469):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1978) · [LMX adapter: document.lm2:14462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14462)

  Source: [UsefulBuf.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-909) · [LMX adapter: document.lm2:14462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14462) · [UsefulBuf.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-922) · [LMX adapter: document.lm2:14462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14462)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd1f87281ac2aeb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:922 (qcbor: UsefulOutBuf_Reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-922) · [LMX adapter: document.lm2:14462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14462)

- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14396)

  Retrieve the storage buffer passed in to UsefulOutBuf_Init().

  **Result:** The output storage buffer passed to UsefulOutBuf_Init().

  This doesn't give any information about how much has been encoded
  or the error state. It just returns the exact `UsefulOutBuf` given
  to UsefulOutBuf_Init().

  **Call shape [`UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14396):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2281) · [LMX adapter: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14375)

  Source: [UsefulBuf.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1411) · [LMX adapter: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14375) · [UsefulBuf.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1422) · [LMX adapter: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14375)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a331a9f0c70b06c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1422 (qcbor: UsefulOutBuf_RetrieveOutputStorage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1422) · [LMX adapter: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14375)

- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14458)

  Returns number of bytes unused used in the output buffer.

  **Result:** Number of unused bytes or zero.

  Because of the error handling strategy and checks in
  UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
  this.

  **Call shape [`UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14458):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2248) · [LMX adapter: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441)

  Source: [UsefulBuf.h:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1272) · [LMX adapter: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441) · [UsefulBuf.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1283) · [LMX adapter: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6c47d7af4008f724).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1283 (qcbor: UsefulOutBuf_RoomLeft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1283) · [LMX adapter: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14441)

- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13663)

  Return a substring of the output data.

  **Call shape [`UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13663):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function -- see UsefulBuf.h

  Code Reviewers: THIS FUNCTION DOES POINTER MATH

  </details>

  **C implementation:** [UsefulBuf.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-422)

  Source: [UsefulBuf.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-417) · [UsefulBuf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1395) · [LMX adapter: document.lm2:13651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13651)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51f10a6b22e2793d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1406 (qcbor: UsefulOutBuf_SubString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1406) · [LMX adapter: document.lm2:13651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13651)

- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13781)

  Returns 1 if some number of bytes will fit in the `UsefulOutBuf`.

  **Result:** 1 if `uLen` bytes will fit, 0 if not.

  Because of the error handling strategy and checks in
  UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
  this.

  **Call shape [`UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13781):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
  ```

  **Implementation in header:** [UsefulBuf.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2254) · [LMX adapter: document.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13771)

  Source: [UsefulBuf.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1286) · [LMX adapter: document.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13771) · [UsefulBuf.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1298) · [LMX adapter: document.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13771)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_03a3139762255a69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1298 (qcbor: UsefulOutBuf_WillItFit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1298) · [LMX adapter: document.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13771)

- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3063)

  If we don't have these stdlib functions, we need to define them ourselves. Either way we give them a lowercase name to make the code a bit nicer.

  **Call shape [`mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3063):**

  ```lm2
  document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The below are adapted from the C wikibook:
  https://en.wikibooks.org/wiki/C_Programming/Strings

  </details>

  **C implementation:** [mpack-platform.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-143)

  Source: [mpack-platform.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-139) · [mpack-platform.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1744) · [LMX adapter: document.lm2:3052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3052)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f3c487420302135).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5732)

  **Call shape [`mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5732):**

  ```lm2
  document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
  ```

  **C implementation:** [mpack-platform.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-157)

  Source: [mpack-platform.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1756) · [LMX adapter: document.lm2:5723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5723)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c28efe8fadb386c2).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3508)

  **Call shape [`mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3508):**

  ```lm2
  document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
  ```

  **C implementation:** [mpack-platform.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-167)

  Source: [mpack-platform.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1762) · [LMX adapter: document.lm2:3499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3499)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2fcbb0bef9570f2f).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3522)

  **Call shape [`mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3522):**

  ```lm2
  document\binary\mpack\mpack_memset(input_s input_c input_n)
  ```

  **C implementation:** [mpack-platform.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-183)

  Source: [mpack-platform.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1768) · [LMX adapter: document.lm2:3513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3513)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_be280d428c24c804).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3536)

  **Call shape [`mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3536):**

  ```lm2
  document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
  ```

  **C implementation:** [mpack-platform.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-204)

  **Implementation in header:** [mpack-platform.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1817) · [LMX adapter: document.lm2:3527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3527)

  Source: [mpack-platform.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1822) · [LMX adapter: document.lm2:3527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3527)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_64891af5a8ecc44f).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2879)

  **Call shape [`mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2879):**

  ```lm2
  document\binary\mpack\mpack_strlen(input_s)
  ```

  **C implementation:** [mpack-platform.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-193)

  Source: [mpack-platform.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1774) · [LMX adapter: document.lm2:2874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2874)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7c2f294203b31359).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4927)

  **Call shape [`mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4927):**

  ```lm2
  document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
  ```

  **C implementation:** [mpack-common.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-528)

  Source: [mpack-common.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1146) · [LMX adapter: document.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d0cb2a3da6325197).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1146 (mpack: mpack_track_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1146) · [LMX adapter: document.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)

- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6834)

  **Call shape [`mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6834):**

  ```lm2
  document\binary\mpack\mpack_track_check_empty(input_track)
  ```

  **C implementation:** [mpack-common.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-581)

  Source: [mpack-common.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1148) · [LMX adapter: document.lm2:6829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ef1a84815bd8789d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1148 (mpack: mpack_track_check_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1148) · [LMX adapter: document.lm2:6829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4896)

  **Call shape [`mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4896):**

  ```lm2
  document\binary\mpack\mpack_track_destroy(input_track input_cancel)
  ```

  **C implementation:** [mpack-common.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-589)

  Source: [mpack-common.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1149) · [LMX adapter: document.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4888)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b59c1ad5c7ee956e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1149 (mpack: mpack_track_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1149) · [LMX adapter: document.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4888)

- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4907)

  **Call shape [`mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4907):**

  ```lm2
  document\binary\mpack\mpack_track_element(input_track input_read)
  ```

  **C implementation:** [mpack-common.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-508)

  Source: [mpack-common.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1144) · [LMX adapter: document.lm2:4900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4900)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6cbd3aa6c8fd97ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1144 (mpack: mpack_track_element)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1144) · [LMX adapter: document.lm2:4900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4900)

- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6839)

  **Call shape [`mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6839):**

  ```lm2
  document\binary\mpack\mpack_track_grow(input_track)
  ```

  **C implementation:** [mpack-common.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-376)

  Source: [mpack-common.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1139) · [LMX adapter: document.lm2:6829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_366c92f569ac4c7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1139 (mpack: mpack_track_grow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1139) · [LMX adapter: document.lm2:6829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6846)

  seems like a reasonable number. we grow by doubling, and it only needs to be as long as the maximum depth of the message.

  **Call shape [`mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6846):**

  ```lm2
  document\binary\mpack\mpack_track_init(input_track)
  ```

  **C implementation:** [mpack-common.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-367)

  Source: [mpack-common.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-362) · [mpack-common.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1138) · [LMX adapter: document.lm2:6829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_08a69a416692ac63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1138 (mpack: mpack_track_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1138) · [LMX adapter: document.lm2:6829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4856)

  **Call shape [`mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4856):**

  ```lm2
  document\binary\mpack\mpack_track_pop(input_track input_type)
  ```

  **C implementation:** [mpack-common.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-475)

  Source: [mpack-common.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1142) · [LMX adapter: document.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_459b045256e82eab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1142 (mpack: mpack_track_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1142) · [LMX adapter: document.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4862)

  **Call shape [`mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4862):**

  ```lm2
  document\binary\mpack\mpack_track_pop_builder(input_track input_type)
  ```

  **C implementation:** [mpack-common.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-479)

  Source: [mpack-common.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1143) · [LMX adapter: document.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6bccdaa52911a72f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1143 (mpack: mpack_track_pop_builder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1143) · [LMX adapter: document.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4883)

  **Call shape [`mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4883):**

  ```lm2
  document\binary\mpack\mpack_track_push(input_track input_type input_count)
  ```

  **C implementation:** [mpack-common.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-392)

  Source: [mpack-common.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1140) · [LMX adapter: document.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4874)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ad49a0c43b82f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1140 (mpack: mpack_track_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1140) · [LMX adapter: document.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4874)

- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4869)

  TODO dedupe this

  **Call shape [`mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4869):**

  ```lm2
  document\binary\mpack\mpack_track_push_builder(input_track input_type)
  ```

  **C implementation:** [mpack-common.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-413)

  Source: [mpack-common.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-412) · [mpack-common.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1141) · [LMX adapter: document.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d5d14000b42250bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1141 (mpack: mpack_track_push_builder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1141) · [LMX adapter: document.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4934)

  **Call shape [`mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4934):**

  ```lm2
  document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
  ```

  **C implementation:** [mpack-common.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-561)

  Source: [mpack-common.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1147) · [LMX adapter: document.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dae94e1509d9dc7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1147 (mpack: mpack_track_str_bytes_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1147) · [LMX adapter: document.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
