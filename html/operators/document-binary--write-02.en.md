# Encoding and writing — 2

Encoding and writing — the CMP, MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L644) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2566) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L7597) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-write"></a>
## Encoding and writing

An encoder writes values and container boundaries in sequence. Close each array or map, then finish encoding and obtain the actual output byte range.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `size`, `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L1835)

  Writes a map to the backend.

  **Call shape [`cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L1835):**

  ```lm2
  document\binary\cmp\cmp_write_map(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1335)

  Source: [cmp.h:223](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L223) · [cmp.h:224](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_587d1535266d2638).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)

- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1778)

  **Call shape [`cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1778):**

  ```lm2
  document\binary\cmp\cmp_write_map16(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1309)

  Source: [cmp.h:443](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_24493c349a6ed228).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_map16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)

- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L1841)

  **Call shape [`cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L1841):**

  ```lm2
  document\binary\cmp\cmp_write_map32(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1322)

  Source: [cmp.h:444](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_dd7be8ae41042fa6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_map32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)

- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L6786)

  Finishes writing an array.

  **Call shape [`mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L6786):**

  ```lm2
  document\binary\mpack\mpack_finish_array(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-742)

  Source: [mpack-writer.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L731) · [mpack-writer.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L742)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d71cbb29de71125c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L6804)

  Finishes writing a map.

  **Call shape [`mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L6804):**

  ```lm2
  document\binary\mpack\mpack_finish_map(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-758)

  Source: [mpack-writer.h:747](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L747) · [mpack-writer.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L758)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9e61dcedef2fc997).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5423)

  Opens an array.

  **Call shape [`mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5423):**

  ```lm2
  document\binary\mpack\mpack_start_array(input_writer input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1143)

  Source: [mpack-writer.h:676](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L676) · [mpack-writer.h:688](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb45552f692c8c72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5438)

  Opens a map.

  **Call shape [`mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5438):**

  ```lm2
  document\binary\mpack\mpack_start_map(input_writer input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1150)

  Source: [mpack-writer.h:690](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L690) · [mpack-writer.h:706](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bd2f290699c30e4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `writer`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `b`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L851)

  **Call shape [`cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L851):**

  ```lm2
  document\binary\cmp\cmp_write_float(input_ctx input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-941)

  Source: [cmp.h:418](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_03a5dad719bd7c3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)

- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L888)

  Writes a signed integer to the backend

  **Call shape [`cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L888):**

  ```lm2
  document\binary\cmp\cmp_write_integer(input_ctx input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-874)

  Source: [cmp.h:150](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L150) · [cmp.h:151](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c92bc0c0b3b53402).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_integer](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)

- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L863)

  **Call shape [`cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L863):**

  ```lm2
  document\binary\cmp\cmp_write_s16(input_ctx input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-847)

  Source: [cmp.h:407](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1fbec8cea52790c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)

- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L875)

  **Call shape [`cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L875):**

  ```lm2
  document\binary\cmp\cmp_write_s32(input_ctx input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-856)

  Source: [cmp.h:408](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_25953c1b0b0d750b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)

- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L899)

  **Call shape [`cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L899):**

  ```lm2
  document\binary\cmp\cmp_write_s64(input_ctx input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-865)

  Source: [cmp.h:409](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3d24718fc35f3030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)

- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L917)

  **Call shape [`cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L917):**

  ```lm2
  document\binary\cmp\cmp_write_s8(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-840)

  Source: [cmp.h:406](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_50867ca57f36e0f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)

- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1755)

  **Call shape [`cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1755):**

  ```lm2
  document\binary\cmp\cmp_write_u16(input_ctx input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-900)

  Source: [cmp.h:413](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_58d3858325613e12).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)

- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1796)

  **Call shape [`cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1796):**

  ```lm2
  document\binary\cmp\cmp_write_u32(input_ctx input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-909)

  Source: [cmp.h:414](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_21fdd4ba2f3b4552).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)

- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L1876)

  **Call shape [`cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L1876):**

  ```lm2
  document\binary\cmp\cmp_write_u64(input_ctx input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-918)

  Source: [cmp.h:415](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_043abc8fada47c4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)

- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L1919)

  **Call shape [`cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L1919):**

  ```lm2
  document\binary\cmp\cmp_write_u8(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-893)

  Source: [cmp.h:412](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cb8543a1759378ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)

- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L1902)

  Writes an unsigned char's value to the backend as a boolean. This is useful if you are using a different boolean type in your application.

  **Call shape [`cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L1902):**

  ```lm2
  document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1013)

  Source: [cmp.h:176](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L176) · [cmp.h:180](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ddda511c45fb181c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u8_as_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)

- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1888)

  Writes an unsigned integer to the backend

  **Call shape [`cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1888):**

  ```lm2
  document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-927)

  Source: [cmp.h:153](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L153) · [cmp.h:154](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_5ad8b72c153de5cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)

- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3483)

  **Call shape [`mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3483):**

  ```lm2
  document\binary\mpack\mpack_print_append(input_print input_data input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-708)

  Source: [mpack-common.h:728](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_09c5fbd06acc061d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_print_append](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)

- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3470)

  **Call shape [`mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3470):**

  ```lm2
  document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730)

  Source: [mpack-common.h:730](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_efe7902cc6c20e57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_print_append_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)

- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3360)

  **Call shape [`mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3360):**

  ```lm2
  document\binary\mpack\mpack_store_double(input_p input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986)

  Source: [mpack-common.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_29274a4e3c6cc227).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)

- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3371)

  **Call shape [`mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3371):**

  ```lm2
  document\binary\mpack\mpack_store_float(input_p input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974)

  Source: [mpack-common.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25aa60895af49d20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)

- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L3426)

  **Call shape [`mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L3426):**

  ```lm2
  document\binary\mpack\mpack_store_u16(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897)

  Source: [mpack-common.h:897](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ba6a49ea38e2fdb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)

- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L3437)

  **Call shape [`mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L3437):**

  ```lm2
  document\binary\mpack\mpack_store_u32(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908)

  Source: [mpack-common.h:908](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4a1f90953d74d6e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)

- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L3448)

  **Call shape [`mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L3448):**

  ```lm2
  document\binary\mpack\mpack_store_u64(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921)

  Source: [mpack-common.h:921](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1353552cf7bf3d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)

- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L3459)

  **Call shape [`mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L3459):**

  ```lm2
  document\binary\mpack\mpack_store_u8(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892)

  Source: [mpack-common.h:892](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2020525d38ffc6af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)

- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5332)

  Writes a boolean.

  **Call shape [`mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5332):**

  ```lm2
  document\binary\mpack\mpack_write_bool(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-648)

  Source: [mpack-writer.h:618](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L618) · [mpack-writer.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_835683f852b2a7d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5050)

  Writes a double.

  **Call shape [`mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5050):**

  ```lm2
  document\binary\mpack\mpack_write_double(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1084)

  Source: [mpack-writer.h:611](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L611) · [mpack-writer.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7442950fa35fd528).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5062)

  Writes a float.

  **Call shape [`mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5062):**

  ```lm2
  document\binary\mpack\mpack_write_float(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1072)

  Source: [mpack-writer.h:603](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L603) · [mpack-writer.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3e6baab94dd58df6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5116)

  Writes an integer in the most efficient packing available.

  **Call shape [`mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5116):**

  ```lm2
  document\binary\mpack\mpack_write_int(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-572)

  Source: [mpack-writer.h:571](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L571) · [mpack-writer.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0bd2ec2bd48cd56d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5480)

  Writes a double from a raw uint64_t.

  **Call shape [`mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5480):**

  ```lm2
  document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1089)

  Source: [mpack-writer.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L614) · [mpack-writer.h:615](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c7f5cd4217023529).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5457)

  Writes a float from a raw uint32_t.

  **Call shape [`mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5457):**

  ```lm2
  document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1077)

  Source: [mpack-writer.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L606) · [mpack-writer.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cfb729cd54ec5cb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5411)

  Writes an 16-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5411):**

  ```lm2
  document\binary\mpack\mpack_write_u16(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-924)

  Source: [mpack-writer.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L579) · [mpack-writer.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d89ddcc75333315a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5468)

  Writes an 32-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5468):**

  ```lm2
  document\binary\mpack\mpack_write_u32(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-939)

  Source: [mpack-writer.h:582](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L582) · [mpack-writer.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2b697484f272de59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5491)

  Writes an 64-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5491):**

  ```lm2
  document\binary\mpack\mpack_write_u64(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-956)

  Source: [mpack-writer.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L585) · [mpack-writer.h:586](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2b40115b7786d8fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5510)

  Writes an 8-bit unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5510):**

  ```lm2
  document\binary\mpack\mpack_write_u8(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-911)

  Source: [mpack-writer.h:576](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L576) · [mpack-writer.h:577](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b442bbd42e269639).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5498)

  Writes an unsigned integer in the most efficient packing available.

  **Call shape [`mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5498):**

  ```lm2
  document\binary\mpack\mpack_write_uint(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-589)

  Source: [mpack-writer.h:588](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L588) · [mpack-writer.h:589](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93efe0fac0270d80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L7979)

  Encode a float value so that it appears like a double in the encoded message.

  **Call shape [`pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L7979):**

  ```lm2
  document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-964)

  Source: [pb_encode.h:179](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L179) · [pb_encode.h:181](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_4d8e57d91903814f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_float_as_double](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)

- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L7992)

  Encode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

  **Call shape [`pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L7992):**

  ```lm2
  document\binary\nanopb\pb_encode_svarint(input_stream input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-634)

  Source: [pb_encode.h:157](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L157) · [pb_encode.h:160](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_80b46ca6f04d3e98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_svarint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)

- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L8109)

  Encode an integer in the varint format. This works for bool, enum, int32, int64, uint32 and uint64 field types.

  **Call shape [`pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L8109):**

  ```lm2
  document\binary\nanopb\pb_encode_varint(input_stream input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-616)

  Source: [pb_encode.h:149](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L149) · [pb_encode.h:152](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_c147d1fb808842eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_varint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)

<a id="example-capi_c147d1fb808842eb"></a>
#### Call template: `document\binary\pb_encode_varint`

Encode the unsigned integer 150 as a two-byte Protocol Buffers varint.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\binary\nanopb\pb_ostream_t: stream
        uint64_t: value
        return: native_bool
        run:
            return: document\binary\pb_encode_varint(stream value)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `stream` | A writable pb_ostream_t created with pb_ostream_from_buffer over a live two-byte output buffer, reset before each test. |
| `value` | `150` — Unsigned integer to encode. |

Conditions of this example:

- Keep stream and buffer alive through the call and verify bytes_written = 2 and output bytes [150, 1] after successful encoding.

The check expects the native result: `1`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the bytes produced in stream. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[150, 1]` |
| Read the actual stream bytes_written field after encoding. | `2` |

