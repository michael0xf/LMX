# Buffers and support operations

Buffers and support operations — the LZ4, LZMA SDK, miniz, MiniZip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3208) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13589) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12007) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L958) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L10699) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-support"></a>
## Buffers and support operations

Codec contexts, buffers, lookup tables and parallel-processing facilities support compression. Pair creation and release within the same family; query version and capability information separately.

### Memory allocation and contexts

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `alloc`, `address`, `customMem` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | A thread function with its user parameter, initial event/semaphore state and thread-placement settings. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6853)

  **Call shape [`AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6853):**

  ```lm2
  archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71) · [Alloc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a840e354f802908e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5290)

  **Call shape [`AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5290):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_90914f9d3a13ff56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6863)

  **Call shape [`AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6863):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_45ec1972e46fec82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6868)

  **Call shape [`AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6868):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_28d847c3263ec752).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7603)

  **Call shape [`BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7603):**

  ```lm2
  archive\lzma_sdk\BigAlloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_eae20e335b424a73).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6809)

  **Call shape [`BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6809):**

  ```lm2
  archive\lzma_sdk\BigFree(input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_81c2d4af3b85613f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L2750)

  -****************************** Streaming functions ******************************

  **Call shape [`LZ4_createStream`](../../docs/core_catalog/bindings/archive.lm2#L2750):**

  ```lm2
  archive\lz4\createStream()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1661)

  Source: [lz4.c:1656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1656) · [lz4.h:340](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_3ba7b90f4e0e1228).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_createStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)

- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2741)

  These functions create and release memory for LZ4 HC streaming state. Newly created states are automatically initialized. A same state can be used multiple times consecutively, starting with LZ4_resetStreamHC_fast() to start a new stream of blocks.

  **Call shape [`LZ4_createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2741):**

  ```lm2
  archive\lz4\createStreamHC()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4hc.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1655)

  Source: [lz4hc.c:1653](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1653) · [lz4hc.h:106](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_67b9f928e1b7b43e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2872)

  **Call shape [`LZ4_freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2872):**

  ```lm2
  archive\lz4\freeStream(input_streamPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1705)

  Source: [lz4.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_44ea28d740122cb9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_freeStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2862)

  **Call shape [`LZ4_freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2862):**

  ```lm2
  archive\lz4\freeStreamHC(input_streamHCPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4hc.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1665)

  Source: [lz4hc.h:113](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f4a4e9f9feb23246).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5564)

  **Call shape [`ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5564):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fc64aeac41e0f916).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7077)

  **Call shape [`ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7077):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4d3679c85b996b1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5595)

  **Call shape [`MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5595):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_15551a859b7b8309).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5606)

  **Call shape [`MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5606):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_02ae59eb95277dff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5654)

  **Call shape [`MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5654):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ec1d568e1489a8eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5665)

  **Call shape [`MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5665):**

  ```lm2
  archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9aee373ca7867b61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5617)

  **Call shape [`MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5617):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c2cdd034a93dcdfa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7608)

  **Call shape [`MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7608):**

  ```lm2
  archive\lzma_sdk\MidAlloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_35ec9d373ef14646).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6814)

  **Call shape [`MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6814):**

  ```lm2
  archive\lzma_sdk\MidFree(input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6dca5f3800472f9b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7247)

  **Call shape [`MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7247):**

  ```lm2
  archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38) · [MtCoder.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9f871b498a7b2046).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7626)

  is allowed, as free(NULL) MyAlloc(0) : returns NULL : but malloc(0) is allowed to return NULL or non_NULL MyRealloc(NULL, 0) : returns NULL : but realloc(NULL, 0) is allowed to return NULL or non_NULL MyRealloc() is similar to realloc() for the following cases: MyRealloc(non_NULL, 0) : returns NULL and always calls MyFree(ptr) MyRealloc(NULL, non_ZERO) : returns NULL, if allocation failed MyRealloc(non_NULL, non_ZERO) : returns NULL, if reallocation failed

  **Call shape [`MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7626):**

  ```lm2
  archive\lzma_sdk\MyAlloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fdaaec6546c064eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6819)

  **Call shape [`MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6819):**

  ```lm2
  archive\lzma_sdk\MyFree(input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_50edf92c04c9fa3d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6454)

  **Call shape [`MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6454):**

  ```lm2
  archive\lzma_sdk\MyRealloc(input_address input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_995b18af81b1d421).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5756)

  **Call shape [`Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5756):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-92)

  Source: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a4393a2a7c06427f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5742)

  **Call shape [`Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5742):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-84)

  Source: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_66ee8b34b2b5e9a7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5821)

  **Call shape [`Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5821):**

  ```lm2
  archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_50f6fe8945c11884).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5828)

  **Call shape [`Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5828):**

  ```lm2
  archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_643fd9fea1b0664d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L6027)

  **Call shape [`Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L6027):**

  ```lm2
  archive\lzma_sdk\Thread_Create(input_p input_func input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_001f7fa8d8478dc0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L6043)

  **Call shape [`Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L6043):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d2724a75ee394086).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L6059)

  **Call shape [`Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L6059):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5f33c35acd21637f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L6077)

  **Call shape [`Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L6077):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b9ee5d4d4e242871).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6176)

  **Call shape [`Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6176):**

  ```lm2
  archive\lzma_sdk\Xz_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_63e63a3775cbcf5b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6294)

  **Call shape [`Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6294):**

  ```lm2
  archive\lzma_sdk\Xzs_Free(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1f42c4c91a787cc2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15894)

  **Upstream usage excerpt:**

  ```c
   * This function writes the dictionary id, and content size into the header.
   * But, it doesn't use a checksum. You can control these options using the
   * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
   * and ZSTD_compress2().
   */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
  size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
  CHECK_ZSTD(cSize);

  saveFile_orDie(oname, cBuff, cSize);

  /* success */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15894):**

  ```lm2
  archive\zstd\createCCtx()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:23668](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23668)

  Source: [zstd.h:303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303) · [dictionary_compression.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_48a996bd5f8619db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303)

- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13858)

  **Call shape [`ZSTD_createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13858):**

  ```lm2
  archive\zstd\createCCtx_advanced(input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23687](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23687)

  Source: [zstd.h:1960](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2ef482ee099ffa8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCCtx_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15914)

  **Call shape [`ZSTD_createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15914):**

  ```lm2
  archive\zstd\createCStream()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:29519](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29519)

  Source: [zstd.h:809](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de49286640ae8dd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13867)

  **Call shape [`ZSTD_createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13867):**

  ```lm2
  archive\zstd\createCStream_advanced(input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29530](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29530)

  Source: [zstd.h:1961](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0c816f0d0bef0ce0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15922)

  **Upstream usage excerpt:**

  ```c
  /* Decompress using the dictionary.
   * If you need to control the decompression parameters, then use the
   * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
   * ZSTD_decompressDCtx().
   */
  ZSTD_DCtx* const dctx = ZSTD_createDCtx();
  CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
  size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
  CHECK_ZSTD(dSize);
  /* When zstd knows the content size, it will error if it doesn't match. */
  CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

  /* success */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15922):**

  ```lm2
  archive\zstd\createDCtx()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:43436](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43436)

  Source: [zstd.h:326](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326) · [dictionary_decompression.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9717a8c1ea09e8b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326)

- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13876)

  **Call shape [`ZSTD_createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13876):**

  ```lm2
  archive\zstd\createDCtx_advanced(input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43431](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43431)

  Source: [zstd.h:1962](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b0b8b0ddbe49a107).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDCtx_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15930)

  **Call shape [`ZSTD_createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15930):**

  ```lm2
  archive\zstd\createDStream()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44867)

  Source: [zstd.h:941](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_27799ab343d77f2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13885)

  **Call shape [`ZSTD_createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13885):**

  ```lm2
  archive\zstd\createDStream_advanced(input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44878](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44878)

  Source: [zstd.h:1963](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_23d5343fcde9726c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16269)

  **Call shape [`ZSTD_createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16269):**

  ```lm2
  archive\zstd\createThreadPool(input_numThreads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-7925)

  Source: [zstd.h:1983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_90a57ad6d60eae0c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15986)

  compatible with NULL pointer

  **Upstream usage excerpt:**

  ```c
      saveFile_orDie(oname, cBuff, cSize);

      /* success */
      printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

      ZSTD_freeCCtx(cctx);   /* never fails */
      free(fBuff);
      free(cBuff);
  }


  static char* createOutFilename_orDie(const char* filename)
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15986):**

  ```lm2
  archive\zstd\freeCCtx(input_cctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23756](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23756)

  Source: [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [dictionary_compression.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e3f5c3c6e141fcc6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304)

- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L16036)

  accept NULL pointer

  **Call shape [`ZSTD_freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L16036):**

  ```lm2
  archive\zstd\freeCStream(input_zcs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29535](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29535)

  Source: [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e48f3c63ea7fe5c7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)

- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16065)

  accept NULL pointer

  **Upstream usage excerpt:**

  ```c
      CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

      /* success */
      printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

      ZSTD_freeDCtx(dctx);
      free(rBuff);
      free(cBuff);
  }


  int main(int argc, const char** argv)
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16065):**

  ```lm2
  archive\zstd\freeDCtx(input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43476](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43476)

  Source: [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [dictionary_decompression.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9519bc16376e96aa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327)

- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16092)

  accept NULL pointer

  **Call shape [`ZSTD_freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16092):**

  ```lm2
  archive\zstd\freeDStream(input_zds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44883](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44883)

  Source: [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_529d7b119ee8f933).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)

- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16109)

  accept NULL pointer

  **Call shape [`ZSTD_freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16109):**

  ```lm2
  archive\zstd\freeThreadPool(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-8018)

  Source: [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b625862812a3c2ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)

- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8921)

  **Call shape [`miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8921):**

  ```lm2
  archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

  Source: [miniz_common.h:80](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L80) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_7687a9cdfa1ee41d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10210)

  **Call shape [`miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10210):**

  ```lm2
  archive\miniz\miniz_def_free_func(input_opaque input_address)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-171)

  Source: [miniz_common.h:81](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L81) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_58f211be646b16de).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8878)

  **Call shape [`miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8878):**

  ```lm2
  archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-176)

  Source: [miniz_common.h:82](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L82) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0ffb49fc8737b301).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10220)

  mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.

  **Call shape [`mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10220):**

  ```lm2
  archive\miniz\mz_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-161)

  Source: [miniz.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L245) · [miniz.h:246](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0ec4fb639fcb5067).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7613)

  **Call shape [`z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7613):**

  ```lm2
  archive\lzma_sdk\z7_AlignedAlloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f1defc5b6872b893).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6833)

  **Call shape [`z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6833):**

  ```lm2
  archive\lzma_sdk\z7_AlignedFree(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbdda0adf6b5f3a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Threads, events and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | A counter or progress information: processed input/output sizes, result and the selected worker-thread group. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L6925)

  **Call shape [`CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L6925):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Delete(input_cs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f75c164ad7ec90b1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L6930)

  **Call shape [`CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L6930):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Enter(input_cs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2c069425a15a5aea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L6944)

  **Call shape [`CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L6944):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0e29c4cc0e1cc50d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L6935)

  **Call shape [`CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L6935):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Leave(input_cs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_154423e34bfa02f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L6969)

  **Call shape [`Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L6969):**

  ```lm2
  archive\lzma_sdk\Event_Close(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_019441e4d53cf820).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6974)

  **Call shape [`Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6974):**

  ```lm2
  archive\lzma_sdk\Event_Reset(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a6c750fdea97b767).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L6979)

  **Call shape [`Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L6979):**

  ```lm2
  archive\lzma_sdk\Event_Set(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_42860ba0a64c2595).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L6984)

  **Call shape [`Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L6984):**

  ```lm2
  archive\lzma_sdk\Event_Wait(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1ccd7fff138dfe5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L3971)

  **Call shape [`Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L3971):**

  ```lm2
  archive\lzma_sdk\Handle_WaitObject(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0e9f6d0a4fac6cf0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7519)

  **Call shape [`InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7519):**

  ```lm2
  archive\lzma_sdk\InterlockedDecrement(input_addend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b50c3dff15bacb2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7524)

  **Call shape [`InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7524):**

  ```lm2
  archive\lzma_sdk\InterlockedIncrement(input_addend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8619afe34679b9b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7158)

  **Call shape [`MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7158):**

  ```lm2
  archive\lzma_sdk\MtCoder_Code(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c1e196b2e7279b82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7166)

  **Call shape [`MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7166):**

  ```lm2
  archive\lzma_sdk\MtCoder_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_996a3b21e3253d90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7171)

  **Call shape [`MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7171):**

  ```lm2
  archive\lzma_sdk\MtCoder_Destruct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_24b6c73f3d88ef09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7233)

  **Call shape [`MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7233):**

  ```lm2
  archive\lzma_sdk\MtProgress_GetError(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0572204ee180fa13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5706)

  **Call shape [`MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5706):**

  ```lm2
  archive\lzma_sdk\MtProgress_Init(input_p input_progress)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_378cd2be3c74be7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5731)

  **Call shape [`MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5731):**

  ```lm2
  archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_700ad6e3c0bcadef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7238)

  **Call shape [`MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7238):**

  ```lm2
  archive\lzma_sdk\MtProgress_Progress_ST(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d634784551208bb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5717)

  **Call shape [`MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5717):**

  ```lm2
  archive\lzma_sdk\MtProgress_SetError(input_p input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1c7a3683e020d9ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7343)

  **Call shape [`Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7343):**

  ```lm2
  archive\lzma_sdk\Semaphore_Close(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cbbac3ae80ea81f9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7348)

  **Call shape [`Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7348):**

  ```lm2
  archive\lzma_sdk\Semaphore_Release1(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5066e7d365b195a9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5807)

  **Call shape [`Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5807):**

  ```lm2
  archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2db4164d6bc8d494).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7353)

  **Call shape [`Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7353):**

  ```lm2
  archive\lzma_sdk\Semaphore_Wait(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c2112f2f32071215).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7423)

  **Call shape [`ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7423):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e78321a45061d3f5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L6013)

  **Call shape [`ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L6013):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a024fae4902e247a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7408)

  **Call shape [`Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7408):**

  ```lm2
  archive\lzma_sdk\Thread_Close(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_256df3f9057a57c2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7413)

  **Call shape [`Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7413):**

  ```lm2
  archive\lzma_sdk\Thread_Wait_Close(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2264742d1be4ffc3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L14740)

  **Call shape [`ZSTD_CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L14740):**

  ```lm2
  archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24928](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24928)

  Source: [zstd.h:1985](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7e3f469b101f525b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

### Processor capabilities

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `pc`, `state` | For instruction transforms, data is the mutable byte buffer, size its length and pc the block’s starting address; state carries information between chunks. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | System-query or configuration arguments: a string buffer, the selected CPUID function, page settings and an allocation threshold. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6646)

  **Call shape [`CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6646):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AES()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [CpuArch.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-459) · [CpuArch.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-855)

  Source: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c582f59ae58c28ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6654)

  #define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

  **Call shape [`CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6654):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-646)

  Source: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_52cfaa9f009e8a94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6659)

  **Call shape [`CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6659):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-706)

  Source: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a47506ef3bc93ebb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6664)

  **Call shape [`CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6664):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-722)

  Source: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d7824457f35ea9ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6669)

  **Call shape [`CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6669):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CMOV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-421)

  Source: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f04d01dd518d977e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6679)

  **Call shape [`CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6679):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRYPTO()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-788)

  Source: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_565a367ae57cb878).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6684)

  **Call shape [`CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6684):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_NEON()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [CpuArch.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-789) · [CpuArch.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-830) · [CpuArch.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-904) · [CpuArch.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-920)

  Source: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c8150c777608f132).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6689)

  **Call shape [`CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6689):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_PageGB()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-767)

  Source: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7c7518aadd760ace).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6715)

  **Call shape [`CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6715):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-429)

  Source: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9da3ab7cee06be3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6720)

  **Call shape [`CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6720):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-438)

  Source: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4af4cf51e493b35e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6725)

  **Call shape [`CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6725):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE41()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-469)

  Source: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ffccfa8f4b710e81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6730)

  **Call shape [`CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6730):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSSE3()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-464)

  Source: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bb2ed2a38975b3de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6735)

  **Call shape [`CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6735):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [CpuArch.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-750)

  Source: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8010c6263cdb9338).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5101)

  **Call shape [`z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5101):**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ff151bc923abdc1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4994)

  **Call shape [`z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4994):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0c9ce546919d813e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5008)

  **Call shape [`z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5008):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_35bfc5d3cd7c5b31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5022)

  **Call shape [`z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5022):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_eef83e40d737c30b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5036)

  **Call shape [`z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5036):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_83b03597fad83491).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5050)

  **Call shape [`z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5050):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_18ed28288f3866e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5064)

  **Call shape [`z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5064):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_dc33850622dff097).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5078)

  **Call shape [`z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5078):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_faec3c867d44ea03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L4926)

  **Call shape [`z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L4926):**

  ```lm2
  archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c062609fa27ee2a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6323)

  SwapBytes.h -- Byte Swap conversion filter 2023-04-02 : Igor Pavlov : Public domain

  **Call shape [`z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6323):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_af4a9199a63fb5ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6430)

  **Call shape [`z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6430):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5458b0869ad0b376).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6791)

  **Call shape [`z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6791):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytesPrepare()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5a9b04cfcbe9285d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4968)

  MY_HWCAP_CHECK_FUNC (SHA3)

  **Call shape [`z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4968):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [CpuArch.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-956)

  Source: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_19e9ddf857a22d2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4953)

  **Call shape [`z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4953):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [CpuArch.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-961)

  Source: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3108367a2ce8d9cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4886)

  **Call shape [`z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4886):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [CpuArch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-84) · [CpuArch.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-147) · [CpuArch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-195)

  Source: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_63c63ab0931369dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6767)

  **Call shape [`z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6767):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [CpuArch.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-152) · [CpuArch.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-161)

  Source: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ca4d8666c20ba872).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Keys and block encryption

| Arguments | Purpose and use |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | AES state, initialization vector and key. keySize is measured in bytes and is 16, 24 or 32; iv contains 16 bytes. |
| `data`, `numBlocks` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6398)

  ivAes - 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS]

  **Call shape [`AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6398):**

  ```lm2
  archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2676b74105034e19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6372)

  **Call shape [`AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6372):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_20946b57b8db9665).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6379)

  **Call shape [`AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6379):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_05da4b3a9aca36f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6386)

  **Call shape [`AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6386):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a0c674a8a37988a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6744)

  Call AesGenTables one time before other AES functions

  **Call shape [`AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6744):**

  ```lm2
  archive\lzma_sdk\AesGenTables()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fc7b57454c26dcce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6412)

  **Call shape [`Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6412):**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7892b6e326a9b602).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Codec parameters and version information

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Expected input size, window limit or compression level. These settings control context operation and memory estimates. |
| `result`, `err`, `functionResult`, `code` | A result to check for an error, or an error code to translate to diagnostic text. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2707)

  Same as LZ4_compress_fast(), using an externally allocated memory space for its state. Use LZ4_sizeofState() to know how much memory must be allocated, and allocate it on 8-bytes boundaries (using `malloc()` typically). Then, provide this buffer as `void* state` to compression function.

  **Call shape [`LZ4_sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2707):**

  ```lm2
  archive\lz4\sizeofState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-780)

  Source: [lz4.h:246](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L246) · [lz4.h:252](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a3e61d7d0c1b5b30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_sizeofState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)

- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2715)

  Same as LZ4_compress_HC(), but using an externally allocated memory segment for `state`. `state` size is provided by LZ4_sizeofStateHC(). Memory segment must be aligned on 8-bytes boundaries (which a normal malloc() should do properly).

  **Call shape [`LZ4_sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2715):**

  ```lm2
  archive\lz4\sizeofStateHC()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4hc.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1586)

  Source: [lz4hc.h:77](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L77) · [lz4hc.h:82](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_1622b4c3fd922208).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2721)

  < library version number; useful to check dll version; requires v1.3.0+

  **Call shape [`LZ4_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2721):**

  ```lm2
  archive\lz4\versionNumber()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-777)

  Source: [lz4.c:774](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L774) · [lz4.h:146](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f872f19f87a72ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_versionNumber](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)

- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L2690)

  < library version string; useful to check dll version; requires v1.7.5+

  **Call shape [`LZ4_versionString`](../../docs/core_catalog/bindings/archive.lm2#L2690):**

  ```lm2
  archive\lz4\versionString()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-778)

  Source: [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_0e8e0a9aaf11a490).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_versionString](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)

- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3831)

  **Call shape [`XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3831):**

  ```lm2
  archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_35830e5254859224).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L14991)

  Total input data size to be compressed as a single frame. Value will be written in frame header, unless if explicitly forbidden using ZSTD_c_contentSizeFlag. This value will also be controlled at end of frame, and trigger an error if not respected.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
  Note 1 : pledgedSrcSize==0 actually means zero, aka an empty frame.
  In order to mean "unknown content size", pass constant ZSTD_CONTENTSIZE_UNKNOWN.
  ZSTD_CONTENTSIZE_UNKNOWN is default value for any new frame.
  Note 2 : pledgedSrcSize is only valid once, for the next frame.
  It's discarded at the end of the frame, and replaced by ZSTD_CONTENTSIZE_UNKNOWN.
  Note 3 : Whenever all input data is provided and consumed in a single round,
  for example with ZSTD_compress2(),
  or invoking immediately ZSTD_compressStream2(,,,ZSTD_e_end),
  this value is automatically overridden by srcSize instead.

  **Call shape [`ZSTD_CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L14991):**

  ```lm2
  archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24813](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24813)

  Source: [zstd.h:597](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L597) · [zstd.h:612](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e32c63bc2283ddaf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setPledgedSrcSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)

- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15942)

  These buffer sizes are softly recommended. They are not required : ZSTD_compressStream*() happily accepts any buffer size, for both input and output. Respecting the recommended size just makes it a bit easier for ZSTD_compressStream*(), reducing the amount of memory shuffling and buffering, resulting in minor performance savings.

  **Upstream usage excerpt:**

  ```c
  FILE* const fout = fopen_orDie(outName, "wb");
  /* Create the input and output buffers.
   * They may be any size, but we recommend using these functions to size them.
   * Performance will only suffer significantly for very tiny buffers.
   */
  size_t const buffInSize = ZSTD_CStreamInSize();
  void*  const buffIn  = malloc_orDie(buffInSize);
  size_t const buffOutSize = ZSTD_CStreamOutSize();
  void*  const buffOut = malloc_orDie(buffOutSize);

  /* Create the context. */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15942):**

  ```lm2
  archive\zstd\CStreamInSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:29544](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29544)

  Source: [zstd.h:859](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L859) · [zstd.h:872](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4ae0e367a636eb2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CStreamInSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872)

- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15948)

  < recommended size for output buffer. Guarantee to successfully flush at least one complete compressed block.

  **Upstream usage excerpt:**

  ```c
   * They may be any size, but we recommend using these functions to size them.
   * Performance will only suffer significantly for very tiny buffers.
   */
  size_t const buffInSize = ZSTD_CStreamInSize();
  void*  const buffIn  = malloc_orDie(buffInSize);
  size_t const buffOutSize = ZSTD_CStreamOutSize();
  void*  const buffOut = malloc_orDie(buffOutSize);

  /* Create the context. */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

  /* Set any parameters you want.
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15948):**

  ```lm2
  archive\zstd\CStreamOutSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:29546](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29546)

  Source: [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [streaming_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1ba8316f8ac7e521).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CStreamOutSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873)

- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15954)

  < recommended size for input buffer

  **Upstream usage excerpt:**

  ```c
  #include "common.h"    // Helper functions, CHECK(), and CHECK_ZSTD()

  static void decompressFile_orDie(const char* fname)
  {
      FILE* const fin  = fopen_orDie(fname, "rb");
      size_t const buffInSize = ZSTD_DStreamInSize();
      void*  const buffIn  = malloc_orDie(buffInSize);
      FILE* const fout = stdout;
      size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
      void*  const buffOut = malloc_orDie(buffOutSize);

      ZSTD_DCtx* const dctx = ZSTD_createDCtx();
      CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15954):**

  ```lm2
  archive\zstd\DStreamInSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:44891](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44891)

  Source: [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [streaming_decompression.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4d8d9157edf28331).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DStreamInSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983)

- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15961)

  < recommended size for output buffer. Guarantee to successfully flush at least one complete block in all circumstances.

  **Upstream usage excerpt:**

  ```c
  {
      FILE* const fin  = fopen_orDie(fname, "rb");
      size_t const buffInSize = ZSTD_DStreamInSize();
      void*  const buffIn  = malloc_orDie(buffInSize);
      FILE* const fout = stdout;
      size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
      void*  const buffOut = malloc_orDie(buffOutSize);

      ZSTD_DCtx* const dctx = ZSTD_createDCtx();
      CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");

      /* This loop assumes that the input file is one or more concatenated zstd
       * streams. This example won't work if there is trailing non-zstd data at
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15961):**

  ```lm2
  archive\zstd\DStreamOutSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:44892](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44892)

  Source: [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [streaming_decompression.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c144a9956e42118b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DStreamOutSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984)

- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14132)

  ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation. This is useful in combination with ZSTD_initStatic(), which makes it possible to employ a static buffer for ZSTD_CCtx* state.

  **Call shape [`ZSTD_estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14132):**

  ```lm2
  archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25407](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25407)

  Source: [zstd.h:1826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1826) · [zstd.h:1853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_71d2b336e05d254d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCCtxSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)

- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14141)

  ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one. It will also consider src size to be arbitrarily "large", which is a worst case scenario. If srcSize is known to always be small, ZSTD_estimateCStreamSize_usingCParams() can provide a tighter estimation. ZSTD_estimateCStreamSize_usingCParams() can be used in tandem with ZSTD_getCParams() to create cParams from compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams() can be used in tandem with ZSTD_CCtxParams_setParameter(). Only single-threaded compression is supported. This function will return an error code if ZSTD_c_nbWorkers is >= 1. Note : CStream size estimation is only correct for single-threaded compression. ZSTD_estimateCStreamSize_usingCCtxParams() will return an error code if ZSTD_c_nbWorkers is >= 1. Note 2 : ZSTD_estimateCStreamSize* functions are not compatible with the Block-Level Sequence Producer API at this time. Size estimates assume that no external sequence producer is registered.

  **Call shape [`ZSTD_estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14141):**

  ```lm2
  archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25466](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25466)

  Source: [zstd.h:1858](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1858) · [zstd.h:1878](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_54b1dee9d87ca3d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCStreamSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)

- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15966)

  **Call shape [`ZSTD_estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15966):**

  ```lm2
  archive\zstd\estimateDCtxSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:43353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43353)

  Source: [zstd.h:1856](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4593046add561c9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDCtxSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16260)

  **Call shape [`ZSTD_estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16260):**

  ```lm2
  archive\zstd\estimateDStreamSize(input_maxWindowSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45200](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45200)

  Source: [zstd.h:1881](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b12d9dc9727f1800).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDStreamSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16251)

  convert a result into an error code, which can be compared to error enum list

  **Call shape [`ZSTD_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16251):**

  ```lm2
  archive\zstd\getErrorCode(input_functionResult)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:16061](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16061)

  Source: [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_76814638b8f45501).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getErrorCode](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)

- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16279)

  < provides readable string from a function result

  **Call shape [`ZSTD_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16279):**

  ```lm2
  archive\zstd\getErrorName(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:16057](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16057)

  Source: [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_44bbfeb8d8ce01cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getErrorName](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)

- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L13738)

  < Same as ZSTD_getErrorName, but using a `ZSTD_ErrorCode` enum argument

  **Call shape [`ZSTD_getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L13738):**

  ```lm2
  archive\zstd\getErrorString(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:16065](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16065)

  Source: [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_58f634ae736cf2c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getErrorString](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)

- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5)

  **Call form `ZSTD_initCStream_srcSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29654](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29654)

  Source: [zstd.h:2714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_srcSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L16290)

  Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().

  **Result:** 1 if error, 0 otherwise

  **Upstream usage excerpt:**

  ```c
   */
  CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
  CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
  if (nbThreads > 1) {
      size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
      if (ZSTD_isError(r)) {
          fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                           "Reverting to single-thread mode. \n");
      }
  }

  /* This loop read from the input file, compresses that entire chunk,
   * and writes all output produced to the output file.
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_isError`](../../docs/core_catalog/bindings/archive.lm2#L16290):**

  ```lm2
  archive\zstd\isError(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:16053](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16053)

  Source: [zstd.h:276](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L276) · [zstd.h:281](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9dd75f33780541a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isError](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281)

- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16133)

  ZSTD_sizeof_*() : Requires v1.4.0+ These functions give the _current_ memory usage of selected object. Note that object memory usage can evolve (increase or decrease) over time.

  **Call shape [`ZSTD_sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16133):**

  ```lm2
  archive\zstd\sizeof_CCtx(input_cctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23781](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23781)

  Source: [zstd.h:1303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1303) · [zstd.h:1306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_94accdbfaea32920).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_CCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)

- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16180)

  **Call shape [`ZSTD_sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16180):**

  ```lm2
  archive\zstd\sizeof_CStream(input_zcs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23791)

  Source: [zstd.h:1308](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ca2a92c5df8c382a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_CStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16190)

  **Call shape [`ZSTD_sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16190):**

  ```lm2
  archive\zstd\sizeof_DCtx(input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43345](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43345)

  Source: [zstd.h:1307](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0831aef15fc5b10a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_DCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16222)

  **Call shape [`ZSTD_sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16222):**

  ```lm2
  archive\zstd\sizeof_DStream(input_zds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45172](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45172)

  Source: [zstd.h:1309](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_df7c54bc0fbf57d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_DStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15975)

  Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).

  **LMX example:**

  ```lm2
  archive\zstd\versionNumber()
  ```

  Source-grounded example from the component help. Expected result: 10600. Execution: NOT_RUN.

  **Call shape [`ZSTD_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15975):**

  ```lm2
  archive\zstd\versionNumber()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:16041](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16041)

  Source: [zstd.h:117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L117) · [zstd.h:119](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4ff949c990ba23b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_versionNumber](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)

- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L15856)

  Return runtime library version, like "1.4.5". Requires v1.3.0+.

  **Call shape [`ZSTD_versionString`](../../docs/core_catalog/bindings/archive.lm2#L15856):**

  ```lm2
  archive\zstd\versionString()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:16043](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16043)

  Source: [zstd.h:126](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L126) · [zstd.h:128](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fb3d37ab8d5de945).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_versionString](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)

- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L8436)

  **Call shape [`zError`](../../docs/core_catalog/bindings/archive.lm2#L8436):**

  ```lm2
  archive\miniz\zError(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniz.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591)

  Source: [miniz.h:591](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_60cab15d4f2f811e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: zError](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8431)

  Returns a string description of the specified error code, or NULL if the error code is invalid.

  **Call shape [`mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8431):**

  ```lm2
  archive\miniz\mz_error(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [miniz.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-599)

  Source: [miniz.h:447](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L447) · [miniz.h:448](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4b26e7e3cf4f523a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10181)

  Returns the version string of miniz.c.

  **Call shape [`mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10181):**

  ```lm2
  archive\miniz\mz_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [miniz.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-182)

  Source: [miniz.h:351](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L351) · [miniz.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_52afddc21123888e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_version](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13106)

  basic functions

  **Call shape [`zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13106):**

  ```lm2
  archive\zlib\zlibVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zutil.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-27)

  Source: [zlib.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L222) · [zlib.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c55900f765c0a145).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L12202)

  undocumented functions (not part of the zlib API)

  **Call shape [`zError`](../../docs/core_catalog/bindings/archive.lm2#L12202):**

  ```lm2
  archive\zlib\zError(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zutil.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-139)

  Source: [zutil.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L136) · [zlib.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2043)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8b91dc377e55149b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

<a id="example-capi_4ff949c990ba23b6"></a>
#### Example: `archive\zstd\versionNumber`

Read the exact version of the pinned Zstandard snapshot.

```lm2
Examples:
    usage:
        return: uint
        run:
            return: archive\zstd\versionNumber()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_archives_zstd\Examples\usage\run()
```

The check expects the native result: `10600`.

[LMX example](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L45) · [LMX test](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L57)

Test execution status: `NOT_RUN`.

### Stream state and algorithm helpers

| Arguments | Meaning and use |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | A file stream, byte buffer and its length; offset/origin select a position, while filename or fd selects the source. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Repeated-sequence search state: length limit, current position and match candidate; distances receives match lengths and distances. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6844)

  Delta.h -- Delta converter 2023-03-03 : Igor Pavlov : Public domain

  **Call shape [`Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6844):**

  ```lm2
  archive\lzma_sdk\Delta_Init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Delta.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-8)

  Source: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a5ff9fe9acfe68f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4874)

  **Call shape [`GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4874):**

  ```lm2
  archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_76e59a883c275a6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7509)

  #pragma message(" ==== _GNU_SOURCE set") we need _GNU_SOURCE for cpu_set_t, if we compile for MUSL

  **Call shape [`HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7509):**

  ```lm2
  archive\lzma_sdk\HandlePtr_Close(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_231a075e47eb45ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6442)

  Sort.h -- Sort functions : Igor Pavlov : Public domain

  **Call shape [`HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6442):**

  ```lm2
  archive\lzma_sdk\HeapSort(input_p input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c92c38cdfc7401b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L2518)

  v1.9.0+ An LZ4_stream_t structure must be initialized at least once. This is automatically done when invoking LZ4_createStream(), but it's not when the structure is simply declared on stack (for example).

  **Call shape [`LZ4_initStream`](../../docs/core_catalog/bindings/archive.lm2#L2518):**

  ```lm2
  archive\lz4\initStream(input_stateBuffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1682)

  Source: [lz4.h:752](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L752) · [lz4.h:766](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4d134e20d5a29623).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_initStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)

- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2505)

  v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t. Before v1.9.0 : use LZ4_resetStreamHC() instead

  **Call shape [`LZ4_initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2505):**

  ```lm2
  archive\lz4\initStreamHC(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4hc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1675)

  Source: [lz4hc.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L281) · [lz4hc.h:285](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2ca520f16aa82984).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4)

  deprecated (v1.11.0) LZ4_resetStream(s) is replaced by LZ4_initStream(s, sizeof(*s)) : same behavior, @s may contain garbage. To start a new stream on an already initialized state, LZ4_resetStream_fast(s) is faster.

  **Call form `LZ4_resetStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1694)

  Source: [lz4.c:1692](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1692) · [lz4.h:859](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_resetStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L863)

- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24)

  deprecated (v1.11.0) LZ4_resetStreamHC(s, level) is replaced by : LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, level); Same behavior : @s may contain garbage, and is initialized as a state of sizeof(LZ4_streamHC_t) bytes. To start a new stream on an already initialized state, LZ4_resetStreamHC_fast(s, level) alone is faster.

  **Call form `LZ4_resetStreamHC`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4hc.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1698)

  Source: [lz4hc.c:1697](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1697) · [lz4hc.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2136)

  These functions compress data in successive blocks of any size, using previous blocks as dictionary, to improve compression ratio. One key assumption is that previous blocks (up to 64 KB) remain read-accessible while compressing next blocks. There is an exception for ring buffers, which can be smaller than 64 KB. Ring-buffer scenario is automatically detected and handled within LZ4_compress_HC_continue().

  **Call shape [`LZ4_resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2136):**

  ```lm2
  archive\lz4\resetStreamHC_fast(input_streamHCPtr input_compressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4hc.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1704)

  Source: [lz4hc.h:115](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L115) · [lz4hc.h:160](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_d6d68f9b9b0081ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2882)

  v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).

  **Call shape [`LZ4_resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2882):**

  ```lm2
  archive\lz4\resetStream_fast(input_streamPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1700)

  Source: [lz4.h:345](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L345) · [lz4.h:367](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c044169c122a1ba6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_resetStream_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)

- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6774)

  **Call shape [`LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6774):**

  ```lm2
  archive\lzma_sdk\LoadSecurityDlls()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0c8db74485af222b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6779)

  **Call shape [`LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6779):**

  ```lm2
  archive\lzma_sdk\LzFindPrepare()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_83e70464d4cc3ad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7143)

  only for Mt part

  **Call shape [`MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7143):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2decd468b05e047f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5575)

  **Call shape [`MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5575):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f85d5c0243dc442b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7134)

  call MatchFinderMt_InitMt() before IMatchFinder::Init()

  **Call shape [`MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7134):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_653465804516f13d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7148)

  **Call shape [`MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7148):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3f477c10165e161d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7097)

  **Call shape [`MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7097):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9386629ab08056eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6828)

  void MatchFinder_Init(CMatchFinder *p);

  **Call shape [`MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6828):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c4a4fe4a12ab3a91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7102)

  **Call shape [`MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7102):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_4(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7c5847136ffb4713).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7089)

  #define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

  **Call shape [`MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7089):**

  ```lm2
  archive\lzma_sdk\MatchFinder_NeedMove(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5101770240f841b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L4913)

  **Call shape [`MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L4913):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_04364e121ba41e3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7123)

  **Call shape [`MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7123):**

  ```lm2
  archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_89f4e0a903af3406).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6750)

  DllSecur.h -- DLL loading for security 2023-03-03 : Igor Pavlov : Public domain

  **Call shape [`My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6750):**

  ```lm2
  archive\lzma_sdk\My_SetDefaultDllDirectories()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e9065355e35f6e3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7271)

  **Call shape [`Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7271):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-52)

  Source: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4ad7b33260f1f11d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5781)

  **Call shape [`Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5781):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-431)

  Source: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_463e36d7276ad98c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5795)

  **Call shape [`Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5795):**

  ```lm2
  archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-930)

  Source: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_268116de36e5df14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7276)

  **Call shape [`Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7276):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-970)

  Source: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9a420dc2b9529c3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7281)

  **Call shape [`Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7281):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1_0(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-988)

  Source: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_67008ba256df9164).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7288)

  void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

  **Call shape [`Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7288):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update2(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [Ppmd7.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-1016)

  Source: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f4cfc7d0816c0c7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6130)

  **Call shape [`XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6130):**

  ```lm2
  archive\lzma_sdk\XzCheck_Final(input_p input_digest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_87cb8e97d322f752).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6141)

  **Call shape [`XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6141):**

  ```lm2
  archive\lzma_sdk\XzCheck_Init(input_p input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_722b45497f850207).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6118)

  **Call shape [`XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6118):**

  ```lm2
  archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_49f8f083c267fd22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7459)

  **Call shape [`XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7459):**

  ```lm2
  archive\lzma_sdk\XzStatInfo_Clear(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502) · [Xz.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_50f69c9e8bc1bf20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7468)

  **Call shape [`Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7468):**

  ```lm2
  archive\lzma_sdk\Xz_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fcdd9923d1554325).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6165)

  **Call shape [`Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6165):**

  ```lm2
  archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_204286e8e6b2c457).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6153)

  **Call shape [`Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6153):**

  ```lm2
  archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_208413b13a59d0cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6485)

  Xz.h - Xz interface Igor Pavlov : Public domain

  **Call shape [`Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6485):**

  ```lm2
  archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ee478932fdf30738).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6310)

  **Call shape [`Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6310):**

  ```lm2
  archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fc3533fc3bb7331a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5121)

  **Call shape [`Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5121):**

  ```lm2
  archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e35c24a860241f74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7498)

  **Call shape [`Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7498):**

  ```lm2
  archive\lzma_sdk\Xzs_Construct(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5abc4ae0f7388288).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6283)

  Xzs_ReadBackward() must be called for empty CXzs object. Xzs_ReadBackward() can return non empty object with (p->num != 0) even in case of error.

  **Call shape [`Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6283):**

  ```lm2
  archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3d5563a82d6a5a9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14482)

  There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled. With nbWorkers >= 1, it waits for the jobs already started to complete. Compression parameters and dictionary remain unchanged. They will be used to compress next frame. Resetting session never fails. - The parameters : changes all parameters back to "default". This also removes any reference to any dictionary or external sequence producer. Parameters can only be changed between 2 sessions (i.e. no compression is currently ongoing) otherwise the reset fails, and function returns an error value (which can be tested using ZSTD_isError()) - Both : similar to resetting the session, followed by resetting parameters.

  **Call shape [`ZSTD_CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14482):**

  ```lm2
  archive\zstd\CCtx_reset(input_cctx input_reset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24966](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24966)

  Source: [zstd.h:620](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L620) · [zstd.h:635](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d7bc88eb5f8d7f87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)

- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L15058)

  Return a DCtx to clean state. Session and parameters can be reset jointly or separately. ZSTD_reset_parameters can only be used when no frame is being decompressed; otherwise it returns ZSTD_error_stage_wrong without resetting the parameters. ZSTD_reset_session_and_parameters also abandons any active frame. A successful parameter reset discards any referenced prefix or dictionary. See ZSTD_DCtx_refPrefix() for the effect of a session-only reset on a prefix.

  **Result:** : 0, or an error code, which can be tested with ZSTD_isError()

  **Call shape [`ZSTD_DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L15058):**

  ```lm2
  archive\zstd\DCtx_reset(input_dctx input_reset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45155](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45155)

  Source: [zstd.h:714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L714) · [zstd.h:724](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_49eb19328ba53014).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)

- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15865)

  < default compression level, specified by ZSTD_CLEVEL_DEFAULT, requires v1.5.0+

  **Call shape [`ZSTD_defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15865):**

  ```lm2
  archive\zstd\defaultCLevel()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:31933](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31933)

  Source: [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_dfaf2482220625de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_defaultCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)

- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L15017)

  Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).

  **Call shape [`ZSTD_endStream`](../../docs/core_catalog/bindings/archive.lm2#L15017):**

  ```lm2
  archive\zstd\endStream(input_zcs input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:31777](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31777)

  Source: [zstd.h:902](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L902) · [zstd.h:903](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fe1d50c3f54854fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_endStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)

- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15024)

  Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).

  **Call shape [`ZSTD_flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15024):**

  ```lm2
  archive\zstd\flushStream(input_zcs input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:31770](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31770)

  Source: [zstd.h:900](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L900) · [zstd.h:901](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0edae9e26573f9c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_flushStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)

- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L15004)

  Equivalent to:

  **Call shape [`ZSTD_initCStream`](../../docs/core_catalog/bindings/archive.lm2#L15004):**

  ```lm2
  archive\zstd\initCStream(input_zcs input_compressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29669](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29669)

  Source: [zstd.h:882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L882) · [zstd.h:892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fe3cad5a76fe302e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)

- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002)

  **Call form `ZSTD_initCStream_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29627](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29627)

  Source: [zstd.h:2750](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16099)

  Initialize/reset DStream state for new decompression operation. Call before new decompression operation using same DStream.

  **Call shape [`ZSTD_initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16099):**

  ```lm2
  archive\zstd\initDStream(input_zds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44948](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44948)

  Source: [zstd.h:946](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L946) · [zstd.h:954](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4b578587d85d89db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)

- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15440)

  ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer. Provided pointer *must be 8-bytes aligned*. Buffer must outlive object. how large workspace must be to support target scenario.

  **Result:** : pointer to object (same address as workspace, just different type),
  or NULL if error (size too small, incorrect alignment, etc.)
  Note : zstd will never resize nor malloc() when using a static buffer.
  If the object requires more memory than available,
  zstd will just error out (typically ZSTD_error_memory_allocation).
  Note 2 : there is no corresponding "free" function.
  Since workspace is allocated externally, it must be freed externally too.
  Note 3 : cParams : use ZSTD_getCParams() to convert a compression level
  into its associated cParams.
  Limitation 1 : currently not compatible with internal dictionary creation, triggered by
  ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
  ZSTD_initCStream_usingDict() or ZSTD_initDStream_usingDict().
  For one-shot decompression, ZSTD_decompress_usingDict() needs no allocation.
  Otherwise, use ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict().
  Limitation 2 : static cctx currently not compatible with multi-threading.
  Limitation 3 : static dctx is incompatible with legacy support.

  **Call shape [`ZSTD_initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15440):**

  ```lm2
  archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23699](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23699)

  Source: [zstd.h:1895](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1895) · [zstd.h:1919](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b674299c1eca324c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)

- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15452)

  < same as ZSTD_initStaticCCtx()

  **Call shape [`ZSTD_initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15452):**

  ```lm2
  archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29525](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29525)

  Source: [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920) · [zstd.c:29525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29525)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bcd3b262c5c0ff73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920)

- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15463)

  **Call shape [`ZSTD_initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15463):**

  ```lm2
  archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43408](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43408)

  Source: [zstd.h:1922](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_eb12b2fe87c7e12e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15475)

  < same as ZSTD_initStaticDCtx()

  **Call shape [`ZSTD_initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15475):**

  ```lm2
  archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44873)

  Source: [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_956e2742c7fd5dd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)

- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15874)

  Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version. If this function returns 0, it means the library was compiled with non-standard compilation flags that change the output of the compressor. This is mainly used for Zstd's determinism test suite, which is only run when this function returns 1.

  **Call shape [`ZSTD_isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15874):**

  ```lm2
  archive\zstd\isDeterministicBuild()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:16067](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16067)

  Source: [zstd.h:3226](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3226) · [zstd.h:3236](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b631dccf97cf6f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isDeterministicBuild](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)

- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15880)

  < maximum compression level available

  **Call shape [`ZSTD_maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15880):**

  ```lm2
  archive\zstd\maxCLevel()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:31931](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31931)

  Source: [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4e215c2c331de2c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_maxCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)

- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15886)

  < minimum negative compression level allowed, requires v1.4.0+

  **Call shape [`ZSTD_minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15886):**

  ```lm2
  archive\zstd\minCLevel()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:31932](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31932)

  Source: [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_97ca6b7d954da259).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_minCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)

- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16046)

  **Call shape [`ZSTD_nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16046):**

  ```lm2
  archive\zstd\nextInputType(input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44414](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44414)

  Source: [zstd.h:3222](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_43befd72b02b80f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_nextInputType](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

- [`archive\resetCStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213)

  **Call form `ZSTD_resetCStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29561](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29561)

  Source: [zstd.h:2806](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_resetCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

- [`archive\resetDStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682)

  **Call form `ZSTD_resetDStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44970](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44970)

  Source: [zstd.h:2874](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_resetDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15997)

  Tell how many bytes are ready to be flushed immediately. Useful for multithreading scenarios (nbWorkers >= 1). Probe the oldest active job, defined as oldest job not yet entirely flushed, and check its output buffer.

  **Result:** : amount of data stored in oldest job and ready to be flushed immediately.
  if @return == 0, it means either :
  + there is no active job (could be checked with ZSTD_frameProgression()), or
  + oldest job is still actively compressing data,
  but everything it has produced has also been flushed so far,
  therefore flush speed is limited by production speed of oldest job
  irrespective of the speed of concurrent (and newer) jobs.

  **Call shape [`ZSTD_toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15997):**

  ```lm2
  archive\zstd\toFlushNow(input_cctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25505)

  Source: [zstd.h:2826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2826) · [zstd.h:2839](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4838977939ca9de9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_toFlushNow](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)

- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L10940)

  #define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

  **Call shape [`call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L10940):**

  ```lm2
  archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ioapi.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-31)

  Source: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_543c76eec78cad8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L10968)

  **Call shape [`call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L10968):**

  ```lm2
  archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ioapi.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-40)

  Source: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_ec8ac7575e83e714).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L10952)

  **Call shape [`call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L10952):**

  ```lm2
  archive\minizip\call_ztell64(input_pfilefunc input_filestream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ioapi.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-53)

  Source: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1b1f2f90001348d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12342)

  Associate a gzFile with the file descriptor fd. File descriptors are obtained from calls like open, dup, creat, pipe or fileno (if the file has been previously opened with fopen). The mode parameter is as in gzopen. An 'e' in mode will set fd's flag to close the file on an execve() call. An 'N' in mode will set fd's non-blocking flag.

  **Call shape [`gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12342):**

  ```lm2
  archive\zlib\gzbuffer(input_file input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-327)

  Source: [gzlib.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L326) · [zlib.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a1e00c410ab43255).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12134)

  Return true (1) if the end-of-file indicator for file has been set while reading, false (0) otherwise. Note that the end-of-file indicator is set only if the read tried to go past the end of the input, but came up short. Therefore, just like feof(), gzeof() may return false even if there is no more data to read, in the event that the last read request was for the exact number of bytes remaining in the input file. This will happen if the input file size is an exact multiple of the buffer size.

  **Call shape [`gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12134):**

  ```lm2
  archive\zlib\gzdirect(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-684)

  Source: [gzread.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L683) · [zlib.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1721)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0a6af755a632c4c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12419)

  ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

  **Call shape [`gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12419):**

  ```lm2
  archive\zlib\gzdopen(input_fd input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-303)

  Source: [gzlib.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L302) · [zlib.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1360)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9a76d5faa4712f98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12694)

  Read and decompress up to len uncompressed bytes from file into buf. If the input file is not in gzip format, gzread copies the given number of bytes into the buffer directly from the file.

  **Call shape [`gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12694):**

  ```lm2
  archive\zlib\gzfread(input_buf input_size input_nitems input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-474)

  Source: [gzread.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L473) · [zlib.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9098d5c5caac5b42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12713)

  Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0. If the write destination is non-blocking, then gzwrite() may return a number of bytes written that is not 0 and less than len.

  **Call shape [`gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12713):**

  ```lm2
  archive\zlib\gzfwrite(input_buf input_size input_nitems input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-295)

  Source: [gzwrite.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L294) · [zlib.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a868d4771011d947).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12310)

  Compress and write the given null-terminated string s to file, excluding the terminating null character.

  **Call shape [`gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12310):**

  ```lm2
  archive\zlib\gzgets(input_file input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-618)

  Source: [gzread.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L617) · [zlib.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1583)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_286f3946baacb07a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12094)

  -- see zlib.h --

  **Call shape [`gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12094):**

  ```lm2
  archive\zlib\gzoffset(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-494)

  Source: [gzlib.c:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L493) · [zlib.h:2029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2029)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_823ffe2616e2fc21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12078)

  -- see zlib.h --

  **Call shape [`gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12078):**

  ```lm2
  archive\zlib\gzoffset64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-473)

  Source: [gzlib.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L472) · [zlib.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1992)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_18ac386cd974b6da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12159)

  ZEXTERN z_off_t ZEXPORT gzseek(gzFile file, z_off_t offset, int whence);

  **Call shape [`gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12159):**

  ```lm2
  archive\zlib\gzrewind(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzlib.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-351)

  Source: [gzlib.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L350) · [zlib.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_39d5fe2fcc1c1a22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12434)

  Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error. If some data was read before an error, then that data is returned until exhausted, after which the next call will return -1 to signal the error.

  **Call shape [`gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12434):**

  ```lm2
  archive\zlib\gzungetc(input_c input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzread.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-551)

  Source: [gzread.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L550) · [zlib.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1621)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_4ae43767855c2781).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12246)

  -- see zlib.h --

  **Call shape [`gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12246):**

  ```lm2
  archive\zlib\gzvprintf(input_file input_format input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-420)

  Source: [gzwrite.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L419) · [zlib.h:2058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2058)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a065b82e35cc92ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13125)

  All memory allocated by inflateBackInit() is freed.

  **Call shape [`zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13125):**

  ```lm2
  archive\zlib\zlibCompileFlags()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zutil.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-31)

  Source: [zlib.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1213) · [zlib.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_348355c35ddef6e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7107)

  **Call shape [`MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7107):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a85fa87d89593bbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7112)

  **Call shape [`MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7112):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c4d3981d8c654952).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
