# Encoding and writing — 2

Encoding and writing — the CMP, MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_cmp.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L652) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2788) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_nanopb.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L7911) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-write"></a>
## Encoding and writing

An encoder writes values and container boundaries in sequence. Close each array or map, then finish encoding and obtain the actual output byte range.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `size`, `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L2003)

  Writes a map to the backend.

  **Call shape [`cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L2003):**

  ```lm2
  document\binary\cmp\cmp_write_map(input_ctx input_size)
  ```

  <a id="worked-capi_587d1535266d2638"></a>
  **LMX example · `cmp_write_map`**

  Record the answer from `cmp_write_map` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_map(ctx size)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [cmp.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1335)

  Source: [cmp.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-223) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961) · [cmp.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-224) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_587d1535266d2638).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:224 (cmp: cmp_write_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-224) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1936)

  **Call shape [`cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1936):**

  ```lm2
  document\binary\cmp\cmp_write_map16(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1309)

  Source: [cmp.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-443) · [LMX adapter: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1913)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_24493c349a6ed228).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:443 (cmp: cmp_write_map16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-443) · [LMX adapter: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1913)

- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L2010)

  **Call shape [`cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L2010):**

  ```lm2
  document\binary\cmp\cmp_write_map32(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1322)

  Source: [cmp.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-444) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_dd7be8ae41042fa6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:444 (cmp: cmp_write_map32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-444) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L7058)

  Finishes writing an array.

  **Call shape [`mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L7058):**

  ```lm2
  document\binary\mpack\mpack_finish_array(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called only after a corresponding call to mpack_start_array()
  and after the array contents are written.

  In debug mode (or if MPACK_WRITE_TRACKING is not 0), this will track writes
  to ensure that the correct number of elements are written.

  see: mpack_start_array()

  </details>

  **Implementation in header:** [mpack-writer.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-742) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-731) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-742) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d71cbb29de71125c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L7076)

  Finishes writing a map.

  **Call shape [`mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L7076):**

  ```lm2
  document\binary\mpack\mpack_finish_map(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called only after a corresponding call to mpack_start_map()
  and after the map contents are written.

  In debug mode (or if MPACK_WRITE_TRACKING is not 0), this will track writes
  to ensure that the correct number of elements are written.

  see: mpack_start_map()

  </details>

  **Implementation in header:** [mpack-writer.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-758) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-747) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-758) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9e61dcedef2fc997).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5651)

  Opens an array.

  **Call shape [`mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5651):**

  ```lm2
  document\binary\mpack\mpack_start_array(input_writer input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `count` elements must follow, and mpack_finish_array() must be called
  when done.

  If you do not know the number of elements to be written ahead of time, call
  mpack_build_array() instead.

  see: mpack_finish_array()
  see: mpack_build_array() to count the number of elements automatically

  </details>

  **C implementation:** [mpack-writer.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1143)

  Source: [mpack-writer.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-676) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644) · [mpack-writer.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-688) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb45552f692c8c72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5666)

  Opens a map.

  **Call shape [`mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5666):**

  ```lm2
  document\binary\mpack\mpack_start_map(input_writer input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `count * 2` elements must follow, and mpack_finish_map() must be called
  when done.

  If you do not know the number of elements to be written ahead of time, call
  mpack_build_map() instead.

  Remember that while map elements in MessagePack are implicitly ordered,
  they are not ordered in JSON. If you need elements to be read back
  in the order they are written, consider use an array instead.

  see: mpack_finish_map()
  see: mpack_build_map() to count the number of key/value pairs automatically

  </details>

  **C implementation:** [mpack-writer.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1150)

  Source: [mpack-writer.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-690) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644) · [mpack-writer.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-706) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bd2f290699c30e4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `writer`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `b`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L882)

  **Call shape [`cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L882):**

  ```lm2
  document\binary\cmp\cmp_write_float(input_ctx input_f)
  ```

  **C implementation:** [cmp.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-941)

  Source: [cmp.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-418) · [LMX adapter: document.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-874)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_03a5dad719bd7c3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:418 (cmp: cmp_write_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-418) · [LMX adapter: document.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-874)

- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L922)

  Writes a signed integer to the backend

  **Call shape [`cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L922):**

  ```lm2
  document\binary\cmp\cmp_write_integer(input_ctx input_d)
  ```

  <a id="worked-capi_c92bc0c0b3b53402"></a>
  **LMX example · `cmp_write_integer`**

  Record the answer from `cmp_write_integer` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_integer(ctx d)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [cmp.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-874)

  Source: [cmp.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-150) · [LMX adapter: document.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-913) · [cmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-151) · [LMX adapter: document.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-913)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c92bc0c0b3b53402).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:151 (cmp: cmp_write_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-151) · [LMX adapter: document.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-913)

- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L895)

  **Call shape [`cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L895):**

  ```lm2
  document\binary\cmp\cmp_write_s16(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-847)

  Source: [cmp.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-407) · [LMX adapter: document.lm2:887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-887)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1fbec8cea52790c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:407 (cmp: cmp_write_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-407) · [LMX adapter: document.lm2:887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-887)

- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L908)

  **Call shape [`cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L908):**

  ```lm2
  document\binary\cmp\cmp_write_s32(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-856)

  Source: [cmp.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-408) · [LMX adapter: document.lm2:900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-900)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_25953c1b0b0d750b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:408 (cmp: cmp_write_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-408) · [LMX adapter: document.lm2:900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-900)

- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L934)

  **Call shape [`cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L934):**

  ```lm2
  document\binary\cmp\cmp_write_s64(input_ctx input_l)
  ```

  **C implementation:** [cmp.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-865)

  Source: [cmp.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-409) · [LMX adapter: document.lm2:926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-926)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3d24718fc35f3030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:409 (cmp: cmp_write_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-409) · [LMX adapter: document.lm2:926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-926)

- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L954)

  **Call shape [`cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L954):**

  ```lm2
  document\binary\cmp\cmp_write_s8(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-840)

  Source: [cmp.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-406) · [LMX adapter: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-939)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_50867ca57f36e0f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:406 (cmp: cmp_write_s8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-406) · [LMX adapter: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-939)

- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1909)

  **Call shape [`cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1909):**

  ```lm2
  document\binary\cmp\cmp_write_u16(input_ctx input_s)
  ```

  **C implementation:** [cmp.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-900)

  Source: [cmp.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-413) · [LMX adapter: document.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1901)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_58d3858325613e12).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:413 (cmp: cmp_write_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-413) · [LMX adapter: document.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1901)

- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1957)

  **Call shape [`cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1957):**

  ```lm2
  document\binary\cmp\cmp_write_u32(input_ctx input_i)
  ```

  **C implementation:** [cmp.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-909)

  Source: [cmp.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-414) · [LMX adapter: document.lm2:1949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1949)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_21fdd4ba2f3b4552).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:414 (cmp: cmp_write_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-414) · [LMX adapter: document.lm2:1949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1949)

- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L2052)

  **Call shape [`cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L2052):**

  ```lm2
  document\binary\cmp\cmp_write_u64(input_ctx input_l)
  ```

  **C implementation:** [cmp.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-918)

  Source: [cmp.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-415) · [LMX adapter: document.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2044)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_043abc8fada47c4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:415 (cmp: cmp_write_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-415) · [LMX adapter: document.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2044)

- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L2099)

  **Call shape [`cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L2099):**

  ```lm2
  document\binary\cmp\cmp_write_u8(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-893)

  Source: [cmp.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-412) · [LMX adapter: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2084)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cb8543a1759378ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:412 (cmp: cmp_write_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-412) · [LMX adapter: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2084)

- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2080)

  Writes an unsigned char's value to the backend as a boolean. This is useful if you are using a different boolean type in your application.

  **Call shape [`cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2080):**

  ```lm2
  document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
  ```

  **C implementation:** [cmp.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1013)

  Source: [cmp.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-176) · [LMX adapter: document.lm2:2070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2070) · [cmp.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-180) · [LMX adapter: document.lm2:2070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2070)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ddda511c45fb181c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:180 (cmp: cmp_write_u8_as_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-180) · [LMX adapter: document.lm2:2070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2070)

- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2065)

  Writes an unsigned integer to the backend

  **Call shape [`cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2065):**

  ```lm2
  document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
  ```

  **C implementation:** [cmp.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-927)

  Source: [cmp.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-153) · [LMX adapter: document.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2056) · [cmp.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-154) · [LMX adapter: document.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2056)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_5ad8b72c153de5cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:154 (cmp: cmp_write_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-154) · [LMX adapter: document.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2056)

- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3707)

  **Call shape [`mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3707):**

  ```lm2
  document\binary\mpack\mpack_print_append(input_print input_data input_count)
  ```

  **C implementation:** [mpack-common.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-708)

  Source: [mpack-common.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-728) · [LMX adapter: document.lm2:3699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3699)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_09c5fbd06acc061d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:728 (mpack: mpack_print_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-728) · [LMX adapter: document.lm2:3699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3699)

- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3694)

  **Call shape [`mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3694):**

  ```lm2
  document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
  ```

  **Implementation in header:** [mpack-common.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730) · [LMX adapter: document.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3688)

  Source: [mpack-common.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730) · [LMX adapter: document.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3688)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_efe7902cc6c20e57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:730 (mpack: mpack_print_append_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730) · [LMX adapter: document.lm2:3688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3688)

- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3584)

  **Call shape [`mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3584):**

  ```lm2
  document\binary\mpack\mpack_store_double(input_p input_value)
  ```

  **Implementation in header:** [mpack-common.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986) · [LMX adapter: document.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3578)

  Source: [mpack-common.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986) · [LMX adapter: document.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3578)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_29274a4e3c6cc227).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:986 (mpack: mpack_store_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986) · [LMX adapter: document.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3578)

- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3595)

  **Call shape [`mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3595):**

  ```lm2
  document\binary\mpack\mpack_store_float(input_p input_value)
  ```

  **Implementation in header:** [mpack-common.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974) · [LMX adapter: document.lm2:3589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3589)

  Source: [mpack-common.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974) · [LMX adapter: document.lm2:3589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3589)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25aa60895af49d20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:974 (mpack: mpack_store_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974) · [LMX adapter: document.lm2:3589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3589)

- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L3650)

  **Call shape [`mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L3650):**

  ```lm2
  document\binary\mpack\mpack_store_u16(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897) · [LMX adapter: document.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3644)

  Source: [mpack-common.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897) · [LMX adapter: document.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3644)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ba6a49ea38e2fdb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:897 (mpack: mpack_store_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897) · [LMX adapter: document.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3644)

- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L3661)

  **Call shape [`mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L3661):**

  ```lm2
  document\binary\mpack\mpack_store_u32(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908) · [LMX adapter: document.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3655)

  Source: [mpack-common.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908) · [LMX adapter: document.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3655)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4a1f90953d74d6e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:908 (mpack: mpack_store_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908) · [LMX adapter: document.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3655)

- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L3672)

  **Call shape [`mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L3672):**

  ```lm2
  document\binary\mpack\mpack_store_u64(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921) · [LMX adapter: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3666)

  Source: [mpack-common.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921) · [LMX adapter: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3666)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1353552cf7bf3d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:921 (mpack: mpack_store_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921) · [LMX adapter: document.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3666)

- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L3683)

  **Call shape [`mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L3683):**

  ```lm2
  document\binary\mpack\mpack_store_u8(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892) · [LMX adapter: document.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3677)

  Source: [mpack-common.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892) · [LMX adapter: document.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3677)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2020525d38ffc6af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:892 (mpack: mpack_store_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892) · [LMX adapter: document.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3677)

- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5560)

  Writes a boolean.

  **Call shape [`mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5560):**

  ```lm2
  document\binary\mpack\mpack_write_bool(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-648)

  Source: [mpack-writer.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-618) · [LMX adapter: document.lm2:5553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5553) · [mpack-writer.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-619) · [LMX adapter: document.lm2:5553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5553)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_835683f852b2a7d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5278)

  Writes a double.

  **Call shape [`mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5278):**

  ```lm2
  document\binary\mpack\mpack_write_double(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1084)

  Source: [mpack-writer.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-611) · [LMX adapter: document.lm2:5271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5271) · [mpack-writer.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-612) · [LMX adapter: document.lm2:5271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5271)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7442950fa35fd528).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5290)

  Writes a float.

  **Call shape [`mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5290):**

  ```lm2
  document\binary\mpack\mpack_write_float(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1072)

  Source: [mpack-writer.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-603) · [LMX adapter: document.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5283) · [mpack-writer.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-604) · [LMX adapter: document.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5283)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3e6baab94dd58df6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5344)

  Writes an integer in the most efficient packing available.

  **Call shape [`mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5344):**

  ```lm2
  document\binary\mpack\mpack_write_int(input_writer input_value)
  ```

  **Implementation in header:** [mpack-writer.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-572) · [LMX adapter: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5330)

  Source: [mpack-writer.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-571) · [LMX adapter: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5330) · [mpack-writer.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-572) · [LMX adapter: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5330)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0bd2ec2bd48cd56d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5708)

  Writes a double from a raw uint64_t.

  **Call shape [`mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5708):**

  ```lm2
  document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
  ```

  **C implementation:** [mpack-writer.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1089)

  Source: [mpack-writer.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-614) · [LMX adapter: document.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5701) · [mpack-writer.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-615) · [LMX adapter: document.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5701)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c7f5cd4217023529).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5685)

  Writes a float from a raw uint32_t.

  **Call shape [`mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5685):**

  ```lm2
  document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
  ```

  **C implementation:** [mpack-writer.c:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1077)

  Source: [mpack-writer.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-606) · [LMX adapter: document.lm2:5678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5678) · [mpack-writer.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-607) · [LMX adapter: document.lm2:5678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5678)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cfb729cd54ec5cb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5639)

  Writes an 16-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5639):**

  ```lm2
  document\binary\mpack\mpack_write_u16(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-924)

  Source: [mpack-writer.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-579) · [LMX adapter: document.lm2:5632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5632) · [mpack-writer.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-580) · [LMX adapter: document.lm2:5632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5632)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d89ddcc75333315a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5696)

  Writes an 32-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5696):**

  ```lm2
  document\binary\mpack\mpack_write_u32(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-939)

  Source: [mpack-writer.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-582) · [LMX adapter: document.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5689) · [mpack-writer.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-583) · [LMX adapter: document.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2b697484f272de59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5719)

  Writes an 64-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5719):**

  ```lm2
  document\binary\mpack\mpack_write_u64(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-956)

  Source: [mpack-writer.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-585) · [LMX adapter: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5712) · [mpack-writer.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-586) · [LMX adapter: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2b40115b7786d8fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5738)

  Writes an 8-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5738):**

  ```lm2
  document\binary\mpack\mpack_write_u8(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-911)

  Source: [mpack-writer.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-576) · [LMX adapter: document.lm2:5731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5731) · [mpack-writer.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-577) · [LMX adapter: document.lm2:5731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b442bbd42e269639).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5726)

  Writes an unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5726):**

  ```lm2
  document\binary\mpack\mpack_write_uint(input_writer input_value)
  ```

  **Implementation in header:** [mpack-writer.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-589) · [LMX adapter: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5712)

  Source: [mpack-writer.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-588) · [LMX adapter: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5712) · [mpack-writer.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-589) · [LMX adapter: document.lm2:5712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93efe0fac0270d80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L8271)

  Encode a float value so that it appears like a double in the encoded message.

  **Call shape [`pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L8271):**

  ```lm2
  document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
  ```

  **C implementation:** [pb_encode.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-964)

  Source: [pb_encode.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-179) · [LMX adapter: document.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8262) · [pb_encode.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-181) · [LMX adapter: document.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8262)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_4d8e57d91903814f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:181 (nanopb: pb_encode_float_as_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-181) · [LMX adapter: document.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8262)

- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8285)

  Encode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

  **Call shape [`pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8285):**

  ```lm2
  document\binary\nanopb\pb_encode_svarint(input_stream input_value)
  ```

  **C implementation:** [pb_encode.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-634)

  Source: [pb_encode.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-157) · [LMX adapter: document.lm2:8276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8276) · [pb_encode.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-160) · [LMX adapter: document.lm2:8276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8276)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_80b46ca6f04d3e98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:160 (nanopb: pb_encode_svarint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-160) · [LMX adapter: document.lm2:8276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8276)

- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L8416)

  Encode an integer in the varint format. This works for bool, enum, int32, int64, uint32 and uint64 field types.

  **Call shape [`pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L8416):**

  ```lm2
  document\binary\nanopb\pb_encode_varint(input_stream input_value)
  ```

  **C implementation:** [pb_encode.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-616)

  Source: [pb_encode.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-149) · [LMX adapter: document.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8407) · [pb_encode.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-152) · [LMX adapter: document.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8407)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_c147d1fb808842eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:152 (nanopb: pb_encode_varint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-152) · [LMX adapter: document.lm2:8407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8407)

