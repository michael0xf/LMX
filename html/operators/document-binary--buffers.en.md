# Byte buffers

Byte buffers — the MPack and QCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2566) | MessagePack readers, writers, tags and trees. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8297) | CBOR encoding and decoding with semantic tags. |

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

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8609)

  Deprecated function; use UsefulBuf_Unconst() instead

  **Call shape [`UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8609):**

  ```lm2
  document\binary\qcbor\UsefulBufC_Unconst(input_UBC)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-697)

  Source: [UsefulBuf.h:696](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L696) · [UsefulBuf.h:697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfdf32dc9e30824c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufC_Unconst](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L697)

- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8657)

  Copy a `double` to a `uint64_t.`

  **Result:** A `uint64_t` with the double bits.

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8657):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1953)

  Source: [UsefulBuf.h:728](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L728) · [UsefulBuf.h:739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b715c57f13a7bf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyDoubleToUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L739)

- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8670)

  Copy a `float` to a `uint32_t.`

  **Result:** A `uint32_t` with the float bits.

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8670):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1946)

  Source: [UsefulBuf.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L714) · [UsefulBuf.h:725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e16f6e2fe5fb164a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyFloatToUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L725)

- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14266)

  Copy a `uint32_t` to a `float.`

  **Result:** The value as a `float.`

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14266):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1967)

  Source: [UsefulBuf.h:742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L742) · [UsefulBuf.h:753](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L753)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea9a170f317f4156).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyUint32ToFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L753)

- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14279)

  Copy a `uint64_t` to a `double.`

  **Result:** The value as a `double.`

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Call shape [`UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14279):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1960)

  Source: [UsefulBuf.h:756](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L756) · [UsefulBuf.h:767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd6d3460d6c03efb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBufUtil_CopyUint64ToDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L767)

- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8599)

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

  **Call shape [`UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8599):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-95)

  Source: [UsefulBuf.c:92](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L92) · [UsefulBuf.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2ae643063f79042).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Compare](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L626)

- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8632)

  Convert a non-const `UsefulBuf` to a const `UsefulBufC`.

  **Result:** A `UsefulBufC` struct.

  **Call shape [`UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8632):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Const(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1818)

  Source: [UsefulBuf.h:405](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L405) · [UsefulBuf.h:412](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9bccb28bb47a3268).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Const](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L412)

- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8737)

  Copy one `UsefulBuf` into another.

  **Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
  on failure.

  This fails if `Src.len` is greater than `Dest.len.`

  Note that like `memcpy`(), the pointers are not checked and this
  will crash rather than return `NULLUsefulBufC` if they are @c
  NULL or invalid.

  The results are undefined if `Dest` and `Src` overlap.

  **Call shape [`UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8737):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1851)

  Source: [UsefulBuf.h:526](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L526) · [UsefulBuf.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c8e093749f219639).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Copy](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L543)

- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8775)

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

  **Call shape [`UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8775):**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-76)

  Source: [UsefulBuf.c:73](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L73) · [UsefulBuf.h:502](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3352a2a4d7e95321).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_CopyOffset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L523)

- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8755)

  Copy a pointer into a `UsefulBuf`.

  **Result:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
  on failure.

  This fails and returns `NULLUsefulBufC` if `uLen` is greater
  than `pDest`->len.

  Note that like `memcpy`(), the pointers are not checked and this
  will crash, rather than return 1 if they are `NULL` or invalid.

  **Call shape [`UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8755):**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1869)

  Source: [UsefulBuf.h:558](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L558) · [UsefulBuf.h:574](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1f9d7b8469ffcbd8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_CopyPtr](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L574)

- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8457)

  Find one `UsefulBufC` in another.

  **Result:** Position of found bytes or `SIZE_MAX` if not found.

  **Call shape [`UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8457):**

  ```lm2
  document\binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-137)

  Source: [UsefulBuf.c:134](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L134) · [UsefulBuf.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_23e430ef57d7f276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_FindBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L658)

- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8644)

  Convert a NULL-terminated string to a `UsefulBufC`.

  **Result:** A `UsefulBufC` struct.

  **Call shape [`UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8644):**

  ```lm2
  document\binary\qcbor\UsefulBuf_FromSZ(input_szString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1842)

  Source: [UsefulBuf.h:487](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L487) · [UsefulBuf.h:499](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b643648dbec04c9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_FromSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L499)

- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8698)

  Returns a truncation of a `UsefulBufC`.

  **Result:** A `UsefulBufC` that is the head of UB.

  **Call shape [`UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8698):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1878)

  Source: [UsefulBuf.h:579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L579) · [UsefulBuf.h:587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_92847b32252a79db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Head](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L587)

- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8721)

  Convert an offset to a pointer with bounds checking.

  **Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

  **Call shape [`UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8721):**

  ```lm2
  document\binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1933)

  Source: [UsefulBuf.h:672](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L672) · [UsefulBuf.h:680](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76db48a509829d46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_OffsetToPointer](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L680)

- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8684)

  Convert a pointer to an offset with bounds checking.

  **Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

  **Call shape [`UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8684):**

  ```lm2
  document\binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1910)

  Source: [UsefulBuf.h:661](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L661) · [UsefulBuf.h:669](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_725fdb1a84fd8a09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_PointerToOffset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L669)

- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8789)

  Set all bytes in a `UsefulBuf` to a value, for example to 0.

  **Call shape [`UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8789):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Set(input_pDest input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1857)

  Source: [UsefulBuf.h:546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L546) · [UsefulBuf.h:555](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4e760c14a9b7c179).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Set](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L555)

- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8708)

  Returns bytes from the end of a `UsefulBufC`.

  **Result:** A `UsefulBufC` that is the tail of `UB` or `NULLUsefulBufC`
  if `uAmount` is greater than the length of the `UsefulBufC`.

  If `UB.ptr` is `NULL`, but `UB.len` is not zero, then the result will
  be a `UsefulBufC` with a `NULL` `ptr` and `len` with the length
  of the tail.

  **Call shape [`UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8708):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1892)

  Source: [UsefulBuf.h:590](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L590) · [UsefulBuf.h:603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd2e1d39eaa3fdf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Tail](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L603)

- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8620)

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

  **Call shape [`UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8620):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Unconst(input_UBC)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1827)

  Source: [UsefulBuf.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L415) · [UsefulBuf.h:432](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_69cbcf69bbae1829).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_Unconst](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L432)

- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13363)

  Copies the valid data into a supplied buffer

  **Result:** Pointer and length of copied data or `NULLUsefulBufC`
  if it will not fit in the `Dest` buffer or the error
  state was entered.

  This is the same as UsefulOutBuf_OutUBuf() except it copies the
  data to `Dest.`

  **Call shape [`UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13363):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-407)

  Source: [UsefulBuf.c:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L402) · [UsefulBuf.h:1379](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9d6ac398d215cb9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_CopyOut](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1392)

### Memory and support buffers

| Arguments | Meaning and use |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `uLen`, `UB`, `Storage` | A UsefulBuf range contains an address and length. Dest is the copy destination and Src the source; UB1/UB2 are compared as byte ranges. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | A byte offset, slice length or new buffer length. Realloc variants take the old allocation, used length and required capacity. |
| `s1`, `s2` | A searched/search range, string or scalar to convert between a number and its bit representation. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track records unfinished MessagePack containers; type/count describes expected content, and cancel selects cancellation on completion. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13276)

  Check if there are unconsumed bytes.

  **Result:** 1 if `uLen` bytes are available after the cursor, and 0 if not.

  **Call shape [`UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13276):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2345)

  Source: [UsefulBuf.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1527) · [UsefulBuf.h:1535](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1535)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8aa3c2ed845bd439).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_BytesAvailable](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1535)

- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14087)

  Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.

  **Result:** Number of bytes unconsumed or 0 on error.

  Returns 0 if the cursor is invalid or corruption of the

  **Call shape [`UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14087):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2319)

  Source: [UsefulBuf.h:1513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1513) · [UsefulBuf.h:1524](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1524)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1ff3f3cbafe681ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_BytesUnconsumed](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1524)

- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13248)

  Initialize the `UsefulInputBuf` structure before use.

  **Call shape [`UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13248):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2289)

  Source: [UsefulBuf.h:1477](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1477) · [UsefulBuf.h:1483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1483)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_090b7ece90da8e86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_Init](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1483)

- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13335)

  Convert an offset to a pointer with bounds checking.

  **Result:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

  **Call shape [`UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13335):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2357)

  Source: [UsefulBuf.h:1549](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1549) · [UsefulBuf.h:1557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1557)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_295e955ec2ea11c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_OffsetToPointer](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1557)

- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13262)

  Convert a pointer to an offset with bounds checking.

  **Result:** SIZE_MAX if `p` is out of range, the byte offset if not.

  **Call shape [`UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13262):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2351)

  Source: [UsefulBuf.h:1538](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1538) · [UsefulBuf.h:1546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1546)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f66f3cde0c13c06d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_PointerToOffset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1546)

- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13348)

  Sets the current position in input buffer.

  **Call shape [`UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13348):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2309)

  Source: [UsefulBuf.h:1498](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1498) · [UsefulBuf.h:1510](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1510)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7c0917e9544d7865).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_Seek](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1510)

- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13292)

  Alters the input buffer length (use with caution).

  **Call shape [`UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13292):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2550)

  Source: [UsefulBuf.h:1742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1742) · [UsefulBuf.h:1764](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1764)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_95c7ba6872b8f74d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_SetBufferLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1764)

- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14102)

  Returns current position in input buffer.

  **Result:** Integer position of the cursor.

  The position that the next bytes will be returned from.

  **Call shape [`UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14102):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2297)

  Source: [UsefulBuf.h:1486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1486) · [UsefulBuf.h:1495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1495)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_417b88f3c419c22d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulInputBuf_Tell](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1495)

- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13377)

  Initialize and supply the actual output buffer.

  **Call shape [`UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13377):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-162)

  Source: [UsefulBuf.c:157](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L157) · [UsefulBuf.h:879](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_06369861423ea7f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_Init](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L895)

- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14191)

  Returns the resulting valid data in a UsefulOutBuf

  **Result:** The valid data in `UsefulOutBuf` or

  **Call shape [`UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14191):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-387)

  Source: [UsefulBuf.c:384](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L384) · [UsefulBuf.h:1361](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1361)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_810db30a2202313c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_OutUBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1376)

- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14253)

  Reset a `UsefulOutBuf` for re use.

  **Call shape [`UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14253):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1978)

  Source: [UsefulBuf.h:909](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L909) · [UsefulBuf.h:922](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L922)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd1f87281ac2aeb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_Reset](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L922)

- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14180)

  Retrieve the storage buffer passed in to UsefulOutBuf_Init().

  **Result:** The output storage buffer passed to UsefulOutBuf_Init().

  This doesn't give any information about how much has been encoded
  or the error state. It just returns the exact `UsefulOutBuf` given
  to UsefulOutBuf_Init().

  **Call shape [`UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14180):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2281)

  Source: [UsefulBuf.h:1411](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1411) · [UsefulBuf.h:1422](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1422)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a331a9f0c70b06c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_RetrieveOutputStorage](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1422)

- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14242)

  Returns number of bytes unused used in the output buffer.

  **Result:** Number of unused bytes or zero.

  Because of the error handling strategy and checks in
  UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
  this.

  **Call shape [`UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14242):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2248)

  Source: [UsefulBuf.h:1272](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1272) · [UsefulBuf.h:1283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1283)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6c47d7af4008f724).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_RoomLeft](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1283)

- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13447)

  Return a substring of the output data.

  **Call shape [`UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13447):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-422)

  Source: [UsefulBuf.c:417](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L417) · [UsefulBuf.h:1395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1395)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51f10a6b22e2793d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_SubString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1406)

- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13565)

  Returns 1 if some number of bytes will fit in the `UsefulOutBuf`.

  **Result:** 1 if `uLen` bytes will fit, 0 if not.

  Because of the error handling strategy and checks in
  UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
  this.

  **Call shape [`UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13565):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2254)

  Source: [UsefulBuf.h:1286](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1286) · [UsefulBuf.h:1298](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_03a3139762255a69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_WillItFit](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1298)

- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L2876)

  If we don't have these stdlib functions, we need to define them ourselves. Either way we give them a lowercase name to make the code a bit nicer.

  **Call shape [`mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L2876):**

  ```lm2
  document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-platform.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-143)

  Source: [mpack-platform.c:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L139) · [mpack-platform.h:1744](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1744)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f3c487420302135).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5524)

  **Call shape [`mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5524):**

  ```lm2
  document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-platform.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-157)

  Source: [mpack-platform.h:1756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1756)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c28efe8fadb386c2).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3321)

  **Call shape [`mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3321):**

  ```lm2
  document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-platform.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-167)

  Source: [mpack-platform.h:1762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1762)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2fcbb0bef9570f2f).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3335)

  **Call shape [`mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3335):**

  ```lm2
  document\binary\mpack\mpack_memset(input_s input_c input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-platform.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-183)

  Source: [mpack-platform.h:1768](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1768)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_be280d428c24c804).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3349)

  **Call shape [`mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3349):**

  ```lm2
  document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-platform.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-204)

  **Implementation in header:** [mpack-platform.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1817)

  Source: [mpack-platform.h:1822](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1822)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_64891af5a8ecc44f).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2692)

  **Call shape [`mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2692):**

  ```lm2
  document\binary\mpack\mpack_strlen(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-platform.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-193)

  Source: [mpack-platform.h:1774](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1774)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7c2f294203b31359).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4720)

  **Call shape [`mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4720):**

  ```lm2
  document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-528)

  Source: [mpack-common.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d0cb2a3da6325197).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_bytes](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)

- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6626)

  **Call shape [`mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6626):**

  ```lm2
  document\binary\mpack\mpack_track_check_empty(input_track)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-581)

  Source: [mpack-common.h:1148](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ef1a84815bd8789d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_check_empty](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)

- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4689)

  **Call shape [`mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4689):**

  ```lm2
  document\binary\mpack\mpack_track_destroy(input_track input_cancel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-589)

  Source: [mpack-common.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b59c1ad5c7ee956e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_destroy](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)

- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4700)

  **Call shape [`mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4700):**

  ```lm2
  document\binary\mpack\mpack_track_element(input_track input_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-508)

  Source: [mpack-common.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6cbd3aa6c8fd97ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_element](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)

- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6631)

  **Call shape [`mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6631):**

  ```lm2
  document\binary\mpack\mpack_track_grow(input_track)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-376)

  Source: [mpack-common.h:1139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_366c92f569ac4c7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_grow](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)

- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6638)

  seems like a reasonable number. we grow by doubling, and it only needs to be as long as the maximum depth of the message.

  **Call shape [`mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6638):**

  ```lm2
  document\binary\mpack\mpack_track_init(input_track)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-367)

  Source: [mpack-common.c:362](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L362) · [mpack-common.h:1138](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_08a69a416692ac63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_init](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)

- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4650)

  **Call shape [`mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4650):**

  ```lm2
  document\binary\mpack\mpack_track_pop(input_track input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-475)

  Source: [mpack-common.h:1142](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_459b045256e82eab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_pop](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)

- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4656)

  **Call shape [`mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4656):**

  ```lm2
  document\binary\mpack\mpack_track_pop_builder(input_track input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-479)

  Source: [mpack-common.h:1143](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6bccdaa52911a72f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_pop_builder](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)

- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4677)

  **Call shape [`mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4677):**

  ```lm2
  document\binary\mpack\mpack_track_push(input_track input_type input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-392)

  Source: [mpack-common.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ad49a0c43b82f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_push](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)

- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4663)

  TODO dedupe this

  **Call shape [`mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4663):**

  ```lm2
  document\binary\mpack\mpack_track_push_builder(input_track input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-413)

  Source: [mpack-common.c:412](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L412) · [mpack-common.h:1141](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d5d14000b42250bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_push_builder](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)

- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4727)

  **Call shape [`mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4727):**

  ```lm2
  document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-561)

  Source: [mpack-common.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dae94e1509d9dc7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_str_bytes_all](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