[LMX example](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L58) · [LMX test](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L84)

Test execution status: `NOT_RUN`.

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `buffer` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L934)

  **Call shape [`cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L934):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1432)

  Source: [cmp.h:454](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b4e503628c013b0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)

- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L940)

  **Call shape [`cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L940):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1344)

  Source: [cmp.h:446](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ba41197947096747).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext1_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)

- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L986)

  **Call shape [`cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L986):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1377)

  Source: [cmp.h:449](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2a800ce247d9cbdc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext2](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)

- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L946)

  **Call shape [`cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L946):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1366)

  Source: [cmp.h:448](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7af59ec3d236ee05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext2_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)

- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L993)

  **Call shape [`cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L993):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1399)

  Source: [cmp.h:451](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_bbaa73d8af176a04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)

- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L952)

  **Call shape [`cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L952):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1388)

  Source: [cmp.h:450](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f799e18d25c89f2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext4_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)

- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1000)

  **Call shape [`cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1000):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1421)

  Source: [cmp.h:453](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d4609ac2e34c47af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)

- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L958)

  **Call shape [`cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L958):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1410)

  Source: [cmp.h:452](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1a28b87a4ad856e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)

- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L763)

  **Call shape [`cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L763):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1028)

  Source: [cmp.h:423](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_4d65966295a18e77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixstr](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)

- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L1954)

  **Call shape [`cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L1954):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1020)

  Source: [cmp.h:422](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_cee901a9b04e0b15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixstr_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)

- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2202)

  Writes NULL to the backend

  **Call shape [`cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2202):**

  ```lm2
  document\binary\cmp\cmp_write_nil(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-994)

  Source: [cmp.h:164](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L164) · [cmp.h:165](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8a6b8dfd0594c33f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)

- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L732)

  Writes a string to the backend; according to the MessagePack spec, this must be encoded using UTF-8, but CMP leaves that job up to the programmer.

  **Call shape [`cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L732):**

  ```lm2
  document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1141)

  Source: [cmp.h:182](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L182) · [cmp.h:186](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d98cbbd83f8b4c6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)

- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L716)

  **Call shape [`cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L716):**

  ```lm2
  document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1080)

  Source: [cmp.h:427](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_82f40d3ba4b38e2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)

- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1784)

  **Call shape [`cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1784):**

  ```lm2
  document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1067)

  Source: [cmp.h:426](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9345929c8d49aee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)

- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L739)

  **Call shape [`cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L739):**

  ```lm2
  document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1107)

  Source: [cmp.h:429](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3313000eb1c39f14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)

- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L1847)

  **Call shape [`cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L1847):**

  ```lm2
  document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1094)

  Source: [cmp.h:428](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9b05a96305eddb4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)

- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L770)

  **Call shape [`cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L770):**

  ```lm2
  document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1053)

  Source: [cmp.h:425](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c63e11c28651fd46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)

- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L1960)

  **Call shape [`cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L1960):**

  ```lm2
  document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1042)

  Source: [cmp.h:424](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_8096cbc1ca38e988).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)

- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L1855)

  Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

  **Call shape [`cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L1855):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1121)

  Source: [cmp.h:196](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L196) · [cmp.h:200](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_43010949c1792447).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)

- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L1864)

  Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

  **Call shape [`cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L1864):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1132)

  Source: [cmp.h:202](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L202) · [cmp.h:209](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1eeba44b5b193d99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str_marker_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)

- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L749)

  Writes a string to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

  **Call shape [`cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L749):**

  ```lm2
  document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1152)

  Source: [cmp.h:188](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L188) · [cmp.h:194](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_49aca786596f7d3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)

- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L6792)

  Finishes writing a binary blob.

  **Call shape [`mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L6792):**

  ```lm2
  document\binary\mpack\mpack_finish_bin(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1050)

  Source: [mpack-writer.h:1039](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1039) · [mpack-writer.h:1050](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1050)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7ccd7367ff5cd067).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L6798)

  Finishes writing an extended type binary data blob.

  **Call shape [`mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L6798):**

  ```lm2
  document\binary\mpack\mpack_finish_ext(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1068)

  Source: [mpack-writer.h:1055](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1055) · [mpack-writer.h:1068](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2a8809877d0dec24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L6810)

  Finishes writing a string.

  **Call shape [`mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L6810):**

  ```lm2
  document\binary\mpack\mpack_finish_str(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1035)

  Source: [mpack-writer.h:1024](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1024) · [mpack-writer.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1035)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b51951e7af6ef4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5431)

  Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.

  **Call shape [`mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5431):**

  ```lm2
  document\binary\mpack\mpack_start_bin(input_writer input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1202)

  Source: [mpack-writer.h:979](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L979) · [mpack-writer.h:984](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ff07501cb1ac410a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5185)

  Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.

  **Call shape [`mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5185):**

  ```lm2
  document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1209)

  Source: [mpack-writer.h:987](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L987) · [mpack-writer.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L997)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e3ccc3e330654e04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5446)

  Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.

  **Call shape [`mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5446):**

  ```lm2
  document\binary\mpack\mpack_start_str(input_writer input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1196)

  Source: [mpack-writer.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L966) · [mpack-writer.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bb8280610c50e2db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5017)

  Writes a binary blob.

  **Call shape [`mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5017):**

  ```lm2
  document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1303)

  Source: [mpack-writer.h:930](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L930) · [mpack-writer.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41bdf82b81018ad8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5003)

  Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.

  **Call shape [`mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5003):**

  ```lm2
  document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1319)

  Source: [mpack-writer.h:1000](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1000) · [mpack-writer.h:1022](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_82bdb2ab5af035be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L4920)

  Writes a null-terminated string. (The null-terminator is not written.)

  **Call shape [`mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L4920):**

  ```lm2
  document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1325)

  Source: [mpack-writer.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L874) · [mpack-writer.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b07f3659922b6d07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4928)

  Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)

  **Call shape [`mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4928):**

  ```lm2
  document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1333)

  Source: [mpack-writer.h:887](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L887) · [mpack-writer.h:899](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7fa961f4f87b4eae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5170)

  Writes an extension type.

  **Call shape [`mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5170):**

  ```lm2
  document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1311)

  Source: [mpack-writer.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L941) · [mpack-writer.h:954](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L954)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2229d4f1c281bfe2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L6822)

  Writes a nil.

  **Call shape [`mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L6822):**

  ```lm2
  document\binary\mpack\mpack_write_nil(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-644)

  Source: [mpack-writer.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L627) · [mpack-writer.h:628](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cefc3dba276d9ec8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L4989)

  Write a pre-encoded messagepack object

  **Call shape [`mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L4989):**

  ```lm2
  document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-660)

  Source: [mpack-writer.h:630](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L630) · [mpack-writer.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_23fd96a6c4aba9f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5030)

  Writes a string.

  **Call shape [`mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5030):**

  ```lm2
  document\binary\mpack\mpack_write_str(input_writer input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1248)

  Source: [mpack-writer.c:1244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.c#L1244) · [mpack-writer.h:846](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L846)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1fa06c4dd09eba00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5217)

  Writes a MessagePack object header (an MPack Tag.)

  **Call shape [`mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5217):**

  ```lm2
  document\binary\mpack\mpack_write_tag(input_writer input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-592)

  Source: [mpack-writer.h:532](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L532) · [mpack-writer.h:548](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41db42b324b84b29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5229)

  Writes a timestamp.

  **Call shape [`mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5229):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-662)

  Source: [mpack-writer.h:657](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L657) · [mpack-writer.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c315c6bcdba2c294).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4935)

  Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)

  **Call shape [`mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4935):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1349)

  Source: [mpack-writer.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L901) · [mpack-writer.h:913](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L913)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4dad4c2af4a596f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4943)

  Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)

  **Call shape [`mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4943):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1359)

  Source: [mpack-writer.h:915](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L915) · [mpack-writer.h:928](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L928)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f3f8c85f230e598b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L6742)

  Returns the custom context for writer callbacks.

  **Call shape [`mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L6742):**

  ```lm2
  document\binary\mpack\mpack_writer_context(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-400)

  Source: [mpack-writer.h:394](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L394) · [mpack-writer.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ab9d21f22d7f79c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6726)

  Cleans up the MPack writer, flushing and closing the underlying stream, if any. Returns the final error state of the writer.

  **Call shape [`mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6726):**

  ```lm2
  document\binary\mpack\mpack_writer_destroy(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-531)

  Source: [mpack-writer.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L330) · [mpack-writer.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1feed7fdf766ac83).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5344)

  Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.

  **Call shape [`mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5344):**

  ```lm2
  document\binary\mpack\mpack_writer_set_context(input_writer input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-390)

  Source: [mpack-writer.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L381) · [mpack-writer.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8bf1978dceba90f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5399)

  **Call shape [`mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5399):**

  ```lm2
  document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-60)

  **Implementation in header:** [mpack-writer.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-218)

  Source: [mpack-writer.h:199](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93abca2121690913).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L8038)

  Encode a string or bytes type field. For strings, pass strlen(s) as size.

  **Call shape [`pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L8038):**

  ```lm2
  document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-725)

  Source: [pb_encode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L165) · [pb_encode.h:166](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_485f0b4ddeac7324).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_string](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)

- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L8008)

  Encode field header by manually specifying wire type. You need to use this if you want to write out packed arrays from a callback field.

  **Call shape [`pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L8008):**

  ```lm2
  document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-684)

  Source: [pb_encode.h:145](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L145) · [pb_encode.h:147](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_a54e4a7cd9436da1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_tag](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)

- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L8052)

  Encode field header based on type and field number defined in the field structure. Call this from the callback before writing out field contents.

  **Call shape [`pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L8052):**

  ```lm2
  document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-690)

  Source: [pb_encode.h:141](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L141) · [pb_encode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_cc645e2bce8325eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_tag_for_field](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)

- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7697)

  Create an output stream for writing into a memory buffer. The number of bytes written can be found in stream.bytes_written after encoding the message.

  **Call shape [`pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7697):**

  ```lm2
  document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-72)

  Source: [pb_encode.h:107](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L107) · [pb_encode.h:114](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_8176051447849d37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_ostream_from_buffer](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L1948)

  **Call shape [`cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L1948):**

  ```lm2
  document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1301)

  Source: [cmp.h:442](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_36a44cbd4e0e9502).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixmap](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)

- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L911)

  **Call shape [`cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L911):**

  ```lm2
  document\binary\cmp\cmp_write_nfix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-822)

  Source: [cmp.h:403](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d96adb997b6fc456).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_nfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)

- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1229)

  Writes an object to the backend

  **Call shape [`cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1229):**

  ```lm2
  document\binary\cmp\cmp_write_object(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1577)

  Source: [cmp.h:236](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L236) · [cmp.h:237](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d9ddecef8467c90d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)

- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1237)

  Writes an object to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries.

  **Call shape [`cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1237):**

  ```lm2
  document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1671)

  Source: [cmp.h:239](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L239) · [cmp.h:244](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_48b11c380099c404).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_object_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)

- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L1913)

  **Call shape [`cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L1913):**

  ```lm2
  document\binary\cmp\cmp_write_pfix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-814)

  Source: [cmp.h:402](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_eedd40dad7a83583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_pfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)

- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L923)

  **Call shape [`cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L923):**

  ```lm2
  document\binary\cmp\cmp_write_sfix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-830)

  Source: [cmp.h:405](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_c8ff0112bfdd724f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_sfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)

- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2208)

  Writes true to the backend

  **Call shape [`cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2208):**

  ```lm2
  document\binary\cmp\cmp_write_true(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-998)

  Source: [cmp.h:167](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L167) · [cmp.h:168](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b8a09e70b3398efd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_true](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)

- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L1925)

  **Call shape [`cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L1925):**

  ```lm2
  document\binary\cmp\cmp_write_ufix(input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-889)

  Source: [cmp.h:411](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_2ac5310d4e9e3df0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ufix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)

- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L6844)

  Starts building an array.

  **Call shape [`mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L6844):**

  ```lm2
  document\binary\mpack\mpack_build_array(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1815)

  Source: [mpack-writer.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L763) · [mpack-writer.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f5fd06cbe309516).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L6850)

  Starts building a map.

  **Call shape [`mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L6850):**

  ```lm2
  document\binary\mpack\mpack_build_map(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1811)

  Source: [mpack-writer.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L783) · [mpack-writer.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L821)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_67770a2733cdbc24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L6775)

  **Call shape [`mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L6775):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_pop(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-719)

  Source: [mpack-writer.h:719](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bdc3b3e486d7cbc8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L6780)

  **Call shape [`mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L6780):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_push(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-708)

  Source: [mpack-writer.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_733a67333bb950fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L6856)

  Completes an array being built.

  **Call shape [`mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L6856):**

  ```lm2
  document\binary\mpack\mpack_complete_array(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1823)

  Source: [mpack-writer.h:823](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L823) · [mpack-writer.h:828](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L828)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2f54a3195e816cc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L6862)

  Completes a map being built.

  **Call shape [`mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L6862):**

  ```lm2
  document\binary\mpack\mpack_complete_map(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1819)

  Source: [mpack-writer.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L830) · [mpack-writer.h:835](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2e869dc675c38adb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5241)

  Finishes writing the given compound type.

  **Call shape [`mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5241):**

  ```lm2
  document\binary\mpack\mpack_finish_type(input_writer input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1082)

  Source: [mpack-writer.h:1073](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1073) · [mpack-writer.h:1082](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1082)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_614d576dd6da1bd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3382)

  **Call shape [`mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3382):**

  ```lm2
  document\binary\mpack\mpack_store_i16(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943)

  Source: [mpack-common.h:943](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_75dca7baaf3576b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)

- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3393)

  **Call shape [`mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3393):**

  ```lm2
  document\binary\mpack\mpack_store_i32(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944)

  Source: [mpack-common.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e721a25d72d990e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)

- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3404)

  **Call shape [`mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3404):**

  ```lm2
  document\binary\mpack\mpack_store_i64(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945)

  Source: [mpack-common.h:945](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f13c67308d97362f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)

- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3415)

  **Call shape [`mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3415):**

  ```lm2
  document\binary\mpack\mpack_store_i8(input_p input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942)

  Source: [mpack-common.h:942](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2596d32edeebfe11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)

- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5143)

  C++ generic writers for primitive values

  **Call shape [`mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5143):**

  ```lm2
  document\binary\mpack\mpack_write(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [mpack-writer.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1185) · [mpack-writer.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1189) · [mpack-writer.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1193) · [mpack-writer.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1197) · [mpack-writer.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1201) · [mpack-writer.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1205) · [mpack-writer.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1209) · [mpack-writer.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1213) · [mpack-writer.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1217) · [mpack-writer.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1221) · [mpack-writer.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1225) · [mpack-writer.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1229) · [mpack-writer.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1233)

  Source: [mpack-writer.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1176) · [mpack-writer.h:1185](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1185)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0839668df1a57fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L6816)

  Writes a boolean with value false.

  **Call shape [`mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L6816):**

  ```lm2
  document\binary\mpack\mpack_write_false(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-656)

  Source: [mpack-writer.h:624](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L624) · [mpack-writer.h:625](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f67947729fefdee6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5074)

  Writes a 16-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5074):**

  ```lm2
  document\binary\mpack\mpack_write_i16(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-986)

  Source: [mpack-writer.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L562) · [mpack-writer.h:563](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e47410e655b94d05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5086)

  Writes a 32-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5086):**

  ```lm2
  document\binary\mpack\mpack_write_i32(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1008)

  Source: [mpack-writer.h:565](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L565) · [mpack-writer.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c1eafd5678fd8bab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5109)

  Writes a 64-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5109):**

  ```lm2
  document\binary\mpack\mpack_write_i64(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1034)

  Source: [mpack-writer.h:568](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L568) · [mpack-writer.h:569](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a9a9b202f7e51c5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5154)

  Writes an 8-bit integer in the most efficient packing available.

  **Call shape [`mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5154):**

  ```lm2
  document\binary\mpack\mpack_write_i8(input_writer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-972)

  Source: [mpack-writer.h:559](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L559) · [mpack-writer.h:560](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0fce32f512f6b486).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L4975)

  C++ generic write for key-value pairs

  **Call shape [`mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L4975):**

  ```lm2
  document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [mpack-writer.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1239) · [mpack-writer.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1244) · [mpack-writer.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1249) · [mpack-writer.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1254) · [mpack-writer.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1259) · [mpack-writer.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1264) · [mpack-writer.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1269) · [mpack-writer.h:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1274) · [mpack-writer.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1279) · [mpack-writer.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1284) · [mpack-writer.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1289) · [mpack-writer.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1294) · [mpack-writer.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1299)

  Source: [mpack-writer.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1237) · [mpack-writer.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1239)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b53f1222a57a609b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5130)

  Writes a timestamp.

  **Call shape [`mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5130):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1096)

  Source: [mpack-writer.h:634](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L634) · [mpack-writer.h:643](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7b216b4948881c38).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5098)

  Writes a timestamp with the given number of seconds (and zero nanoseconds).

  **Call shape [`mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5098):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-653)

  Source: [mpack-writer.h:645](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L645) · [mpack-writer.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9365c7522e4c4420).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L6828)

  Writes a boolean with value true.

  **Call shape [`mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L6828):**

  ```lm2
  document\binary\mpack\mpack_write_true(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-652)

  Source: [mpack-writer.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L621) · [mpack-writer.h:622](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_02f008906efffc20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5038)

  Writes a string, ensuring that it is valid UTF-8.

  **Call shape [`mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5038):**

  ```lm2
  document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1340)

  Source: [mpack-writer.h:861](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L861) · [mpack-writer.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6ae4f0263848e039).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L6753)

  Returns the amount of space left in the buffer. This may be reset after a write if bytes are flushed to an underlying stream.

  **Call shape [`mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L6753):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_left(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-492)

  Source: [mpack-writer.h:488](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L488) · [mpack-writer.h:492](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2b8976a67a745d6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L6760)

  Returns the (current) size of the buffer. This may change after a write if the flush callback changes the buffer.

  **Call shape [`mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L6760):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_size(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-500)

  Source: [mpack-writer.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L496) · [mpack-writer.h:500](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c65c200fe1e86757).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L6767)

  Returns the number of bytes currently stored in the buffer. This may be less than the total number of bytes written if bytes have been flushed to an underlying stream.

  **Call shape [`mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L6767):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_used(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-484)

  Source: [mpack-writer.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L479) · [mpack-writer.h:484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bdcb9ebc7c45162).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L6732)

  Queries the error state of the MPack writer.

  **Call shape [`mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L6732):**

  ```lm2
  document\binary\mpack\mpack_writer_error(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-528)

  Source: [mpack-writer.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L522) · [mpack-writer.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_031ac310a99cd714).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5197)

  Places the writer in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5197):**

  ```lm2
  document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-363)

  Source: [mpack-writer.h:504](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L504) · [mpack-writer.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4faaa64440a4d631).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L6834)

  Flushes any buffered data to the underlying stream.

  **Call shape [`mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L6834):**

  ```lm2
  document\binary\mpack\mpack_writer_flush_message(input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-382)

  Source: [mpack-writer.h:459](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L459) · [mpack-writer.h:477](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4028be0111232b5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5374)

  Initializes an MPack writer with the given buffer. The writer does not assume ownership of the buffer.

  **Call shape [`mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5374):**

  ```lm2
  document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-124)

  Source: [mpack-writer.h:231](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L231) · [mpack-writer.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_07873768560b69d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5205)

  Initializes an MPack writer directly into an error state. Use this if you are writing a wrapper to mpack_writer_init() which can fail its setup.

  **Call shape [`mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5205):**

  ```lm2
  document\binary\mpack\mpack_writer_init_error(input_writer input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-139)

  Source: [mpack-writer.h:267](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L267) · [mpack-writer.h:271](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_673b615344c00b20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L4954)

  Deprecated.

  **Call shape [`mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L4954):**

  ```lm2
  document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-287)

  Source: [mpack-writer.h:282](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L282) · [mpack-writer.h:287](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cbff09b5417446b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L4961)

  Initializes an MPack writer that writes to a file.

  **Call shape [`mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L4961):**

  ```lm2
  document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-350)

  Source: [mpack-writer.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L274) · [mpack-writer.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_13c0e4297473490b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5388)

  Initializes an MPack writer using a growable buffer.

  **Call shape [`mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5388):**

  ```lm2
  document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-276)

  Source: [mpack-writer.h:247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L247) · [mpack-writer.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_076a676cd78471eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5360)

  Initializes an MPack writer that writes to a libc FILE. This can be used to write to stdout or stderr, or to a file opened separately.

  **Call shape [`mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5360):**

  ```lm2
  document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-329)

  Source: [mpack-writer.h:291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L291) · [mpack-writer.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6c37617af322963d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5296)

  Sets the error function to call when an error is flagged on the writer.

  **Call shape [`mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5296):**

  ```lm2
  document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-433)

  Source: [mpack-writer.h:420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L420) · [mpack-writer.h:433](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fbe555075402e1db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5308)

  Sets the flush function to write out the data when the buffer is full.

  **Call shape [`mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5308):**

  ```lm2
  document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-147)

  Source: [mpack-writer.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L404) · [mpack-writer.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_97db13325372ab5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5320)

  Sets the teardown function to call when the writer is destroyed.

  **Call shape [`mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5320):**

  ```lm2
  document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-446)

  Source: [mpack-writer.h:437](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L437) · [mpack-writer.h:446](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_165b885842a63868).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5284)

  Sets the version of the MessagePack spec that will be generated.

  **Call shape [`mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5284):**

  ```lm2
  document\binary\mpack\mpack_writer_set_version(input_writer input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-writer.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-376)

  Source: [mpack-writer.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L368) · [mpack-writer.h:376](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e4fb99da4091d31b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5247)

  **Call shape [`mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5247):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-50)

  **Implementation in header:** [mpack-writer.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-210)

  Source: [mpack-writer.h:197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_317809427e13ad07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5253)

  **Call shape [`mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5253):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-55)

  **Implementation in header:** [mpack-writer.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-214)

  Source: [mpack-writer.h:198](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f66dcbc1716a3c2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5272)

  **Call shape [`mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5272):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-40)

  **Implementation in header:** [mpack-writer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-201)

  Source: [mpack-writer.h:195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8b2b1b22443529e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5259)

  **Call shape [`mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5259):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-writer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-45)

  **Implementation in header:** [mpack-writer.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-206)

  Source: [mpack-writer.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b4691253f72c131).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L8069)

  Encode a single protocol buffers message from C structure into a stream. Returns true on success, false on any failure. The actual struct pointed to by src_struct must match the description in fields. All required fields in the struct are assumed to have been filled in.

  **Call shape [`pb_encode`](../../docs/core_catalog/bindings/document.lm2#L8069):**

  ```lm2
  document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-521)

  Source: [pb_encode.c:517](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.c#L517) · [pb_encode.h:63](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_33f10b4ea11fed0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)

- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L8096)

  Extended version of pb_encode, with several options to control the encoding process:

  **Call shape [`pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L8096):**

  ```lm2
  document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-545)

  Source: [pb_encode.h:79](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L79) · [pb_encode.h:93](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_fd5681b3d8d2645f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_ex](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)

- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7959)

  Encode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

  **Call shape [`pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7959):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-646)

  Source: [pb_encode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L168) · [pb_encode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_21725e27a32d82e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_fixed32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)

- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7966)

  Encode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

  **Call shape [`pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7966):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-663)

  Source: [pb_encode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L173) · [pb_encode.h:175](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_88816a066ece8c87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_fixed64](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)

- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L8079)

  Encode a submessage field. You need to pass the pb_field_t array and pointer to struct, just like with pb_encode(). This internally encodes the submessage twice, first to calculate message size and then to actually write it out.

  **Call shape [`pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L8079):**

  ```lm2
  document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-733)

  Source: [pb_encode.h:184](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L184) · [pb_encode.h:189](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_59ee3ef668f7aa1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_submessage](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)

- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L8124)

  Encode the message to get the size of the encoded data, but do not store the data.

  **Call shape [`pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L8124):**

  ```lm2
  document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-566)

  Source: [pb_encode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L99) · [pb_encode.h:101](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_2c2de848b28f8979).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_get_encoded_size](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)

- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L8024)

  Function to write into a pb_ostream_t stream. You can use this if you need to append or prepend some custom headers to the message.

  **Call shape [`pb_write`](../../docs/core_catalog/bindings/document.lm2#L8024):**

  ```lm2
  document\binary\nanopb\pb_write(input_stream input_buf input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pb_encode.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-93)

  Source: [pb_encode.h:131](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L131) · [pb_encode.h:134](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_7cbc287123f968c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_write](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