<a id="example-capi_c147d1fb808842eb"></a>
#### LMX example · `pb_encode_varint`

Encode counter 150 as a Protocol Buffers variable-length integer. Create `stream` over two writable bytes with `pb_ostream_from_buffer`.

```lm2
WriteCounter:
    @document\binary\nanopb\pb_ostream_t: stream
    return: native_bool
    run:
        uint64_t: counter := 150
        return: document\binary\nanopb\pb_encode_varint(stream counter)
```

On success the buffer contains hexadecimal `96 01`. The high bit of the first byte signals that another byte follows.

[`pb_encode_varint`](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_c147d1fb808842eb) · [Reference inputs](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L65) · [Call check](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L94)

**Practical examples**

- [Encode a Protocol Buffers field explicitly](../../docs/core_catalog/bindings/help/archives_nanopb.md#scenario-more_data_nanopb_varint)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `buffer` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L973)

  **Call shape [`cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L973):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1432)

  Source: [cmp.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-454) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b4e503628c013b0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:454 (cmp: cmp_write_fixext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-454) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L980)

  **Call shape [`cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L980):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1344)

  Source: [cmp.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-446) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ba41197947096747).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:446 (cmp: cmp_write_fixext1_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-446) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1032)

  **Call shape [`cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1032):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1377)

  Source: [cmp.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-449) · [LMX adapter: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1006)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2a800ce247d9cbdc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:449 (cmp: cmp_write_fixext2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-449) · [LMX adapter: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1006)

- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L987)

  **Call shape [`cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L987):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1366)

  Source: [cmp.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-448) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7af59ec3d236ee05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:448 (cmp: cmp_write_fixext2_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-448) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1040)

  **Call shape [`cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1040):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1399)

  Source: [cmp.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-451) · [LMX adapter: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1006)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_bbaa73d8af176a04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:451 (cmp: cmp_write_fixext4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-451) · [LMX adapter: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1006)

- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L994)

  **Call shape [`cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L994):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1388)

  Source: [cmp.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-450) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f799e18d25c89f2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:450 (cmp: cmp_write_fixext4_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-450) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1048)

  **Call shape [`cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1048):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
  ```

  **C implementation:** [cmp.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1421)

  Source: [cmp.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-453) · [LMX adapter: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1006)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d4609ac2e34c47af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:453 (cmp: cmp_write_fixext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-453) · [LMX adapter: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1006)

- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1001)

  **Call shape [`cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1001):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
  ```

  **C implementation:** [cmp.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1410)

  Source: [cmp.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-452) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1a28b87a4ad856e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:452 (cmp: cmp_write_fixext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-452) · [LMX adapter: document.lm2:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-965)

- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L781)

  **Call shape [`cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L781):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1028)

  Source: [cmp.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-423) · [LMX adapter: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-770)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_4d65966295a18e77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:423 (cmp: cmp_write_fixstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-423) · [LMX adapter: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-770)

- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L2141)

  **Call shape [`cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L2141):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1020)

  Source: [cmp.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-422) · [LMX adapter: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2110)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cee901a9b04e0b15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:422 (cmp: cmp_write_fixstr_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-422) · [LMX adapter: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2110)

- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2406)

  Writes NULL to the backend

  **Call shape [`cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2406):**

  ```lm2
  document\binary\cmp\cmp_write_nil(input_ctx)
  ```

  <a id="worked-capi_8a6b8dfd0594c33f"></a>
  **LMX example · `cmp_write_nil`**

  Record the answer from `cmp_write_nil` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_nil(ctx)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [cmp.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-994)

  Source: [cmp.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-164) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378) · [cmp.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-165) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a6b8dfd0594c33f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:165 (cmp: cmp_write_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-165) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L744)

  Writes a string to the backend; according to the MessagePack spec, this must be encoded using UTF-8, but CMP leaves that job up to the programmer.

  **Call shape [`cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L744):**

  ```lm2
  document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1141)

  Source: [cmp.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-182) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731) · [cmp.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-186) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d98cbbd83f8b4c6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:186 (cmp: cmp_write_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-186) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731)

- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L726)

  **Call shape [`cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L726):**

  ```lm2
  document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1080)

  Source: [cmp.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-427) · [LMX adapter: document.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-715)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_82f40d3ba4b38e2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:427 (cmp: cmp_write_str16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-427) · [LMX adapter: document.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-715)

- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1944)

  **Call shape [`cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1944):**

  ```lm2
  document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1067)

  Source: [cmp.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-426) · [LMX adapter: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1913)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9345929c8d49aee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:426 (cmp: cmp_write_str16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-426) · [LMX adapter: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1913)

- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L753)

  **Call shape [`cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L753):**

  ```lm2
  document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1107)

  Source: [cmp.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-429) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3313000eb1c39f14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:429 (cmp: cmp_write_str32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-429) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731)

- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L2018)

  **Call shape [`cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L2018):**

  ```lm2
  document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1094)

  Source: [cmp.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-428) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9b05a96305eddb4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:428 (cmp: cmp_write_str32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-428) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L790)

  **Call shape [`cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L790):**

  ```lm2
  document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1053)

  Source: [cmp.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-425) · [LMX adapter: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-770)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c63e11c28651fd46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:425 (cmp: cmp_write_str8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-425) · [LMX adapter: document.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-770)

- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L2149)

  **Call shape [`cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L2149):**

  ```lm2
  document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1042)

  Source: [cmp.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-424) · [LMX adapter: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2110)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8096cbc1ca38e988).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:424 (cmp: cmp_write_str8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-424) · [LMX adapter: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2110)

- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L2028)

  Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

  **Call shape [`cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L2028):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1121)

  Source: [cmp.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-196) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961) · [cmp.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-200) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_43010949c1792447).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:200 (cmp: cmp_write_str_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-200) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L2039)

  Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

  **Call shape [`cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L2039):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1132)

  Source: [cmp.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-202) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961) · [cmp.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-209) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1eeba44b5b193d99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:209 (cmp: cmp_write_str_marker_v4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-209) · [LMX adapter: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1961)

- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L765)

  Writes a string to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

  **Call shape [`cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L765):**

  ```lm2
  document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
  ```

  **C implementation:** [cmp.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1152)

  Source: [cmp.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-188) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731) · [cmp.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-194) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_49aca786596f7d3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:194 (cmp: cmp_write_str_v4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-194) · [LMX adapter: document.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-731)

- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L7064)

  Finishes writing a binary blob.

  **Call shape [`mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L7064):**

  ```lm2
  document\binary\mpack\mpack_finish_bin(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called only after a corresponding call to mpack_start_bin()
  and after the binary bytes are written with mpack_write_bytes().

  This will track writes to ensure that the correct number of bytes are written.

  see: mpack_start_bin()
  see: mpack_write_bytes()

  </details>

  **Implementation in header:** [mpack-writer.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1050) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1039) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1050) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7ccd7367ff5cd067).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L7070)

  Finishes writing an extended type binary data blob.

  **Call shape [`mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L7070):**

  ```lm2
  document\binary\mpack\mpack_finish_ext(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called only after a corresponding call to mpack_start_bin()
  and after the binary bytes are written with mpack_write_bytes().

  This will track writes to ensure that the correct number of bytes are written.

  note: This requires `MPACK_EXTENSIONS`.

  see: mpack_start_ext()
  see: mpack_write_bytes()

  </details>

  **Implementation in header:** [mpack-writer.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1068) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1055) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1068) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2a8809877d0dec24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L7082)

  Finishes writing a string.

  **Call shape [`mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L7082):**

  ```lm2
  document\binary\mpack\mpack_finish_str(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called only after a corresponding call to mpack_start_str()
  and after the string bytes are written with mpack_write_bytes().

  This will track writes to ensure that the correct number of elements are written.

  see: mpack_start_str()
  see: mpack_write_bytes()

  </details>

  **Implementation in header:** [mpack-writer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1035) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1024) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1035) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b51951e7af6ef4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5659)

  Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.

  **Call shape [`mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5659):**

  ```lm2
  document\binary\mpack\mpack_start_bin(input_writer input_count)
  ```

  **C implementation:** [mpack-writer.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1202)

  Source: [mpack-writer.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-979) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644) · [mpack-writer.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-984) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ff07501cb1ac410a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5413)

  Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.

  **Call shape [`mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5413):**

  ```lm2
  document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Extension types [0, 127] are available for application-specific types. Extension
  types [-128, -1] are reserved for future extensions of MessagePack.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-writer.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1209)

  Source: [mpack-writer.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-987) · [LMX adapter: document.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5403) · [mpack-writer.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-997) · [LMX adapter: document.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e3ccc3e330654e04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5674)

  Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.

  **Call shape [`mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5674):**

  ```lm2
  document\binary\mpack\mpack_start_str(input_writer input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To write an entire string at once, use mpack_write_str() or
  mpack_write_cstr() instead.

  MPack does not care about the underlying encoding, but UTF-8 is highly
  recommended, especially for compatibility with JSON.

  </details>

  **C implementation:** [mpack-writer.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1196)

  Source: [mpack-writer.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-966) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644) · [mpack-writer.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-977) · [LMX adapter: document.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5644)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bb8280610c50e2db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5245)

  Writes a binary blob.

  **Call shape [`mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5245):**

  ```lm2
  document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To stream a binary blob in chunks, use mpack_start_bin() instead.

  You should not call mpack_finish_bin() after calling this; this
  performs both start and finish.

  </details>

  **C implementation:** [mpack-writer.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1303)

  Source: [mpack-writer.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-930) · [LMX adapter: document.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5236) · [mpack-writer.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-938) · [LMX adapter: document.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41bdf82b81018ad8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

  <a id="scenario-data_mpack_binary"></a>
  **Preserve a zero byte in a binary value**

  A MessagePack binary value carries an explicit length. It therefore preserves all of A, zero, B, ! even though a C string function would stop at the second byte.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/mpack.lm2"

  MpackBinary:
      return: int
      run:
          []char: payloadBytes := "A\0B!\0"
          const: @char: payload := @payloadBytes[0]
          document\binary\mpack\mpack_writer_t: writer
          document\binary\mpack\mpack_tree_t: tree
          @char: data := 0
          size_t: bytes := 0
          document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
          document\binary\mpack_write_bin(@writer, payload, 4)
          Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
          document\binary\mpack_tree_init_data(@tree, data, bytes)
          document\binary\mpack_tree_parse(@tree)
          Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
          document\binary\mpack\mpack_node_t: value := document\binary\mpack_tree_root(@tree)
          Standard\assert(document\binary\mpack_node_bin_size(value) = 4)
          Standard\assert(Standard\memcmp(document\binary\mpack_node_bin_data(value), payload, 4) = 0)
          Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
          Standard\free(data)
          Standard\puts("binary bytes: 4, zero preserved")
          return: 0
  ```

  The decoded size is four and a bytewise comparison confirms the entire sequence. Destroy the reader tree before releasing the encoded data.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.lm3&lang=en&ref=main#line-1)

- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5231)

  Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.

  **Call shape [`mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5231):**

  ```lm2
  document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called multiple times to write the data in chunks, as long as
  the total amount of bytes written matches the count given when the compound
  type was started.

  The corresponding mpack_finish_*() function must be called when done.

  To write an entire string, binary blob or extension type at
  once, use one of the mpack_write_*() functions instead.

  see: mpack_write_tag()
  see: mpack_start_str()
  see: mpack_start_bin()
  see: mpack_start_ext()
  see: mpack_finish_str()
  see: mpack_finish_bin()
  see: mpack_finish_ext()
  see: mpack_finish_type()

  </details>

  **C implementation:** [mpack-writer.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1319)

  Source: [mpack-writer.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1000) · [LMX adapter: document.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5221) · [mpack-writer.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1022) · [LMX adapter: document.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_82bdb2ab5af035be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L5148)

  Writes a null-terminated string. (The null-terminator is not written.)

  **Call shape [`mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L5148):**

  ```lm2
  document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MPack does not care about the underlying encoding, but UTF-8 is highly
  recommended, especially for compatibility with JSON. You should consider
  calling mpack_write_utf8_cstr() instead, especially if you will be reading
  it back as UTF-8.

  You should not call mpack_finish_str() after calling this; this
  performs both start and finish.

  </details>

  **C implementation:** [mpack-writer.c:1325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1325)

  Source: [mpack-writer.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-874) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141) · [mpack-writer.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-885) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b07f3659922b6d07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5156)

  Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)

  **Call shape [`mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5156):**

  ```lm2
  document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MPack does not care about the underlying encoding, but UTF-8 is highly
  recommended, especially for compatibility with JSON. You should consider
  calling mpack_write_utf8_cstr_or_nil() instead, especially if you will
  be reading it back as UTF-8.

  You should not call mpack_finish_str() after calling this; this
  performs both start and finish.

  </details>

  **C implementation:** [mpack-writer.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1333)

  Source: [mpack-writer.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-887) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141) · [mpack-writer.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-899) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7fa961f4f87b4eae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5398)

  Writes an extension type.

  **Call shape [`mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5398):**

  ```lm2
  document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To stream an extension blob in chunks, use mpack_start_ext() instead.

  Extension types [0, 127] are available for application-specific types. Extension
  types [-128, -1] are reserved for future extensions of MessagePack.

  You should not call mpack_finish_ext() after calling this; this
  performs both start and finish.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-writer.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1311)

  Source: [mpack-writer.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-941) · [LMX adapter: document.lm2:5387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5387) · [mpack-writer.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-954) · [LMX adapter: document.lm2:5387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5387)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2229d4f1c281bfe2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L7094)

  Writes a nil.

  **Call shape [`mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L7094):**

  ```lm2
  document\binary\mpack\mpack_write_nil(input_writer)
  ```

  **C implementation:** [mpack-writer.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-644)

  Source: [mpack-writer.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-627) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-628) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cefc3dba276d9ec8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L5217)

  Write a pre-encoded messagepack object

  **Call shape [`mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L5217):**

  ```lm2
  document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
  ```

  **C implementation:** [mpack-writer.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-660)

  Source: [mpack-writer.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-630) · [LMX adapter: document.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5208) · [mpack-writer.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-631) · [LMX adapter: document.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5208)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_23fd96a6c4aba9f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5258)

  Writes a string.

  **Call shape [`mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5258):**

  ```lm2
  document\binary\mpack\mpack_write_str(input_writer input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To stream a string in chunks, use mpack_start_str() instead.

  MPack does not care about the underlying encoding, but UTF-8 is highly
  recommended, especially for compatibility with JSON. You should consider
  calling mpack_write_utf8() instead, especially if you will be reading
  it back as UTF-8.

  You should not call mpack_finish_str() after calling this; this
  performs both start and finish.

  Compound helpers and other functions

  </details>

  **C implementation:** [mpack-writer.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1248)

  Source: [mpack-writer.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1244) · [mpack-writer.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-846) · [LMX adapter: document.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5249)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1fa06c4dd09eba00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5445)

  Writes a MessagePack object header (an MPack Tag.)

  **Call shape [`mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5445):**

  ```lm2
  document\binary\mpack\mpack_write_tag(input_writer input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value is a map, array, string, binary or extension type, the
  containing elements or bytes must be written separately and the
  appropriate finish function must be called (as though one of the
  mpack_start_*() functions was called.)

  see: mpack_write_bytes()
  see: mpack_finish_map()
  see: mpack_finish_array()
  see: mpack_finish_str()
  see: mpack_finish_bin()
  see: mpack_finish_ext()
  see: mpack_finish_type()

  </details>

  **C implementation:** [mpack-writer.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-592)

  Source: [mpack-writer.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-532) · [LMX adapter: document.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5438) · [mpack-writer.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-548) · [LMX adapter: document.lm2:5438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5438)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41db42b324b84b29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5457)

  Writes a timestamp.

  **Call shape [`mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5457):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **Implementation in header:** [mpack-writer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-662) · [LMX adapter: document.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5450)

  Source: [mpack-writer.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-657) · [LMX adapter: document.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5450) · [mpack-writer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-662) · [LMX adapter: document.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5450)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c315c6bcdba2c294).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5163)

  Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)

  **Call shape [`mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5163):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed.

  You should not call mpack_finish_str() after calling this; this
  performs both start and finish.

  mpack_error_invalid if the string is not valid UTF-8

  </details>

  **C implementation:** [mpack-writer.c:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1349)

  Source: [mpack-writer.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-901) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141) · [mpack-writer.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-913) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4dad4c2af4a596f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5171)

  Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)

  **Call shape [`mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5171):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed.

  You should not call mpack_finish_str() after calling this; this
  performs both start and finish.

  mpack_error_invalid if the string is not valid UTF-8

  </details>

  **C implementation:** [mpack-writer.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1359)

  Source: [mpack-writer.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-915) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141) · [mpack-writer.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-928) · [LMX adapter: document.lm2:5141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f3f8c85f230e598b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L7014)

  Returns the custom context for writer callbacks.

  **Call shape [`mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L7014):**

  ```lm2
  document\binary\mpack\mpack_writer_context(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_writer_set_context
  see: mpack_writer_set_flush

  </details>

  **Implementation in header:** [mpack-writer.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-400) · [LMX adapter: document.lm2:7008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7008)

  Source: [mpack-writer.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-394) · [LMX adapter: document.lm2:7008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7008) · [mpack-writer.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-400) · [LMX adapter: document.lm2:7008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7008)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ab9d21f22d7f79c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6998)

  Cleans up the MPack writer, flushing and closing the underlying stream, if any. Returns the final error state of the writer.

  **Call shape [`mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6998):**

  ```lm2
  document\binary\mpack\mpack_writer_destroy(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  No flushing is performed if the writer is in an error state. The attached
  teardown function is called whether or not the writer is in an error state.

  This will assert in tracking mode if the writer is not in an error
  state and has any unclosed compound types. If you want to cancel
  writing in the middle of a document, you need to flag an error on
  the writer before destroying it (such as mpack_error_data).

  Note that a writer may raise an error and call your error handler during
  the final flush. It is safe to longjmp or throw out of this error handler,
  but if you do, the writer will not be destroyed, and the teardown function
  will not be called. You can still get the writer's error state, and you
  must call `mpack_writer_destroy`() again. (The second call is guaranteed
  not to call your error handler again since the writer is already in an error
  state.)

  see: mpack_writer_set_error_handler
  see: mpack_writer_set_flush
  see: mpack_writer_set_teardown
  see: mpack_writer_flag_error
  see: mpack_error_data

  </details>

  **C implementation:** [mpack-writer.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-531)

  Source: [mpack-writer.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-330) · [LMX adapter: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6991) · [mpack-writer.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-356) · [LMX adapter: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1feed7fdf766ac83).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5572)

  Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.

  **Call shape [`mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5572):**

  ```lm2
  document\binary\mpack\mpack_writer_set_context(input_writer input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_writer_context()

  </details>

  **Implementation in header:** [mpack-writer.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-390) · [LMX adapter: document.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5565)

  Source: [mpack-writer.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-381) · [LMX adapter: document.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5565) · [mpack-writer.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-390) · [LMX adapter: document.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5565)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8bf1978dceba90f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5627)

  **Call shape [`mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5627):**

  ```lm2
  document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
  ```

  **C implementation:** [mpack-writer.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-60)

  **Implementation in header:** [mpack-writer.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-218) · [LMX adapter: document.lm2:5621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5621)

  Source: [mpack-writer.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-199) · [LMX adapter: document.lm2:5621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5621)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93abca2121690913).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L8334)

  Encode a string or bytes type field. For strings, pass strlen(s) as size.

  **Call shape [`pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L8334):**

  ```lm2
  document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
  ```

  **C implementation:** [pb_encode.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-725)

  Source: [pb_encode.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-165) · [LMX adapter: document.lm2:8323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8323) · [pb_encode.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-166) · [LMX adapter: document.lm2:8323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8323)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_485f0b4ddeac7324).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:166 (nanopb: pb_encode_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-166) · [LMX adapter: document.lm2:8323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8323)

- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L8302)

  Encode field header by manually specifying wire type. You need to use this if you want to write out packed arrays from a callback field.

  **Call shape [`pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L8302):**

  ```lm2
  document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
  ```

  **C implementation:** [pb_encode.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-684)

  Source: [pb_encode.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-145) · [LMX adapter: document.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8290) · [pb_encode.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-147) · [LMX adapter: document.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8290)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_a54e4a7cd9436da1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:147 (nanopb: pb_encode_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-147) · [LMX adapter: document.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8290)

  <a id="scenario-more_data_nanopb_varint"></a>
  **Encode a Protocol Buffers field explicitly**

  Build one field with field number 1 and integer value 150. Its tag describes the field number and encoding, while varint uses a variable byte count for small integers.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/archives_nanopb.lm2"

  NanopbVarint:
      return: int
      run:
          [16]uint8_t: bytes
          document\binary\nanopb\pb_ostream_t: output := document\binary\pb_ostream_from_buffer(@bytes[0], 16)
          document\binary\nanopb\pb_istream_t: input
          document\binary\nanopb\pb_wire_type_t: wire
          uint32_t: field
          uint64_t: value
          native_bool: eof
          Standard\assert(document\binary\pb_encode_tag(@output, NanopbNative\PB_WT_VARINT(), 1))
          Standard\assert(document\binary\pb_encode_varint(@output, 150))
          Standard\assert(output\bytes_written = 3 && bytes[0] = 8 && bytes[1] = 150 && bytes[2] = 1)
          input := document\binary\pb_istream_from_buffer(@bytes[0], output\bytes_written)
          Standard\assert(document\binary\pb_decode_tag(@input, @wire, @field, @eof))
          Standard\assert(!eof && wire = NanopbNative\PB_WT_VARINT() && field = 1)
          Standard\assert(document\binary\pb_decode_varint(@input, @value))
          Standard\assert(value = 150 && input\bytes_left = 0)
          Standard\puts("field 1: 150; encoded bytes: 3")
          return: 0
  ```

  The exact bytes are 08 96 01; decoding recovers the tag and value 150 and consumes the input. Both streams borrow the caller’s buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.lm3&lang=en&ref=main#line-1)

- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L8349)

  Encode field header based on type and field number defined in the field structure. Call this from the callback before writing out field contents.

  **Call shape [`pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L8349):**

  ```lm2
  document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
  ```

  **C implementation:** [pb_encode.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-690)

  Source: [pb_encode.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-141) · [LMX adapter: document.lm2:8339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8339) · [pb_encode.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-143) · [LMX adapter: document.lm2:8339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8339)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_cc645e2bce8325eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:143 (nanopb: pb_encode_tag_for_field)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-143) · [LMX adapter: document.lm2:8339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8339)

- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7962)

  Create an output stream for writing into a memory buffer. The number of bytes written can be found in stream.bytes_written after encoding the message.

  **Call shape [`pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7962):**

  ```lm2
  document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Alternatively, you can use a custom stream that writes directly to e.g.
  a file or a network socket.

  </details>

  **C implementation:** [pb_encode.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-72)

  Source: [pb_encode.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-107) · [LMX adapter: document.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7953) · [pb_encode.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-114) · [LMX adapter: document.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7953)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_8176051447849d37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:114 (nanopb: pb_ostream_from_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-114) · [LMX adapter: document.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7953)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L2133)

  **Call shape [`cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L2133):**

  ```lm2
  document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
  ```

  **C implementation:** [cmp.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1301)

  Source: [cmp.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-442) · [LMX adapter: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2110)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_36a44cbd4e0e9502).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:442 (cmp: cmp_write_fixmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-442) · [LMX adapter: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2110)

- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L947)

  **Call shape [`cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L947):**

  ```lm2
  document\binary\cmp\cmp_write_nfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-822)

  Source: [cmp.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-403) · [LMX adapter: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-939)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d96adb997b6fc456).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:403 (cmp: cmp_write_nfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-403) · [LMX adapter: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-939)

- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1304)

  Writes an object to the backend

  **Call shape [`cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1304):**

  ```lm2
  document\binary\cmp\cmp_write_object(input_ctx input_obj)
  ```

  **C implementation:** [cmp.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1577)

  Source: [cmp.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-236) · [LMX adapter: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1295) · [cmp.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-237) · [LMX adapter: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1295)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d9ddecef8467c90d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:237 (cmp: cmp_write_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-237) · [LMX adapter: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1295)

- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1313)

  Writes an object to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries.

  **Call shape [`cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1313):**

  ```lm2
  document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
  ```

  **C implementation:** [cmp.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1671)

  Source: [cmp.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-239) · [LMX adapter: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1295) · [cmp.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-244) · [LMX adapter: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1295)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_48b11c380099c404).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:244 (cmp: cmp_write_object_v4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-244) · [LMX adapter: document.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1295)

- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L2092)

  **Call shape [`cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L2092):**

  ```lm2
  document\binary\cmp\cmp_write_pfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-814)

  Source: [cmp.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-402) · [LMX adapter: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2084)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_eedd40dad7a83583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:402 (cmp: cmp_write_pfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-402) · [LMX adapter: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2084)

- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L961)

  **Call shape [`cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L961):**

  ```lm2
  document\binary\cmp\cmp_write_sfix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-830)

  Source: [cmp.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-405) · [LMX adapter: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-939)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c8ff0112bfdd724f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:405 (cmp: cmp_write_sfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-405) · [LMX adapter: document.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-939)

- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2413)

  Writes true to the backend

  **Call shape [`cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2413):**

  ```lm2
  document\binary\cmp\cmp_write_true(input_ctx)
  ```

  **C implementation:** [cmp.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-998)

  Source: [cmp.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-167) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378) · [cmp.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-168) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b8a09e70b3398efd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:168 (cmp: cmp_write_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-168) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L2106)

  **Call shape [`cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L2106):**

  ```lm2
  document\binary\cmp\cmp_write_ufix(input_ctx input_c)
  ```

  **C implementation:** [cmp.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-889)

  Source: [cmp.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-411) · [LMX adapter: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2084)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2ac5310d4e9e3df0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:411 (cmp: cmp_write_ufix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-411) · [LMX adapter: document.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2084)

- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L7116)

  Starts building an array.

  **Call shape [`mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L7116):**

  ```lm2
  document\binary\mpack\mpack_build_array(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Elements must follow, and mpack_complete_array() must be called when done. The
  number of elements is determined automatically.

  If you know ahead of time the number of elements in the array, it is more
  efficient to call mpack_start_array() instead, even if you are already
  within another open build.

  Builder containers can be nested within normal (known size) containers and
  vice versa. You can call mpack_build_array(), then mpack_start_array()
  inside it, then mpack_build_array() inside that, and so forth.

  see: mpack_complete_array() to complete this array
  see: mpack_start_array() if you already know the size of the array
  see: mpack_build_map() for implementation details

  </details>

  **C implementation:** [mpack-writer.c:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1815)

  Source: [mpack-writer.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-763) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111) · [mpack-writer.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-781) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f5fd06cbe309516).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L7122)

  Starts building a map.

  **Call shape [`mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L7122):**

  ```lm2
  document\binary\mpack\mpack_build_map(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An even number of elements must follow, and mpack_complete_map() must be
  called when done. The number of elements is determined automatically.

  If you know ahead of time the number of elements in the map, it is more
  efficient to call mpack_start_map() instead, even if you are already within
  another open build.

  Builder containers can be nested within normal (known size) containers and
  vice versa. You can call mpack_build_map(), then mpack_start_map() inside
  it, then mpack_build_map() inside that, and so forth.

  A writer in build mode diverts writes to a builder buffer that allocates as
  needed. Once the last map or array being built is completed, the deferred
  message is composed with computed array and map sizes into the writer.
  Builder maps and arrays are encoded exactly the same as ordinary maps and
  arrays in the final message.

  This indirect encoding is costly, as it incurs at least an extra copy of all
  data written within a builder (but not additional copies for nested
  builders.) Expect a speed penalty of half or more.

  A good strategy is to use this during early development when your messages
  are constantly changing, and then closer to release when your message
  formats have stabilized, replace all your build calls with start calls with
  pre-computed sizes. Or don't, if you find the builder has little impact on
  performance, because even with builders MPack is extremely fast.

  note: When an array or map starts being built, nothing will be flushed
  until it is completed. If you are building a large message that
  does not fit in the output stream, you won't get an error about it
  until everything is written.

  see: mpack_complete_map() to complete this map
  see: mpack_start_map() if you already know the size of the map

  </details>

  **C implementation:** [mpack-writer.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1811)

  Source: [mpack-writer.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-783) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111) · [mpack-writer.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-821) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_67770a2733cdbc24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L7047)

  **Call shape [`mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L7047):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_pop(input_writer)
  ```

  **Implementation in header:** [mpack-writer.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-719) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-719) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bdc3b3e486d7cbc8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L7052)

  **Call shape [`mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L7052):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_push(input_writer)
  ```

  **Implementation in header:** [mpack-writer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-708) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  Source: [mpack-writer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-708) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_733a67333bb950fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L7128)

  Completes an array being built.

  **Call shape [`mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L7128):**

  ```lm2
  document\binary\mpack\mpack_complete_array(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_build_array()

  </details>

  **C implementation:** [mpack-writer.c:1823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1823)

  Source: [mpack-writer.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-823) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111) · [mpack-writer.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-828) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2f54a3195e816cc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L7134)

  Completes a map being built.

  **Call shape [`mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L7134):**

  ```lm2
  document\binary\mpack\mpack_complete_map(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_build_map()

  </details>

  **C implementation:** [mpack-writer.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1819)

  Source: [mpack-writer.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-830) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111) · [mpack-writer.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-835) · [LMX adapter: document.lm2:7111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7111)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2e869dc675c38adb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5469)

  Finishes writing the given compound type.

  **Call shape [`mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5469):**

  ```lm2
  document\binary\mpack\mpack_finish_type(input_writer input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will track writes to ensure that the correct number of elements
  or bytes are written.

  This can be called with the appropriate type instead the corresponding
  mpack_finish_*() function if you want to finish a dynamic type.

  </details>

  **Implementation in header:** [mpack-writer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1082) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  Source: [mpack-writer.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1073) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462) · [mpack-writer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1082) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_614d576dd6da1bd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3606)

  **Call shape [`mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3606):**

  ```lm2
  document\binary\mpack\mpack_store_i16(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943) · [LMX adapter: document.lm2:3600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3600)

  Source: [mpack-common.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943) · [LMX adapter: document.lm2:3600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3600)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_75dca7baaf3576b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:943 (mpack: mpack_store_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943) · [LMX adapter: document.lm2:3600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3600)

- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3617)

  **Call shape [`mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3617):**

  ```lm2
  document\binary\mpack\mpack_store_i32(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944) · [LMX adapter: document.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3611)

  Source: [mpack-common.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944) · [LMX adapter: document.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3611)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e721a25d72d990e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:944 (mpack: mpack_store_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944) · [LMX adapter: document.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3611)

- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3628)

  **Call shape [`mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3628):**

  ```lm2
  document\binary\mpack\mpack_store_i64(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945) · [LMX adapter: document.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3622)

  Source: [mpack-common.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945) · [LMX adapter: document.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3622)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f13c67308d97362f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:945 (mpack: mpack_store_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945) · [LMX adapter: document.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3622)

- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3639)

  **Call shape [`mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3639):**

  ```lm2
  document\binary\mpack\mpack_store_i8(input_p input_val)
  ```

  **Implementation in header:** [mpack-common.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942) · [LMX adapter: document.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3633)

  Source: [mpack-common.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942) · [LMX adapter: document.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3633)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2596d32edeebfe11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:942 (mpack: mpack_store_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942) · [LMX adapter: document.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3633)

- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5371)

  C++ generic writers for primitive values

  **Call shape [`mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5371):**

  ```lm2
  document\binary\mpack\mpack_write(input_writer input_value)
  ```

  <details>
  <summary>Implementation in header — source variants (13)</summary>

  - [mpack-writer.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1185) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1189) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1193) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1197) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1201) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1205) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1209) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1213) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1217) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1221) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1225) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1229) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)
  - [mpack-writer.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1233) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)

  </details>

  Source: [mpack-writer.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1176) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363) · [mpack-writer.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1185) · [LMX adapter: document.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5363)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0839668df1a57fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L7088)

  Writes a boolean with value false.

  **Call shape [`mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L7088):**

  ```lm2
  document\binary\mpack\mpack_write_false(input_writer)
  ```

  **C implementation:** [mpack-writer.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-656)

  Source: [mpack-writer.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-624) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-625) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f67947729fefdee6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5302)

  Writes a 16-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5302):**

  ```lm2
  document\binary\mpack\mpack_write_i16(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-986)

  Source: [mpack-writer.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-562) · [LMX adapter: document.lm2:5295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5295) · [mpack-writer.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-563) · [LMX adapter: document.lm2:5295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5295)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e47410e655b94d05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5314)

  Writes a 32-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5314):**

  ```lm2
  document\binary\mpack\mpack_write_i32(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1008)

  Source: [mpack-writer.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-565) · [LMX adapter: document.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5307) · [mpack-writer.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-566) · [LMX adapter: document.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5307)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c1eafd5678fd8bab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5337)

  Writes a 64-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5337):**

  ```lm2
  document\binary\mpack\mpack_write_i64(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1034)

  Source: [mpack-writer.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-568) · [LMX adapter: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5330) · [mpack-writer.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-569) · [LMX adapter: document.lm2:5330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5330)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a9a9b202f7e51c5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5382)

  Writes an 8-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5382):**

  ```lm2
  document\binary\mpack\mpack_write_i8(input_writer input_value)
  ```

  **C implementation:** [mpack-writer.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-972)

  Source: [mpack-writer.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-559) · [LMX adapter: document.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5375) · [mpack-writer.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-560) · [LMX adapter: document.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5375)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0fce32f512f6b486).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L5203)

  C++ generic write for key-value pairs

  **Call shape [`mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L5203):**

  ```lm2
  document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
  ```

  <details>
  <summary>Implementation in header — source variants (13)</summary>

  - [mpack-writer.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1239) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1244) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1249) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1254) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1259) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1264) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1269) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1274) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1279) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1284) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1289) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1294) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)
  - [mpack-writer.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1299) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)

  </details>

  Source: [mpack-writer.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1237) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194) · [mpack-writer.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1239) · [LMX adapter: document.lm2:5194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5194)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b53f1222a57a609b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5358)

  Writes a timestamp.

  **Call shape [`mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5358):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-writer.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1096)

  Source: [mpack-writer.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-634) · [LMX adapter: document.lm2:5349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5349) · [mpack-writer.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-643) · [LMX adapter: document.lm2:5349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5349)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7b216b4948881c38).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5326)

  Writes a timestamp with the given number of seconds (and zero nanoseconds).

  **Call shape [`mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5326):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **Implementation in header:** [mpack-writer.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-653) · [LMX adapter: document.lm2:5319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5319)

  Source: [mpack-writer.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-645) · [LMX adapter: document.lm2:5319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5319) · [mpack-writer.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-653) · [LMX adapter: document.lm2:5319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5319)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9365c7522e4c4420).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L7100)

  Writes a boolean with value true.

  **Call shape [`mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L7100):**

  ```lm2
  document\binary\mpack\mpack_write_true(input_writer)
  ```

  **C implementation:** [mpack-writer.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-652)

  Source: [mpack-writer.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-621) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-622) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_02f008906efffc20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5266)

  Writes a string, ensuring that it is valid UTF-8.

  **Call shape [`mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5266):**

  ```lm2
  document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed.

  You should not call mpack_finish_str() after calling this; this
  performs both start and finish.

  mpack_error_invalid if the string is not valid UTF-8

  </details>

  **C implementation:** [mpack-writer.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1340)

  Source: [mpack-writer.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-861) · [LMX adapter: document.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5249) · [mpack-writer.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-872) · [LMX adapter: document.lm2:5249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5249)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6ae4f0263848e039).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L7025)

  Returns the amount of space left in the buffer. This may be reset after a write if bytes are flushed to an underlying stream.

  **Call shape [`mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L7025):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_left(input_writer)
  ```

  **Implementation in header:** [mpack-writer.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-492) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018)

  Source: [mpack-writer.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-488) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018) · [mpack-writer.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-492) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2b8976a67a745d6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L7032)

  Returns the (current) size of the buffer. This may change after a write if the flush callback changes the buffer.

  **Call shape [`mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L7032):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_size(input_writer)
  ```

  <a id="worked-capi_c65c200fe1e86757"></a>
  **LMX example · `mpack_writer_buffer_size`**

  Compare the result of `mpack_writer_buffer_size` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := document\binary\mpack\mpack_writer_buffer_size(writer)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [mpack-writer.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-500) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018)

  Source: [mpack-writer.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-496) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018) · [mpack-writer.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-500) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c65c200fe1e86757).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L7039)

  Returns the number of bytes currently stored in the buffer. This may be less than the total number of bytes written if bytes have been flushed to an underlying stream.

  **Call shape [`mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L7039):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_used(input_writer)
  ```

  **Implementation in header:** [mpack-writer.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-484) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018)

  Source: [mpack-writer.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-479) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018) · [mpack-writer.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-484) · [LMX adapter: document.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7018)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bdcb9ebc7c45162).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L7004)

  Queries the error state of the MPack writer.

  **Call shape [`mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L7004):**

  ```lm2
  document\binary\mpack\mpack_writer_error(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a writer is in an error state, you should discard all data since the
  last time the error flag was checked. The error flag cannot be cleared.

  </details>

  **Implementation in header:** [mpack-writer.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-528) · [LMX adapter: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6991)

  Source: [mpack-writer.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-522) · [LMX adapter: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6991) · [mpack-writer.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-528) · [LMX adapter: document.lm2:6991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_031ac310a99cd714).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5425)

  Places the writer in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5425):**

  ```lm2
  document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows you to externally flag errors, for example if you are validating
  data as you write it, or if you want to cancel writing in the middle of a
  document. (The writer will assert if you try to destroy it without error and
  with unclosed compound types. In this case you should flag mpack_error_data
  before destroying it.)

  If the writer is already in an error state, this call is ignored and no
  error callback is called.

  see: mpack_writer_destroy
  see: mpack_error_data

  </details>

  **C implementation:** [mpack-writer.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-363)

  Source: [mpack-writer.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-504) · [LMX adapter: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5418) · [mpack-writer.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-520) · [LMX adapter: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4faaa64440a4d631).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L7106)

  Flushes any buffered data to the underlying stream.

  **Call shape [`mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L7106):**

  ```lm2
  document\binary\mpack\mpack_writer_flush_message(input_writer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the writer is connected to a socket and you are keeping it open,
  you will want to call this after writing a message (or set of
  messages) so that the data is actually sent.

  It is not necessary to call this if you are not keeping the writer
  open afterwards. You can just call `mpack_writer_destroy()` and it
  will flush before cleaning up.

  This will assert if no flush function is assigned to the writer.

  If write tracking is enabled, this will break and flag @ref
  mpack_error_bug if the writer has any open compound types, ensuring
  that no compound types are still open. This prevents a "missing
  finish" bug from causing a never-ending message.

  </details>

  **C implementation:** [mpack-writer.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-382)

  Source: [mpack-writer.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-459) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043) · [mpack-writer.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-477) · [LMX adapter: document.lm2:7043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4028be0111232b5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5602)

  Initializes an MPack writer with the given buffer. The writer does not assume ownership of the buffer.

  **Call shape [`mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5602):**

  ```lm2
  document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Trying to write past the end of the buffer will result in mpack_error_too_big
  unless a flush function is set with mpack_writer_set_flush(). To use the data
  without flushing, call mpack_writer_buffer_used() to determine the number of
  bytes written.

  </details>

  **C implementation:** [mpack-writer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-124)

  Source: [mpack-writer.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-231) · [LMX adapter: document.lm2:5593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5593) · [mpack-writer.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-244) · [LMX adapter: document.lm2:5593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5593)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_07873768560b69d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5433)

  Initializes an MPack writer directly into an error state. Use this if you are writing a wrapper to mpack_writer_init() which can fail its setup.

  **Call shape [`mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5433):**

  ```lm2
  document\binary\mpack\mpack_writer_init_error(input_writer input_error)
  ```

  **C implementation:** [mpack-writer.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-139)

  Source: [mpack-writer.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-267) · [LMX adapter: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5418) · [mpack-writer.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-271) · [LMX adapter: document.lm2:5418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_673b615344c00b20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L5182)

  Deprecated.

  **Call shape [`mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L5182):**

  ```lm2
  document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_writer_init_filename().

  </details>

  **Implementation in header:** [mpack-writer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-287) · [LMX adapter: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5175)

  Source: [mpack-writer.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-282) · [LMX adapter: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5175) · [mpack-writer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-287) · [LMX adapter: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cbff09b5417446b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5189)

  Initializes an MPack writer that writes to a file.

  **Call shape [`mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5189):**

  ```lm2
  document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_memory if allocation fails
  mpack_error_io if the file cannot be opened

  </details>

  **C implementation:** [mpack-writer.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-350)

  Source: [mpack-writer.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-274) · [LMX adapter: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5175) · [mpack-writer.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-280) · [LMX adapter: document.lm2:5175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_13c0e4297473490b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5616)

  Initializes an MPack writer using a growable buffer.

  **Call shape [`mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5616):**

  ```lm2
  document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The data is placed in the given data pointer if and when the writer
  is destroyed without error. The data pointer is NULL during writing,
  and will remain NULL if an error occurs.

  The allocated data must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  mpack_error_memory if the buffer fails to grow when
  flushing.

  </details>

  **C implementation:** [mpack-writer.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-276)

  Source: [mpack-writer.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-247) · [LMX adapter: document.lm2:5607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5607) · [mpack-writer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-264) · [LMX adapter: document.lm2:5607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5607)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_076a676cd78471eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5588)

  Initializes an MPack writer that writes to a libc FILE. This can be used to write to stdout or stderr, or to a file opened separately.

  **Call shape [`mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5588):**

  ```lm2
  document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The writer is buffered. If you want to write other data to the FILE in
  between messages, you must flush it first.

  see: mpack_writer_flush_message

  </details>

  **C implementation:** [mpack-writer.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-329)

  Source: [mpack-writer.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-291) · [LMX adapter: document.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5577) · [mpack-writer.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-306) · [LMX adapter: document.lm2:5577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5577)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6c37617af322963d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5524)

  Sets the error function to call when an error is flagged on the writer.

  **Call shape [`mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5524):**

  ```lm2
  document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_writer_set_context() to register
  a custom pointer to pass to the error function.

  See the definition of mpack_writer_error_t for more information about
  what you can do from an error callback.

  see: mpack_writer_error_t

  </details>

  **Implementation in header:** [mpack-writer.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-433) · [LMX adapter: document.lm2:5517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5517)

  Source: [mpack-writer.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-420) · [LMX adapter: document.lm2:5517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5517) · [mpack-writer.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-433) · [LMX adapter: document.lm2:5517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5517)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fbe555075402e1db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5536)

  Sets the flush function to write out the data when the buffer is full.

  **Call shape [`mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5536):**

  ```lm2
  document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If no flush function is used, trying to write past the end of the
  buffer will result in mpack_error_too_big.

  This should normally be used with mpack_writer_set_context() to register
  a custom pointer to pass to the flush function.

  see: mpack_writer_context()

  </details>

  **C implementation:** [mpack-writer.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-147)

  Source: [mpack-writer.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-404) · [LMX adapter: document.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5529) · [mpack-writer.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-418) · [LMX adapter: document.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5529)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_97db13325372ab5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5548)

  Sets the teardown function to call when the writer is destroyed.

  **Call shape [`mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5548):**

  ```lm2
  document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_writer_set_context() to register
  a custom pointer to pass to the teardown function.

  </details>

  **Implementation in header:** [mpack-writer.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-446) · [LMX adapter: document.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5541)

  Source: [mpack-writer.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-437) · [LMX adapter: document.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5541) · [mpack-writer.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-446) · [LMX adapter: document.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5541)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_165b885842a63868).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5512)

  Sets the version of the MessagePack spec that will be generated.

  **Call shape [`mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5512):**

  ```lm2
  document\binary\mpack\mpack_writer_set_version(input_writer input_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be used to interface with older libraries that do not support
  the newest MessagePack features (such as the `str8` type.)

  note: This requires `MPACK_COMPATIBILITY`.

  </details>

  **Implementation in header:** [mpack-writer.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-376) · [LMX adapter: document.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5505)

  Source: [mpack-writer.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-368) · [LMX adapter: document.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5505) · [mpack-writer.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-376) · [LMX adapter: document.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5505)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e4fb99da4091d31b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5475)

  **Call shape [`mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5475):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
  ```

  **C implementation:** [mpack-writer.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-50)

  **Implementation in header:** [mpack-writer.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-210) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  Source: [mpack-writer.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-197) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_317809427e13ad07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5481)

  **Call shape [`mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5481):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
  ```

  **C implementation:** [mpack-writer.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-55)

  **Implementation in header:** [mpack-writer.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-214) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  Source: [mpack-writer.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-198) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f66dcbc1716a3c2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5500)

  **Call shape [`mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5500):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
  ```

  **C implementation:** [mpack-writer.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-40)

  **Implementation in header:** [mpack-writer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-201) · [LMX adapter: document.lm2:5492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5492)

  Source: [mpack-writer.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-195) · [LMX adapter: document.lm2:5492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5492)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8b2b1b22443529e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5487)

  **Call shape [`mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5487):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
  ```

  **C implementation:** [mpack-writer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-45)

  **Implementation in header:** [mpack-writer.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-206) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  Source: [mpack-writer.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-196) · [LMX adapter: document.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5462)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b4691253f72c131).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L8369)

  Encode a single protocol buffers message from C structure into a stream. Returns true on success, false on any failure. The actual struct pointed to by src_struct must match the description in fields. All required fields in the struct are assumed to have been filled in.

  **Call shape [`pb_encode`](../../docs/core_catalog/bindings/document.lm2#L8369):**

  ```lm2
  document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example usage:
  MyMessage msg = {};
  uint8_t buffer[64];
  pb_ostream_t stream;

  msg.field1 = 42;
  stream = pb_ostream_from_buffer(buffer, sizeof(buffer));
  pb_encode(&stream, MyMessage_fields, &msg);

  ******************
  Encode all fields *
  *******************

  </details>

  **C implementation:** [pb_encode.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-521)

  Source: [pb_encode.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-517) · [pb_encode.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-63) · [LMX adapter: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_33f10b4ea11fed0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:77 (nanopb: pb_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-77) · [LMX adapter: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)

- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L8402)

  Extended version of pb_encode, with several options to control the encoding process:

  **Call shape [`pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L8402):**

  ```lm2
  document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PB_ENCODE_DELIMITED:      Prepend the length of message as a varint.
  Corresponds to writeDelimitedTo() in Google's
  protobuf API.

  PB_ENCODE_NULLTERMINATED: Append a null byte to the message for termination.
  NOTE: This behaviour is not supported in most other
  protobuf implementations, so PB_ENCODE_DELIMITED
  is a better option for compatibility.

  </details>

  **C implementation:** [pb_encode.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-545)

  Source: [pb_encode.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-79) · [LMX adapter: document.lm2:8387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8387) · [pb_encode.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-93) · [LMX adapter: document.lm2:8387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8387)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_fd5681b3d8d2645f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:93 (nanopb: pb_encode_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-93) · [LMX adapter: document.lm2:8387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8387)

- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L8249)

  Encode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

  **Call shape [`pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L8249):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
  ```

  **C implementation:** [pb_encode.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-646)

  Source: [pb_encode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-168) · [LMX adapter: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240) · [pb_encode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-170) · [LMX adapter: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_21725e27a32d82e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:170 (nanopb: pb_encode_fixed32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-170) · [LMX adapter: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)

- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L8257)

  Encode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

  **Call shape [`pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L8257):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
  ```

  **C implementation:** [pb_encode.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-663)

  Source: [pb_encode.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-173) · [LMX adapter: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240) · [pb_encode.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-175) · [LMX adapter: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_88816a066ece8c87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:175 (nanopb: pb_encode_fixed64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-175) · [LMX adapter: document.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)

- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L8382)

  Encode a submessage field. You need to pass the pb_field_t array and pointer to struct, just like with pb_encode(). This internally encodes the submessage twice, first to calculate message size and then to actually write it out.

  **Call shape [`pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L8382):**

  ```lm2
  document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
  ```

  **C implementation:** [pb_encode.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-733)

  Source: [pb_encode.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-184) · [LMX adapter: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354) · [pb_encode.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-189) · [LMX adapter: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_59ee3ef668f7aa1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:189 (nanopb: pb_encode_submessage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-189) · [LMX adapter: document.lm2:8354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)

- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L8433)

  Encode the message to get the size of the encoded data, but do not store the data.

  **Call shape [`pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L8433):**

  ```lm2
  document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
  ```

  **C implementation:** [pb_encode.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-566)

  Source: [pb_encode.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-99) · [LMX adapter: document.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8421) · [pb_encode.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-101) · [LMX adapter: document.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_2c2de848b28f8979).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:101 (nanopb: pb_get_encoded_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-101) · [LMX adapter: document.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8421)

- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L8319)

  Function to write into a pb_ostream_t stream. You can use this if you need to append or prepend some custom headers to the message.

  **Call shape [`pb_write`](../../docs/core_catalog/bindings/document.lm2#L8319):**

  ```lm2
  document\binary\nanopb\pb_write(input_stream input_buf input_count)
  ```

  **C implementation:** [pb_encode.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-93)

  Source: [pb_encode.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-131) · [LMX adapter: document.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8307) · [pb_encode.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-134) · [LMX adapter: document.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8307)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_7cbc287123f968c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:134 (nanopb: pb_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-134) · [LMX adapter: document.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8307)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
