# Buffers and support operations

Buffers and support operations — the LZ4, LZMA SDK, miniz, MiniZip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3175) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_zstd.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13612) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_zlib.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12020) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_lz4.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L968) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_miniz.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8312) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L10701) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-support"></a>
## Buffers and support operations

Codec contexts, buffers, lookup tables and parallel-processing facilities support compression. Pair creation and release within the same family; query version and capability information separately.

### Memory allocation and contexts

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `alloc`, `address`, `customMem` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | A thread function with its user parameter, initial event/semaphore state and thread-placement settings. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6774)

  **Call shape [`AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6774):**

  ```lm2
  archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
  ```

  Source: [Alloc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-71) · [LMX adapter: archive.lm2:6769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6769) · [Alloc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-69) · [LMX adapter: archive.lm2:6769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6769)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a840e354f802908e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5172)

  **Call shape [`AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5172):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
  ```

  Source: [Threads.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-173) · [LMX adapter: archive.lm2:5165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5165)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_90914f9d3a13ff56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6784)

  **Call shape [`AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6784):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
  ```

  Source: [Threads.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-174) · [LMX adapter: archive.lm2:6779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6779)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_45ec1972e46fec82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6789)

  **Call shape [`AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6789):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
  ```

  Source: [Threads.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-256) · [LMX adapter: archive.lm2:6779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6779)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_28d847c3263ec752).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7552)

  **Call shape [`BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7552):**

  ```lm2
  archive\lzma_sdk\BigAlloc(input_size)
  ```

  Source: [Alloc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-53) · [LMX adapter: archive.lm2:7547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_eae20e335b424a73).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6728)

  **Call shape [`BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6728):**

  ```lm2
  archive\lzma_sdk\BigFree(input_address)
  ```

  Source: [Alloc.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-54) · [LMX adapter: archive.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_81c2d4af3b85613f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L2707)

  -****************************** Streaming functions ******************************

  **Call shape [`LZ4_createStream`](../../docs/core_catalog/bindings/archive.lm2#L2707):**

  ```lm2
  archive\lz4\createStream()
  ```

  <a id="worked-capi_3ba7b90f4e0e1228"></a>
  **LMX example · `LZ4_createStream`**

  Save the address returned by `createStream` and check it before accessing the data.

  ```lm2
  @archive\lz4\LZ4_stream_t: address := archive\lz4\createStream()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [lz4.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1661)

  Source: [lz4.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1656) · [lz4.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-340) · [LMX adapter: archive.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2701)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_3ba7b90f4e0e1228).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:340 (lz4: LZ4_createStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-340) · [LMX adapter: archive.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2701)

- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2698)

  These functions create and release memory for LZ4 HC streaming state. Newly created states are automatically initialized. A same state can be used multiple times consecutively, starting with LZ4_resetStreamHC_fast() to start a new stream of blocks.

  **Call shape [`LZ4_createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2698):**

  ```lm2
  archive\lz4\createStreamHC()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  allocation

  </details>

  **C implementation:** [lz4hc.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1655)

  Source: [lz4hc.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1653) · [lz4hc.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-106) · [LMX adapter: archive.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_67b9f928e1b7b43e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2834)

  **Call shape [`LZ4_freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2834):**

  ```lm2
  archive\lz4\freeStream(input_streamPtr)
  ```

  **C implementation:** [lz4.c:1705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1705)

  Source: [lz4.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-341) · [LMX adapter: archive.lm2:2829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2829)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_44ea28d740122cb9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:341 (lz4: LZ4_freeStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-341) · [LMX adapter: archive.lm2:2829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2829)

- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2824)

  **Call shape [`LZ4_freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2824):**

  ```lm2
  archive\lz4\freeStreamHC(input_streamHCPtr)
  ```

  **C implementation:** [lz4hc.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1665)

  Source: [lz4hc.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-113) · [LMX adapter: archive.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2818)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f4a4e9f9feb23246).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5450)

  **Call shape [`ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5450):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
  ```

  Source: [Threads.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-171) · [LMX adapter: archive.lm2:5443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5443)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fc64aeac41e0f916).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7010)

  **Call shape [`ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7010):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
  ```

  Source: [Threads.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-172) · [LMX adapter: archive.lm2:7005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7005)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4d3679c85b996b1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5482)

  **Call shape [`MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5482):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Source: [LzFindMt.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-104) · [LMX adapter: archive.lm2:5466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5466)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_15551a859b7b8309).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5494)

  **Call shape [`MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5494):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
  ```

  Source: [LzFindMt.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-106) · [LMX adapter: archive.lm2:5487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5487)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_02ae59eb95277dff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5543)

  **Call shape [`MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5543):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Source: [LzFind.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-99) · [LMX adapter: archive.lm2:5527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5527)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ec1d568e1489a8eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5555)

  **Call shape [`MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5555):**

  ```lm2
  archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
  ```

  Source: [LzFind.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-142) · [LMX adapter: archive.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9aee373ca7867b61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5505)

  **Call shape [`MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5505):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
  ```

  Source: [LzFind.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-102) · [LMX adapter: archive.lm2:5499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5499)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c2cdd034a93dcdfa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7557)

  **Call shape [`MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7557):**

  ```lm2
  archive\lzma_sdk\MidAlloc(input_size)
  ```

  Source: [Alloc.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-32) · [LMX adapter: archive.lm2:7547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_35ec9d373ef14646).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6733)

  **Call shape [`MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6733):**

  ```lm2
  archive\lzma_sdk\MidFree(input_address)
  ```

  Source: [Alloc.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-33) · [LMX adapter: archive.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6dca5f3800472f9b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7184)

  **Call shape [`MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7184):**

  ```lm2
  archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
  ```

  Source: [MtCoder.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-38) · [LMX adapter: archive.lm2:7179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7179) · [MtCoder.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-36) · [LMX adapter: archive.lm2:7179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7179)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9f871b498a7b2046).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7575)

  is allowed, as free(NULL) MyAlloc(0) : returns NULL : but malloc(0) is allowed to return NULL or non_NULL MyRealloc(NULL, 0) : returns NULL : but realloc(NULL, 0) is allowed to return NULL or non_NULL MyRealloc() is similar to realloc() for the following cases: MyRealloc(non_NULL, 0) : returns NULL and always calls MyFree(ptr) MyRealloc(NULL, non_ZERO) : returns NULL, if allocation failed MyRealloc(non_NULL, non_ZERO) : returns NULL, if reallocation failed

  **Call shape [`MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7575):**

  ```lm2
  archive\lzma_sdk\MyAlloc(input_size)
  ```

  Source: [Alloc.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-11) · [LMX adapter: archive.lm2:7566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7566) · [Alloc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-21) · [LMX adapter: archive.lm2:7566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7566)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fdaaec6546c064eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6738)

  **Call shape [`MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6738):**

  ```lm2
  archive\lzma_sdk\MyFree(input_address)
  ```

  Source: [Alloc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-22) · [LMX adapter: archive.lm2:6724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6724)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_50edf92c04c9fa3d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6370)

  **Call shape [`MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6370):**

  ```lm2
  archive\lzma_sdk\MyRealloc(input_address input_size)
  ```

  Source: [Alloc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-23) · [LMX adapter: archive.lm2:6363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6363)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_995b18af81b1d421).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5651)

  **Call shape [`Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5651):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
  ```

  **C implementation:** [Ppmd7.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-92)

  Source: [Ppmd7.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-107) · [LMX adapter: archive.lm2:5642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5642)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a4393a2a7c06427f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5637)

  **Call shape [`Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5637):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
  ```

  **C implementation:** [Ppmd7.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-84)

  Source: [Ppmd7.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-108) · [LMX adapter: archive.lm2:5631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5631)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_66ee8b34b2b5e9a7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5717)

  **Call shape [`Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5717):**

  ```lm2
  archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
  ```

  Source: [Threads.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-181) · [LMX adapter: archive.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5708)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_50f6fe8945c11884).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5724)

  **Call shape [`Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5724):**

  ```lm2
  archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
  ```

  Source: [Threads.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-182) · [LMX adapter: archive.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5708)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_643fd9fea1b0664d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L5923)

  **Call shape [`Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L5923):**

  ```lm2
  archive\lzma_sdk\Thread_Create(input_p input_func input_param)
  ```

  Source: [Threads.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-138) · [LMX adapter: archive.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5914)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_001f7fa8d8478dc0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L5939)

  **Call shape [`Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L5939):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
  ```

  Source: [Threads.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-139) · [LMX adapter: archive.lm2:5928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5928)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d2724a75ee394086).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L5955)

  **Call shape [`Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L5955):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
  ```

  Source: [Threads.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-147) · [LMX adapter: archive.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5944)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5f33c35acd21637f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L5973)

  **Call shape [`Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L5973):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
  ```

  Source: [Threads.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-143) · [LMX adapter: archive.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5960)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b9ee5d4d4e242871).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6077)

  **Call shape [`Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6077):**

  ```lm2
  archive\lzma_sdk\Xz_Free(input_p input_alloc)
  ```

  Source: [Xz.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-126) · [LMX adapter: archive.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6071) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6071)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_63e63a3775cbcf5b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6201)

  **Call shape [`Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6201):**

  ```lm2
  archive\lzma_sdk\Xzs_Free(input_p input_alloc)
  ```

  Source: [Xz.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-142) · [LMX adapter: archive.lm2:6194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6194) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:6194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6194)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1f42c4c91a787cc2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15851)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15851):**

  ```lm2
  archive\zstd\createCCtx()
  ```

  **C implementation:** [zstd.c:23668](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23668)

  Source: [zstd.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-303) · [LMX adapter: archive.lm2:15846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15846) · [dictionary_compression.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-53)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_48a996bd5f8619db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:303 (zstd: ZSTD_createCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-303) · [LMX adapter: archive.lm2:15846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15846)

- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13871)

  **Call shape [`ZSTD_createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13871):**

  ```lm2
  archive\zstd\createCCtx_advanced(input_customMem)
  ```

  **C implementation:** [zstd.c:23687](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23687)

  Source: [zstd.h:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1960) · [LMX adapter: archive.lm2:13866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13866)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2ef482ee099ffa8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1960 (zstd: ZSTD_createCCtx_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1960) · [LMX adapter: archive.lm2:13866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13866)

- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15871)

  **Call shape [`ZSTD_createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15871):**

  ```lm2
  archive\zstd\createCStream()
  ```

  **C implementation:** [zstd.c:29519](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29519)

  Source: [zstd.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-809) · [LMX adapter: archive.lm2:15866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15866)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de49286640ae8dd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:809 (zstd: ZSTD_createCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-809) · [LMX adapter: archive.lm2:15866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15866)

- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13880)

  **Call shape [`ZSTD_createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13880):**

  ```lm2
  archive\zstd\createCStream_advanced(input_customMem)
  ```

  **C implementation:** [zstd.c:29530](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29530)

  Source: [zstd.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1961) · [LMX adapter: archive.lm2:13875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13875)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0c816f0d0bef0ce0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1961 (zstd: ZSTD_createCStream_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1961) · [LMX adapter: archive.lm2:13875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13875)

- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15879)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15879):**

  ```lm2
  archive\zstd\createDCtx()
  ```

  **C implementation:** [zstd.c:43436](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43436)

  Source: [zstd.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-326) · [LMX adapter: archive.lm2:15874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15874) · [dictionary_decompression.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9717a8c1ea09e8b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:326 (zstd: ZSTD_createDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-326) · [LMX adapter: archive.lm2:15874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15874)

- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13889)

  **Call shape [`ZSTD_createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13889):**

  ```lm2
  archive\zstd\createDCtx_advanced(input_customMem)
  ```

  **C implementation:** [zstd.c:43431](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43431)

  Source: [zstd.h:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1962) · [LMX adapter: archive.lm2:13884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13884)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b0b8b0ddbe49a107).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1962 (zstd: ZSTD_createDCtx_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1962) · [LMX adapter: archive.lm2:13884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13884)

- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15887)

  **Call shape [`ZSTD_createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15887):**

  ```lm2
  archive\zstd\createDStream()
  ```

  **C implementation:** [zstd.c:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44867)

  Source: [zstd.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-941) · [LMX adapter: archive.lm2:15882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15882)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_27799ab343d77f2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:941 (zstd: ZSTD_createDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-941) · [LMX adapter: archive.lm2:15882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15882)

- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13898)

  **Call shape [`ZSTD_createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13898):**

  ```lm2
  archive\zstd\createDStream_advanced(input_customMem)
  ```

  **C implementation:** [zstd.c:44878](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44878)

  Source: [zstd.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1963) · [LMX adapter: archive.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13893)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_23d5343fcde9726c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1963 (zstd: ZSTD_createDStream_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1963) · [LMX adapter: archive.lm2:13893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13893)

- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16226)

  **Call shape [`ZSTD_createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16226):**

  ```lm2
  archive\zstd\createThreadPool(input_numThreads)
  ```

  **C implementation:** [zstd.c:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-7925)

  Source: [zstd.h:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1983) · [LMX adapter: archive.lm2:16221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16221)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_90a57ad6d60eae0c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1983 (zstd: ZSTD_createThreadPool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1983) · [LMX adapter: archive.lm2:16221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16221)

- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15943)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15943):**

  ```lm2
  archive\zstd\freeCCtx(input_cctx)
  ```

  **C implementation:** [zstd.c:23756](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23756)

  Source: [zstd.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-304) · [LMX adapter: archive.lm2:15937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15937) · [dictionary_compression.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e3f5c3c6e141fcc6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:304 (zstd: ZSTD_freeCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-304) · [LMX adapter: archive.lm2:15937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15937)

- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L15993)

  accept NULL pointer

  **Call shape [`ZSTD_freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L15993):**

  ```lm2
  archive\zstd\freeCStream(input_zcs)
  ```

  **C implementation:** [zstd.c:29535](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29535)

  Source: [zstd.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-810) · [LMX adapter: archive.lm2:15987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15987)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e48f3c63ea7fe5c7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:810 (zstd: ZSTD_freeCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-810) · [LMX adapter: archive.lm2:15987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15987)

- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16022)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16022):**

  ```lm2
  archive\zstd\freeDCtx(input_dctx)
  ```

  **C implementation:** [zstd.c:43476](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43476)

  Source: [zstd.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-327) · [LMX adapter: archive.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16007) · [dictionary_decompression.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9519bc16376e96aa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:327 (zstd: ZSTD_freeDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-327) · [LMX adapter: archive.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16007)

- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16049)

  accept NULL pointer

  **Call shape [`ZSTD_freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16049):**

  ```lm2
  archive\zstd\freeDStream(input_zds)
  ```

  **C implementation:** [zstd.c:44883](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44883)

  Source: [zstd.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-942) · [LMX adapter: archive.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_529d7b119ee8f933).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:942 (zstd: ZSTD_freeDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-942) · [LMX adapter: archive.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16043)

- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16066)

  accept NULL pointer

  **Call shape [`ZSTD_freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16066):**

  ```lm2
  archive\zstd\freeThreadPool(input_pool)
  ```

  **C implementation:** [zstd.c:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-8018)

  Source: [zstd.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1984) · [LMX adapter: archive.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16061)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b625862812a3c2ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1984 (zstd: ZSTD_freeThreadPool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1984) · [LMX adapter: archive.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16061)

- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8861)

  **Call shape [`miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8861):**

  ```lm2
  archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
  ```

  **C implementation:** [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

  Source: [miniz_common.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=en#line-80) · [LMX adapter: archive.lm2:8852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8852) · [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_7687a9cdfa1ee41d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10206)

  **Call shape [`miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10206):**

  ```lm2
  archive\miniz\miniz_def_free_func(input_opaque input_address)
  ```

  **C implementation:** [miniz.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-171)

  Source: [miniz_common.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=en#line-81) · [LMX adapter: archive.lm2:10200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10200) · [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_58f211be646b16de).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8816)

  **Call shape [`miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8816):**

  ```lm2
  archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
  ```

  **C implementation:** [miniz.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-176)

  Source: [miniz_common.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=en#line-82) · [LMX adapter: archive.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8805) · [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0ffb49fc8737b301).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10217)

  mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.

  **Call shape [`mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10217):**

  ```lm2
  archive\miniz\mz_free(input_p)
  ```

  **C implementation:** [miniz.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-161)

  Source: [miniz.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-245) · [LMX adapter: archive.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10210) · [miniz.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-246) · [LMX adapter: archive.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10210)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0ec4fb639fcb5067).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:246 (miniz: mz_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-246) · [LMX adapter: archive.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10210)

- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7562)

  **Call shape [`z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7562):**

  ```lm2
  archive\lzma_sdk\z7_AlignedAlloc(input_size)
  ```

  Source: [Alloc.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-25) · [LMX adapter: archive.lm2:7547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f1defc5b6872b893).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6752)

  **Call shape [`z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6752):**

  ```lm2
  archive\lzma_sdk\z7_AlignedFree(input_p)
  ```

  Source: [Alloc.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-26) · [LMX adapter: archive.lm2:6742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6742)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbdda0adf6b5f3a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Threads, events and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | A counter or progress information: processed input/output sizes, result and the selected worker-thread group. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L6850)

  **Call shape [`CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L6850):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Delete(input_cs)
  ```

  Source: [Threads.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-247) · [LMX adapter: archive.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6846)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f75c164ad7ec90b1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L6855)

  **Call shape [`CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L6855):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Enter(input_cs)
  ```

  Source: [Threads.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-248) · [LMX adapter: archive.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6846)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2c069425a15a5aea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L6869)

  **Call shape [`CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L6869):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Init(input_p)
  ```

  Source: [Threads.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-187) · [LMX adapter: archive.lm2:6864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6864)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0e29c4cc0e1cc50d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L6860)

  **Call shape [`CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L6860):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Leave(input_cs)
  ```

  Source: [Threads.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-249) · [LMX adapter: archive.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6846)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_154423e34bfa02f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L6894)

  **Call shape [`Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L6894):**

  ```lm2
  archive\lzma_sdk\Event_Close(input_p)
  ```

  Source: [Threads.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-218) · [LMX adapter: archive.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_019441e4d53cf820).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6899)

  **Call shape [`Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6899):**

  ```lm2
  archive\lzma_sdk\Event_Reset(input_p)
  ```

  Source: [Threads.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-170) · [LMX adapter: archive.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a6c750fdea97b767).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L6904)

  **Call shape [`Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L6904):**

  ```lm2
  archive\lzma_sdk\Event_Set(input_p)
  ```

  Source: [Threads.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-169) · [LMX adapter: archive.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_42860ba0a64c2595).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L6909)

  **Call shape [`Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L6909):**

  ```lm2
  archive\lzma_sdk\Event_Wait(input_p)
  ```

  Source: [Threads.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-217) · [LMX adapter: archive.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1ccd7fff138dfe5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L3959)

  **Call shape [`Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L3959):**

  ```lm2
  archive\lzma_sdk\Handle_WaitObject(input_h)
  ```

  Source: [Threads.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-42) · [LMX adapter: archive.lm2:3954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3954)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0e9f6d0a4fac6cf0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7463)

  **Call shape [`InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7463):**

  ```lm2
  archive\lzma_sdk\InterlockedDecrement(input_addend)
  ```

  Source: [Threads.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-252) · [LMX adapter: archive.lm2:7458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7458)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b50c3dff15bacb2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7468)

  **Call shape [`InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7468):**

  ```lm2
  archive\lzma_sdk\InterlockedIncrement(input_addend)
  ```

  Source: [Threads.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-251) · [LMX adapter: archive.lm2:7458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7458)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8619afe34679b9b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7091)

  **Call shape [`MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7091):**

  ```lm2
  archive\lzma_sdk\MtCoder_Code(input_p)
  ```

  Source: [MtCoder.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-136) · [LMX adapter: archive.lm2:7086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7086)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c1e196b2e7279b82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7099)

  **Call shape [`MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7099):**

  ```lm2
  archive\lzma_sdk\MtCoder_Construct(input_p)
  ```

  Source: [MtCoder.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-134) · [LMX adapter: archive.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7095)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_996a3b21e3253d90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7104)

  **Call shape [`MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7104):**

  ```lm2
  archive\lzma_sdk\MtCoder_Destruct(input_p)
  ```

  Source: [MtCoder.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=en#line-135) · [LMX adapter: archive.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7095)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_24b6c73f3d88ef09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7168)

  **Call shape [`MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7168):**

  ```lm2
  archive\lzma_sdk\MtProgress_GetError(input_p)
  ```

  <a id="worked-capi_0572204ee180fa13"></a>
  **LMX example · `MtProgress_GetError`**

  Collect the inputs of `MtProgress_GetError` in one method description.

  ```lm2
  ReadMtProgressGetError:
      @archive\lzma_sdk\CMtProgress: p
      return: archive\lzma_sdk\SRes
      run:
          return: archive\lzma_sdk\MtProgress_GetError(p)
  ```

  Calling `run` yields a `SRes` value that another method of the same input type can receive.

  Source: [MtDec.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-36) · [LMX adapter: archive.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7162) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7162)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0572204ee180fa13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5599)

  **Call shape [`MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5599):**

  ```lm2
  archive\lzma_sdk\MtProgress_Init(input_p input_progress)
  ```

  Source: [MtDec.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-33) · [LMX adapter: archive.lm2:5592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5592) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5592)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_378cd2be3c74be7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5626)

  **Call shape [`MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5626):**

  ```lm2
  archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
  ```

  Source: [MtDec.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-35) · [LMX adapter: archive.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5616) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5616)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_700ad6e3c0bcadef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7174)

  **Call shape [`MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7174):**

  ```lm2
  archive\lzma_sdk\MtProgress_Progress_ST(input_p)
  ```

  Source: [MtDec.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-34) · [LMX adapter: archive.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7162) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7162)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d634784551208bb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5611)

  **Call shape [`MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5611):**

  ```lm2
  archive\lzma_sdk\MtProgress_SetError(input_p input_res)
  ```

  Source: [MtDec.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-37) · [LMX adapter: archive.lm2:5604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5604) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5604)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1c7a3683e020d9ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7282)

  **Call shape [`Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7282):**

  ```lm2
  archive\lzma_sdk\Semaphore_Close(input_p)
  ```

  Source: [Threads.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-238) · [LMX adapter: archive.lm2:7277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7277)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cbbac3ae80ea81f9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7287)

  **Call shape [`Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7287):**

  ```lm2
  archive\lzma_sdk\Semaphore_Release1(input_p)
  ```

  Source: [Threads.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-184) · [LMX adapter: archive.lm2:7277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7277)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5066e7d365b195a9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5703)

  **Call shape [`Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5703):**

  ```lm2
  archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
  ```

  Source: [Threads.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-183) · [LMX adapter: archive.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5696)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2db4164d6bc8d494).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7292)

  **Call shape [`Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7292):**

  ```lm2
  archive\lzma_sdk\Semaphore_Wait(input_p)
  ```

  Source: [Threads.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-237) · [LMX adapter: archive.lm2:7277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7277)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c2112f2f32071215).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7362)

  **Call shape [`ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7362):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
  ```

  Source: [Threads.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-157) · [LMX adapter: archive.lm2:7357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7357) · [Threads.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-154) · [LMX adapter: archive.lm2:7357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7357)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e78321a45061d3f5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L5909)

  **Call shape [`ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L5909):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
  ```

  Source: [Threads.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-156) · [LMX adapter: archive.lm2:5901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5901) · [Threads.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-154) · [LMX adapter: archive.lm2:5901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5901)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a024fae4902e247a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7347)

  **Call shape [`Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7347):**

  ```lm2
  archive\lzma_sdk\Thread_Close(input_p)
  ```

  Source: [Threads.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-83) · [LMX adapter: archive.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7342)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_256df3f9057a57c2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7352)

  **Call shape [`Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7352):**

  ```lm2
  archive\lzma_sdk\Thread_Wait_Close(input_p)
  ```

  Source: [Threads.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-140) · [LMX adapter: archive.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7342)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2264742d1be4ffc3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L14667)

  **Call shape [`ZSTD_CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L14667):**

  ```lm2
  archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
  ```

  **C implementation:** [zstd.c:24928](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24928)

  Source: [zstd.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1985) · [LMX adapter: archive.lm2:14660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14660)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7e3f469b101f525b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1985 (zstd: ZSTD_CCtx_refThreadPool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1985) · [LMX adapter: archive.lm2:14660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14660)

### Processor capabilities

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `pc`, `state` | For instruction transforms, data is the mutable byte buffer, size its length and pc the block’s starting address; state carries information between chunks. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | System-query or configuration arguments: a string buffer, the selected CPUID function, page settings and an allocation threshold. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6565)

  **Call shape [`CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6565):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AES()
  ```

  **C implementation — source variants:** [CpuArch.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-459) · [CpuArch.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-855)

  Source: [CpuArch.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-679) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c582f59ae58c28ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6573)

  #define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

  **Call shape [`CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6573):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX()
  ```

  **C implementation:** [CpuArch.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-646)

  Source: [CpuArch.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-638) · [CpuArch.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-680) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_52cfaa9f009e8a94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6578)

  **Call shape [`CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6578):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX2()
  ```

  **C implementation:** [CpuArch.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-706)

  Source: [CpuArch.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-681) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a47506ef3bc93ebb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6583)

  **Call shape [`CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6583):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
  ```

  **C implementation:** [CpuArch.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-722)

  Source: [CpuArch.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-682) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d7824457f35ea9ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6588)

  **Call shape [`CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6588):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CMOV()
  ```

  **C implementation:** [CpuArch.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-421)

  Source: [CpuArch.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-684) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f04d01dd518d977e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6598)

  **Call shape [`CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6598):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRYPTO()
  ```

  **C implementation:** [CpuArch.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-788)

  Source: [CpuArch.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-699) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_565a367ae57cb878).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6603)

  **Call shape [`CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6603):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_NEON()
  ```

  **C implementation — source variants:** [CpuArch.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-789) · [CpuArch.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-830) · [CpuArch.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-904) · [CpuArch.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-920)

  Source: [CpuArch.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-696) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c8150c777608f132).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6608)

  **Call shape [`CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6608):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_PageGB()
  ```

  **C implementation:** [CpuArch.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-767)

  Source: [CpuArch.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-691) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7c7518aadd760ace).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6634)

  **Call shape [`CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6634):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE()
  ```

  **C implementation:** [CpuArch.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-429)

  Source: [CpuArch.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-685) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9da3ab7cee06be3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6639)

  **Call shape [`CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6639):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE2()
  ```

  **C implementation:** [CpuArch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-438)

  Source: [CpuArch.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-686) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4af4cf51e493b35e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6644)

  **Call shape [`CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6644):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE41()
  ```

  **C implementation:** [CpuArch.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-469)

  Source: [CpuArch.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-688) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ffccfa8f4b710e81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6649)

  **Call shape [`CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6649):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSSE3()
  ```

  **C implementation:** [CpuArch.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-464)

  Source: [CpuArch.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-687) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bb2ed2a38975b3de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6654)

  **Call shape [`CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6654):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
  ```

  **C implementation:** [CpuArch.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-750)

  Source: [CpuArch.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-683) · [LMX adapter: archive.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8010c6263cdb9338).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4979)

  **Call shape [`z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4979):**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
  ```

  Source: [Bra.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-27) · [LMX adapter: archive.lm2:4967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4967)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ff151bc923abdc1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4858)

  **Call shape [`z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4858):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-34) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0c9ce546919d813e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4874)

  **Call shape [`z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4874):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-36) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_35bfc5d3cd7c5b31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4890)

  **Call shape [`z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4890):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-35) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_eef83e40d737c30b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4906)

  **Call shape [`z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4906):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-39) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_83b03597fad83491).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4922)

  **Call shape [`z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4922):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-37) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_18ed28288f3866e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4938)

  **Call shape [`z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4938):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-40) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_dc33850622dff097).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4954)

  **Call shape [`z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4954):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
  ```

  Source: [Bra.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-38) · [LMX adapter: archive.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4848)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_faec3c867d44ea03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L4789)

  **Call shape [`z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L4789):**

  ```lm2
  archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
  ```

  Source: [Alloc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=en#line-51) · [LMX adapter: archive.lm2:4780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4780)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c062609fa27ee2a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6231)

  SwapBytes.h -- Byte Swap conversion filter 2023-04-02 : Igor Pavlov : Public domain

  **Call shape [`z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6231):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
  ```

  <a id="worked-capi_af4a9199a63fb5ff"></a>
  **LMX example · `z7_SwapBytes2`**

  Count calls to `z7_SwapBytes2` while processing the next item.

  ```lm2
  if: hasItem
      archive\lzma_sdk\z7_SwapBytes2(data numItems)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SwapBytes.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-1) · [LMX adapter: archive.lm2:6223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6223) · [SwapBytes.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-11) · [LMX adapter: archive.lm2:6223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6223)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_af4a9199a63fb5ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6346)

  **Call shape [`z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6346):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
  ```

  Source: [SwapBytes.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-12) · [LMX adapter: archive.lm2:6340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6340)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5458b0869ad0b376).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6710)

  **Call shape [`z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6710):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytesPrepare()
  ```

  Source: [SwapBytes.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=en#line-13) · [LMX adapter: archive.lm2:6689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5a9b04cfcbe9285d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4831)

  MY_HWCAP_CHECK_FUNC (SHA3)

  **Call shape [`z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4831):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
  ```

  **C implementation:** [CpuArch.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-956)

  Source: [CpuArch.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-942) · [CpuArch.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-713) · [LMX adapter: archive.lm2:4821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4821)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_19e9ddf857a22d2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4816)

  **Call shape [`z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4816):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
  ```

  **C implementation:** [CpuArch.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-961)

  Source: [CpuArch.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-714) · [LMX adapter: archive.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4809)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3108367a2ce8d9cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4748)

  **Call shape [`z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4748):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
  ```

  **C implementation — source variants:** [CpuArch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-84) · [CpuArch.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-147) · [CpuArch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-195)

  Source: [CpuArch.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-671) · [LMX adapter: archive.lm2:4741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4741)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_63c63ab0931369dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6686)

  **Call shape [`z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6686):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
  ```

  **C implementation — source variants:** [CpuArch.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-152) · [CpuArch.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=en#line-161)

  Source: [CpuArch.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=en#line-672) · [LMX adapter: archive.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ca4d8666c20ba872).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Keys and block encryption

| Arguments | Purpose and use |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | AES state, initialization vector and key. keySize is measured in bytes and is 16, 24 or 32; iv contains 16 bytes. |
| `data`, `numBlocks` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6314)

  ivAes - 16-byte aligned pointer to iv+keyMode+roundKeys sequence: UInt32[AES_NUM_IVMRK_WORDS]

  **Call shape [`AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6314):**

  ```lm2
  archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
  ```

  Source: [Aes.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-27) · [LMX adapter: archive.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6307) · [Aes.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-28) · [LMX adapter: archive.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6307)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2676b74105034e19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6286)

  **Call shape [`AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6286):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-49) · [LMX adapter: archive.lm2:6236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_20946b57b8db9665).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6294)

  **Call shape [`AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6294):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-53) · [LMX adapter: archive.lm2:6236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_05da4b3a9aca36f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6302)

  **Call shape [`AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6302):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-56) · [LMX adapter: archive.lm2:6236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6236)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a0c674a8a37988a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6663)

  Call AesGenTables one time before other AES functions

  **Call shape [`AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6663):**

  ```lm2
  archive\lzma_sdk\AesGenTables()
  ```

  <a id="worked-capi_fc7b57454c26dcce"></a>
  **LMX example · `AesGenTables`**

  Count calls to `AesGenTables` while processing the next item.

  ```lm2
  if: hasItem
      archive\lzma_sdk\AesGenTables()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [Aes.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-13) · [LMX adapter: archive.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6657) · [Aes.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-14) · [LMX adapter: archive.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6657)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fc7b57454c26dcce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6328)

  **Call shape [`Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6328):**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
  ```

  Source: [Aes.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-25) · [LMX adapter: archive.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6319)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7892b6e326a9b602).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Codec parameters and version information

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Expected input size, window limit or compression level. These settings control context operation and memory estimates. |
| `result`, `err`, `functionResult`, `code` | A result to check for an error, or an error code to translate to diagnostic text. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2664)

  Same as LZ4_compress_fast(), using an externally allocated memory space for its state. Use LZ4_sizeofState() to know how much memory must be allocated, and allocate it on 8-bytes boundaries (using `malloc()` typically). Then, provide this buffer as `void* state` to compression function.

  **Call shape [`LZ4_sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2664):**

  ```lm2
  archive\lz4\sizeofState()
  ```

  **C implementation:** [lz4.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-780)

  Source: [lz4.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-246) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650) · [lz4.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-252) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a3e61d7d0c1b5b30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:252 (lz4: LZ4_sizeofState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-252) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650)

- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2672)

  Same as LZ4_compress_HC(), but using an externally allocated memory segment for `state`. `state` size is provided by LZ4_sizeofStateHC(). Memory segment must be aligned on 8-bytes boundaries (which a normal malloc() should do properly).

  **Call shape [`LZ4_sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2672):**

  ```lm2
  archive\lz4\sizeofStateHC()
  ```

  **C implementation:** [lz4hc.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1586)

  Source: [lz4hc.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-77) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650) · [lz4hc.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-82) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_1622b4c3fd922208).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2678)

  < library version number; useful to check dll version; requires v1.3.0+

  **Call shape [`LZ4_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2678):**

  ```lm2
  archive\lz4\versionNumber()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -************************************
  Local Utils
  ************************************

  </details>

  **C implementation:** [lz4.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-777)

  Source: [lz4.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-774) · [lz4.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-146) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f872f19f87a72ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:146 (lz4: LZ4_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-146) · [LMX adapter: archive.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2650)

- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L2647)

  < library version string; useful to check dll version; requires v1.7.5+

  **Call shape [`LZ4_versionString`](../../docs/core_catalog/bindings/archive.lm2#L2647):**

  ```lm2
  archive\lz4\versionString()
  ```

  **C implementation:** [lz4.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-778)

  Source: [lz4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-147) · [LMX adapter: archive.lm2:2641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2641)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_0e8e0a9aaf11a490).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:147 (lz4: LZ4_versionString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-147) · [LMX adapter: archive.lm2:2641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2641)

- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3819)

  **Call shape [`XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3819):**

  ```lm2
  archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
  ```

  Source: [Xz.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-104) · [LMX adapter: archive.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3814)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_35830e5254859224).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L14922)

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

  **Call shape [`ZSTD_CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L14922):**

  ```lm2
  archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
  ```

  **C implementation:** [zstd.c:24813](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24813)

  Source: [zstd.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-597) · [LMX adapter: archive.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14905) · [zstd.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-612) · [LMX adapter: archive.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14905)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e32c63bc2283ddaf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:612 (zstd: ZSTD_CCtx_setPledgedSrcSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-612) · [LMX adapter: archive.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14905)

- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15899)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15899):**

  ```lm2
  archive\zstd\CStreamInSize()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  However, note that these recommendations are from the perspective of a C caller program.
  If the streaming interface is invoked from some other language,
  especially managed ones such as Java or Go, through a foreign function interface such as jni or cgo,
  a major performance rule is to reduce crossing such interface to an absolute minimum.
  It's not rare that performance ends being spent more into the interface, rather than compression itself.
  In which cases, prefer using large buffers, as large as practical,
  for both input and output, to reduce the nb of roundtrips.

  </details>

  **C implementation:** [zstd.c:29544](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29544)

  Source: [zstd.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-859) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890) · [zstd.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-872) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4ae0e367a636eb2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:872 (zstd: ZSTD_CStreamInSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-872) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15905)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15905):**

  ```lm2
  archive\zstd\CStreamOutSize()
  ```

  **C implementation:** [zstd.c:29546](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29546)

  Source: [zstd.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-873) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890) · [streaming_compression.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=en#line-33)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1ba8316f8ac7e521).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:873 (zstd: ZSTD_CStreamOutSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-873) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15911)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15911):**

  ```lm2
  archive\zstd\DStreamInSize()
  ```

  <a id="worked-capi_4d8d9157edf28331"></a>
  **LMX example · `ZSTD_DStreamInSize`**

  Compare the result of `DStreamInSize` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := archive\zstd\DStreamInSize()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [zstd.c:44891](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44891)

  Source: [zstd.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-983) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890) · [streaming_decompression.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=en#line-20)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4d8d9157edf28331).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:983 (zstd: ZSTD_DStreamInSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-983) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15918)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15918):**

  ```lm2
  archive\zstd\DStreamOutSize()
  ```

  **C implementation:** [zstd.c:44892](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44892)

  Source: [zstd.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-984) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890) · [streaming_decompression.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=en#line-23)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c144a9956e42118b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:984 (zstd: ZSTD_DStreamOutSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-984) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14045)

  ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation. This is useful in combination with ZSTD_initStatic(), which makes it possible to employ a static buffer for ZSTD_CCtx* state.

  **Call shape [`ZSTD_estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14045):**

  ```lm2
  archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ZSTD_estimateCCtxSize() will provide a memory budget large enough
  to compress data of any size using one-shot compression ZSTD_compressCCtx() or ZSTD_compress2()
  associated with any compression level up to max specified one.
  The estimate will assume the input may be arbitrarily large,
  which is the worst case.

  Note that the size estimation is specific for one-shot compression,
  it is not valid for streaming (see ZSTD_estimateCStreamSize*())
  nor other potential ways of using a ZSTD_CCtx* state.

  When srcSize can be bound by a known and rather "small" value,
  this knowledge can be used to provide a tighter budget estimation
  because the ZSTD_CCtx* state will need less memory for small inputs.
  This tighter estimation can be provided by employing more advanced functions
  ZSTD_estimateCCtxSize_usingCParams(), which can be used in tandem with ZSTD_getCParams(),
  and ZSTD_estimateCCtxSize_usingCCtxParams(), which can be used in tandem with ZSTD_CCtxParams_setParameter().
  Both can be used to estimate memory using custom compression parameters and arbitrary srcSize limits.

  Note : only single-threaded compression is supported.
  ZSTD_estimateCCtxSize_usingCCtxParams() will return an error code if ZSTD_c_nbWorkers is >= 1.

  </details>

  **C implementation:** [zstd.c:25407](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25407)

  Source: [zstd.h:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1826) · [LMX adapter: archive.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14037) · [zstd.h:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1853) · [LMX adapter: archive.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14037)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_71d2b336e05d254d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1853 (zstd: ZSTD_estimateCCtxSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1853) · [LMX adapter: archive.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14037)

- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14054)

  ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one. It will also consider src size to be arbitrarily "large", which is a worst case scenario. If srcSize is known to always be small, ZSTD_estimateCStreamSize_usingCParams() can provide a tighter estimation.

  **Call shape [`ZSTD_estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14054):**

  ```lm2
  archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one. It will also consider src size to be arbitrarily "large", which is a worst case scenario. If srcSize is known to always be small, ZSTD_estimateCStreamSize_usingCParams() can provide a tighter estimation.

  ZSTD_estimateCStreamSize_usingCParams() can be used in tandem with ZSTD_getCParams() to create cParams from compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams() can be used in tandem with ZSTD_CCtxParams_setParameter(). Only single-threaded compression is supported.

  This function will return an error code if ZSTD_c_nbWorkers is >= 1. Note : CStream size estimation is only correct for single-threaded compression. ZSTD_estimateCStreamSize_usingCCtxParams() will return an error code if ZSTD_c_nbWorkers is >= 1.

  Note 2 : ZSTD_estimateCStreamSize* functions are not compatible with the Block-Level Sequence Producer API at this time. Size estimates assume that no external sequence producer is registered.

  ZSTD_DStream memory budget depends on frame's window Size.
  This information can be passed manually, using ZSTD_estimateDStreamSize,
  or deducted from a valid frame Header, using ZSTD_estimateDStreamSize_fromFrame();
  Any frame requesting a window size larger than max specified one will be rejected.
  Note : if streaming is init with function ZSTD_init?Stream_usingDict(),
  an internal ?Dict will be created, which additional size is not estimated here.
  In this case, get total size by adding ZSTD_estimate?DictSize

  </details>

  **C implementation:** [zstd.c:25466](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25466)

  Source: [zstd.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1858) · [LMX adapter: archive.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14037) · [zstd.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1878) · [LMX adapter: archive.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14037)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_54b1dee9d87ca3d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1878 (zstd: ZSTD_estimateCStreamSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1878) · [LMX adapter: archive.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14037)

- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15923)

  **Call shape [`ZSTD_estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15923):**

  ```lm2
  archive\zstd\estimateDCtxSize()
  ```

  **C implementation:** [zstd.c:43353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43353)

  Source: [zstd.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1856) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4593046add561c9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1856 (zstd: ZSTD_estimateDCtxSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1856) · [LMX adapter: archive.lm2:15890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15890)

- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16217)

  **Call shape [`ZSTD_estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16217):**

  ```lm2
  archive\zstd\estimateDStreamSize(input_maxWindowSize)
  ```

  **C implementation:** [zstd.c:45200](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45200)

  Source: [zstd.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1881) · [LMX adapter: archive.lm2:16212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16212)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b12d9dc9727f1800).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1881 (zstd: ZSTD_estimateDStreamSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1881) · [LMX adapter: archive.lm2:16212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16212)

- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16208)

  convert a result into an error code, which can be compared to error enum list

  **Call shape [`ZSTD_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16208):**

  ```lm2
  archive\zstd\getErrorCode(input_functionResult)
  ```

  **C implementation:** [zstd.c:16061](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16061)

  Source: [zstd.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-282) · [LMX adapter: archive.lm2:16202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16202)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_76814638b8f45501).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:282 (zstd: ZSTD_getErrorCode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-282) · [LMX adapter: archive.lm2:16202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16202)

- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16236)

  < provides readable string from a function result

  **Call shape [`ZSTD_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16236):**

  ```lm2
  archive\zstd\getErrorName(input_result)
  ```

  **C implementation:** [zstd.c:16057](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16057)

  Source: [zstd.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-283) · [LMX adapter: archive.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16230)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_44bbfeb8d8ce01cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:283 (zstd: ZSTD_getErrorName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-283) · [LMX adapter: archive.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16230)

- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L13751)

  < Same as ZSTD_getErrorName, but using a `ZSTD_ErrorCode` enum argument

  **Call shape [`ZSTD_getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L13751):**

  ```lm2
  archive\zstd\getErrorString(input_code)
  ```

  **C implementation:** [zstd.c:16065](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16065)

  Source: [zstd_errors.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=en#line-100) · [LMX adapter: archive.lm2:13745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13745)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_58f634ae736cf2c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd_errors.h:100 (zstd: ZSTD_getErrorString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=en#line-100) · [LMX adapter: archive.lm2:13745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13745)

- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5)

  **Call form `ZSTD_initCStream_srcSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29654](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29654)

  Source: [zstd.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2714) · [LMX description: archives_zstd.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2714 (zstd: ZSTD_initCStream_srcSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2714) · [LMX description: archives_zstd.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-214)

- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L16247)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_isError`](../../docs/core_catalog/bindings/archive.lm2#L16247):**

  ```lm2
  archive\zstd\isError(input_result)
  ```

  **C implementation:** [zstd.c:16053](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16053)

  Source: [zstd.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-276) · [LMX adapter: archive.lm2:16240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16240) · [zstd.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-281) · [LMX adapter: archive.lm2:16240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16240)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9dd75f33780541a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:281 (zstd: ZSTD_isError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-281) · [LMX adapter: archive.lm2:16240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16240)

- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16090)

  ZSTD_sizeof_*() : Requires v1.4.0+ These functions give the _current_ memory usage of selected object. Note that object memory usage can evolve (increase or decrease) over time.

  **Call shape [`ZSTD_sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16090):**

  ```lm2
  archive\zstd\sizeof_CCtx(input_cctx)
  ```

  **C implementation:** [zstd.c:23781](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23781)

  Source: [zstd.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1303) · [LMX adapter: archive.lm2:16083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16083) · [zstd.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1306) · [LMX adapter: archive.lm2:16083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16083)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_94accdbfaea32920).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1306 (zstd: ZSTD_sizeof_CCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1306) · [LMX adapter: archive.lm2:16083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16083)

- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16137)

  **Call shape [`ZSTD_sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16137):**

  ```lm2
  archive\zstd\sizeof_CStream(input_zcs)
  ```

  **C implementation:** [zstd.c:23791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23791)

  Source: [zstd.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1308) · [LMX adapter: archive.lm2:16132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16132)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ca2a92c5df8c382a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1308 (zstd: ZSTD_sizeof_CStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1308) · [LMX adapter: archive.lm2:16132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16132)

- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16147)

  **Call shape [`ZSTD_sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16147):**

  ```lm2
  archive\zstd\sizeof_DCtx(input_dctx)
  ```

  **C implementation:** [zstd.c:43345](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43345)

  Source: [zstd.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1307) · [LMX adapter: archive.lm2:16142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16142)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0831aef15fc5b10a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1307 (zstd: ZSTD_sizeof_DCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1307) · [LMX adapter: archive.lm2:16142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16142)

- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16179)

  **Call shape [`ZSTD_sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16179):**

  ```lm2
  archive\zstd\sizeof_DStream(input_zds)
  ```

  **C implementation:** [zstd.c:45172](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45172)

  Source: [zstd.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1309) · [LMX adapter: archive.lm2:16174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16174)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_df7c54bc0fbf57d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1309 (zstd: ZSTD_sizeof_DStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1309) · [LMX adapter: archive.lm2:16174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16174)

- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15932)

  Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).

  **LMX example:**

  ```lm2
  archive\zstd\versionNumber()
  ```

  Expected result — `10600`.

  **Call shape [`ZSTD_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15932):**

  ```lm2
  archive\zstd\versionNumber()
  ```

  **C implementation:** [zstd.c:16041](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16041)

  Source: [zstd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-117) · [LMX adapter: archive.lm2:15926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15926) · [zstd.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-119) · [LMX adapter: archive.lm2:15926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15926)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4ff949c990ba23b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:119 (zstd: ZSTD_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-119) · [LMX adapter: archive.lm2:15926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15926)

- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L15813)

  Return runtime library version, like "1.4.5". Requires v1.3.0+.

  **Call shape [`ZSTD_versionString`](../../docs/core_catalog/bindings/archive.lm2#L15813):**

  ```lm2
  archive\zstd\versionString()
  ```

  **C implementation:** [zstd.c:16043](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16043)

  Source: [zstd.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-126) · [LMX adapter: archive.lm2:15807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15807) · [zstd.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-128) · [LMX adapter: archive.lm2:15807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15807)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fb3d37ab8d5de945).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:128 (zstd: ZSTD_versionString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-128) · [LMX adapter: archive.lm2:15807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15807)

- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L8346)

  **Call shape [`zError`](../../docs/core_catalog/bindings/archive.lm2#L8346):**

  ```lm2
  archive\miniz\zError(input_err)
  ```

  **Implementation in header:** [miniz.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591) · [LMX adapter: archive.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8335)

  Source: [miniz.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591) · [LMX adapter: archive.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8335)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_60cab15d4f2f811e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:591 (miniz: zError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-591) · [LMX adapter: archive.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8335)

- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8341)

  Returns a string description of the specified error code, or NULL if the error code is invalid.

  **Call shape [`mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8341):**

  ```lm2
  archive\miniz\mz_error(input_err)
  ```

  **C implementation:** [miniz.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-599)

  Source: [miniz.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-447) · [LMX adapter: archive.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8335) · [miniz.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-448) · [LMX adapter: archive.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8335)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4b26e7e3cf4f523a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:448 (miniz: mz_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-448) · [LMX adapter: archive.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8335)

- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10177)

  Returns the version string of miniz.c.

  **Call shape [`mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10177):**

  ```lm2
  archive\miniz\mz_version()
  ```

  **C implementation:** [miniz.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-182)

  Source: [miniz.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-351) · [LMX adapter: archive.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10171) · [miniz.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-352) · [LMX adapter: archive.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10171)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_52afddc21123888e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:352 (miniz: mz_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-352) · [LMX adapter: archive.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10171)

- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13129)

  basic functions

  **Call shape [`zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13129):**

  ```lm2
  archive\zlib\zlibVersion()
  ```

  **C implementation:** [zutil.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-27)

  Source: [zlib.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-222) · [LMX adapter: archive.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13123) · [zlib.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-224) · [LMX adapter: archive.lm2:13123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c55900f765c0a145).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L12205)

  undocumented functions (not part of the zlib API)

  **Call shape [`zError`](../../docs/core_catalog/bindings/archive.lm2#L12205):**

  ```lm2
  archive\zlib\zError(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported to allow conversion of error code to string for compress() and
  uncompress()

  </details>

  **C implementation:** [zutil.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-139)

  Source: [zutil.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-136) · [zlib.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2043) · [LMX adapter: archive.lm2:12199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8b91dc377e55149b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

<a id="example-capi_4ff949c990ba23b6"></a>
#### LMX example · `ZSTD_versionNumber`

Check for Zstandard 1.6.0 or later. The version number combines the major part times 10,000, the minor part times 100 and the patch number.

```lm2
HasZstd16:
    return: int
    run:
        uint: version := archive\zstd\versionNumber()
        return: version >= 10600
```

Version 1.6.0 gives 10600. A single numeric comparison covers all three parts.

[`ZSTD_versionNumber`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4ff949c990ba23b6) · [Reference inputs](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L57)

**Practical examples**

- [Read the decoded size from a Zstandard frame](../../docs/core_catalog/bindings/help/archives_zstd.md#scenario-zstd-frame-size)
- [Reuse one context for different messages](../../docs/core_catalog/bindings/help/archives_zstd.md#scenario-zstd-reuse-context)

### Stream state and algorithm helpers

| Arguments | Meaning and use |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | A file stream, byte buffer and its length; offset/origin select a position, while filename or fd selects the source. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Repeated-sequence search state: length limit, current position and match candidate; distances receives match lengths and distances. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6764)

  Delta.h -- Delta converter 2023-03-03 : Igor Pavlov : Public domain

  **Call shape [`Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6764):**

  ```lm2
  archive\lzma_sdk\Delta_Init(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Delta.c -- Delta converter
  2021-02-09 : Igor Pavlov : Public domain

  </details>

  **C implementation:** [Delta.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-8)

  Source: [Delta.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-1) · [Delta.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-1) · [LMX adapter: archive.lm2:6757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6757)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a5ff9fe9acfe68f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4736)

  **Call shape [`GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4736):**

  ```lm2
  archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
  ```

  Source: [LzFind.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-117) · [LMX adapter: archive.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_76e59a883c275a6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7453)

  #pragma message(" ==== _GNU_SOURCE set") we need _GNU_SOURCE for cpu_set_t, if we compile for MUSL

  **Call shape [`HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7453):**

  ```lm2
  archive\lzma_sdk\HandlePtr_Close(input_h)
  ```

  Source: [Threads.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-21) · [LMX adapter: archive.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7447) · [Threads.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=en#line-41) · [LMX adapter: archive.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7447)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_231a075e47eb45ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6358)

  Sort.h -- Sort functions : Igor Pavlov : Public domain

  **Call shape [`HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6358):**

  ```lm2
  archive\lzma_sdk\HeapSort(input_p input_size)
  ```

  Source: [Sort.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSort.h&lang=en#line-1) · [LMX adapter: archive.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6350) · [Sort.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSort.h&lang=en#line-11) · [LMX adapter: archive.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6350)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c92c38cdfc7401b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L2468)

  v1.9.0+ An LZ4_stream_t structure must be initialized at least once. This is automatically done when invoking LZ4_createStream(), but it's not when the structure is simply declared on stack (for example).

  **Call shape [`LZ4_initStream`](../../docs/core_catalog/bindings/archive.lm2#L2468):**

  ```lm2
  archive\lz4\initStream(input_stateBuffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use LZ4_initStream() to properly initialize a newly declared LZ4_stream_t.
  It can also initialize any arbitrary buffer of sufficient size,
  and will @return a pointer of proper type upon initialization.

  Note : initialization fails if size and alignment conditions are not respected.
  In which case, the function will @return NULL.
  Note2: An LZ4_stream_t structure guarantees correct alignment and size.
  Note3: Before v1.9.0, use LZ4_resetStream() instead

  </details>

  **C implementation:** [lz4.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1682)

  Source: [lz4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-752) · [LMX adapter: archive.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2459) · [lz4.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-766) · [LMX adapter: archive.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2459)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4d134e20d5a29623).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:766 (lz4: LZ4_initStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-766) · [LMX adapter: archive.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2459)

- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2455)

  v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t. Before v1.9.0 : use LZ4_resetStreamHC() instead

  **Call shape [`LZ4_initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2455):**

  ```lm2
  archive\lz4\initStreamHC(input_buffer input_size)
  ```

  **C implementation:** [lz4hc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1675)

  Source: [lz4hc.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-281) · [LMX adapter: archive.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2446) · [lz4hc.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-285) · [LMX adapter: archive.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2446)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2ca520f16aa82984).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4)

  deprecated (v1.11.0) LZ4_resetStream(s) is replaced by LZ4_initStream(s, sizeof(*s)) : same behavior, @s may contain garbage. To start a new stream on an already initialized state, LZ4_resetStream_fast(s) is faster.

  **Call form `LZ4_resetStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  <details>
  <summary>Details from the library documentation</summary>

  resetStream is now deprecated,
  prefer initStream() which is more general

  </details>

  **C implementation:** [lz4.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1694)

  Source: [lz4.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1692) · [lz4.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-859) · [LMX description: systems_lz4.lmx:155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-155)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:863 (lz4: LZ4_resetStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-863) · [LMX description: systems_lz4.lmx:155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-155)

- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24)

  deprecated (v1.11.0) LZ4_resetStreamHC(s, level) is replaced by : LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, level); Same behavior : @s may contain garbage, and is initialized as a state of sizeof(LZ4_streamHC_t) bytes. To start a new stream on an already initialized state, LZ4_resetStreamHC_fast(s, level) alone is faster.

  **Call form `LZ4_resetStreamHC`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  <details>
  <summary>Details from the library documentation</summary>

  initializes arbitrary data, as LZ4_initStreamHC() : its extension marker can't be trusted

  </details>

  **C implementation:** [lz4hc.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1698)

  Source: [lz4hc.c:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1697) · [lz4hc.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-297) · [LMX description: systems_lz4.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-156)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2074)

  These functions compress data in successive blocks of any size, using previous blocks as dictionary, to improve compression ratio. One key assumption is that previous blocks (up to 64 KB) remain read-accessible while compressing next blocks. There is an exception for ring buffers, which can be smaller than 64 KB. Ring-buffer scenario is automatically detected and handled within LZ4_compress_HC_continue().

  **Call shape [`LZ4_resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2074):**

  ```lm2
  archive\lz4\resetStreamHC_fast(input_streamHCPtr input_compressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Before starting compression, state must be allocated and properly initialized.
  LZ4_createStreamHC() does both, though compression level is set to LZ4HC_CLEVEL_DEFAULT.

  Selecting the compression level can be done with LZ4_resetStreamHC_fast() (starts a new stream)
  or LZ4_setCompressionLevel() (anytime, between blocks in the same stream) (experimental).
  LZ4_resetStreamHC_fast() only works on states which have been properly initialized at least once,
  which is automatically the case when state is created using LZ4_createStreamHC().

  After reset, a first "fictional block" can be designated as initial dictionary,
  using LZ4_loadDictHC() (Optional).

  Note: In order for LZ4_loadDictHC() to create the correct data structure,
  it is essential to set the compression level _before_ loading the dictionary.

  Invoke LZ4_compress_HC_continue() to compress each successive block.
  The number of blocks is unlimited.
  Previous input blocks, including initial dictionary when present,
  must remain accessible and unmodified during compression.

  It's allowed to update compression level anytime between blocks,
  using LZ4_setCompressionLevel() (experimental).

  buffer should be sized to handle worst case scenarios
  (see LZ4_compressBound(), it ensures compression success).
  In case of failure, the API does not guarantee recovery,
  so the state _must_ be reset.
  To ensure compression success
  whenever @dst buffer size cannot be made >= LZ4_compressBound(),
  consider using LZ4_compress_HC_continue_destSize().

  Whenever previous input blocks can't be preserved unmodified in-place during compression of next blocks,
  it's possible to copy the last blocks into a more stable memory space, using LZ4_saveDictHC().
  Return value of LZ4_saveDictHC() is the size of dictionary effectively saved into 'safeBuffer' (<= 64 KB)

  After completing a streaming compression,
  it's possible to start a new stream of blocks, using the same LZ4_streamHC_t state,
  just by resetting it, using LZ4_resetStreamHC_fast().

  </details>

  **C implementation:** [lz4hc.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1704)

  Source: [lz4hc.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-115) · [LMX adapter: archive.lm2:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2063) · [lz4hc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-160) · [LMX adapter: archive.lm2:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2063)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_d6d68f9b9b0081ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2844)

  v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).

  **Call shape [`LZ4_resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2844):**

  ```lm2
  archive\lz4\resetStream_fast(input_streamPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An LZ4_stream_t must be initialized once before usage.
  This is automatically done when created by LZ4_createStream().
  However, should the LZ4_stream_t be simply declared on stack (for example),
  it's necessary to initialize it first, using LZ4_initStream().

  After init, start any new stream with LZ4_resetStream_fast().
  A same LZ4_stream_t can be re-used multiple times consecutively
  and compress multiple streams,
  provided that it starts each new stream with LZ4_resetStream_fast().

  LZ4_resetStream_fast() is much faster than LZ4_initStream(),
  but is not compatible with memory regions containing garbage data.

  Note: it's only useful to call LZ4_resetStream_fast()
  in the context of streaming compression.
  The *extState* functions perform their own resets.
  Invoking LZ4_resetStream_fast() before is redundant, and even counterproductive.

  </details>

  **C implementation:** [lz4.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1700)

  Source: [lz4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-345) · [LMX adapter: archive.lm2:2838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2838) · [lz4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-367) · [LMX adapter: archive.lm2:2838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2838)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c044169c122a1ba6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:367 (lz4: LZ4_resetStream_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-367) · [LMX adapter: archive.lm2:2838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2838)

- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6693)

  **Call shape [`LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6693):**

  ```lm2
  archive\lzma_sdk\LoadSecurityDlls()
  ```

  Source: [DllSecur.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=en#line-14) · [LMX adapter: archive.lm2:6689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0c8db74485af222b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6698)

  **Call shape [`LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6698):**

  ```lm2
  archive\lzma_sdk\LzFindPrepare()
  ```

  Source: [LzFind.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-156) · [LMX adapter: archive.lm2:6689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6689)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_83e70464d4cc3ad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7076)

  only for Mt part

  **Call shape [`MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7076):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Construct(input_p)
  ```

  Source: [LzFindMt.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-100) · [LMX adapter: archive.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7071) · [LzFindMt.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-101) · [LMX adapter: archive.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7071)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2decd468b05e047f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5461)

  **Call shape [`MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5461):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
  ```

  Source: [LzFindMt.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-102) · [LMX adapter: archive.lm2:5455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5455)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f85d5c0243dc442b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7067)

  call MatchFinderMt_InitMt() before IMatchFinder::Init()

  **Call shape [`MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7067):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
  ```

  Source: [LzFindMt.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-108) · [LMX adapter: archive.lm2:7061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7061) · [LzFindMt.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-109) · [LMX adapter: archive.lm2:7061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7061)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_653465804516f13d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7081)

  **Call shape [`MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7081):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
  ```

  Source: [LzFindMt.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=en#line-110) · [LMX adapter: archive.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7071)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3f477c10165e161d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7030)

  **Call shape [`MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7030):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Construct(input_p)
  ```

  Source: [LzFind.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-72) · [LMX adapter: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7026)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9386629ab08056eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6747)

  void MatchFinder_Init(CMatchFinder *p);

  **Call shape [`MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6747):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init(input_p)
  ```

  Source: [LzFind.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-147) · [LMX adapter: archive.lm2:6742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6742) · [LzFind.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-148) · [LMX adapter: archive.lm2:6742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6742)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c4a4fe4a12ab3a91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7035)

  **Call shape [`MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7035):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_4(input_p)
  ```

  Source: [LzFind.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-146) · [LMX adapter: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7026)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7c5847136ffb4713).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7022)

  #define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

  **Call shape [`MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7022):**

  ```lm2
  archive\lzma_sdk\MatchFinder_NeedMove(input_p)
  ```

  Source: [LzFind.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-60) · [LMX adapter: archive.lm2:7015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7015) · [LzFind.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-67) · [LMX adapter: archive.lm2:7015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7015)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5101770240f841b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L4775)

  **Call shape [`MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L4775):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
  ```

  Source: [LzFind.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-103) · [LMX adapter: archive.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4767)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_04364e121ba41e3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7056)

  **Call shape [`MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7056):**

  ```lm2
  archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
  ```

  Source: [LzFind.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-70) · [LMX adapter: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7026)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_89f4e0a903af3406).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6669)

  DllSecur.h -- DLL loading for security 2023-03-03 : Igor Pavlov : Public domain

  **Call shape [`My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6669):**

  ```lm2
  archive\lzma_sdk\My_SetDefaultDllDirectories()
  ```

  Source: [DllSecur.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=en#line-1) · [LMX adapter: archive.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6657) · [DllSecur.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=en#line-13) · [LMX adapter: archive.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6657)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e9065355e35f6e3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7208)

  **Call shape [`Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7208):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Construct(input_p)
  ```

  **C implementation:** [Ppmd7.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-52)

  Source: [Ppmd7.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-106) · [LMX adapter: archive.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4ad7b33260f1f11d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5676)

  **Call shape [`Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5676):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
  ```

  **C implementation:** [Ppmd7.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-431)

  Source: [Ppmd7.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-109) · [LMX adapter: archive.lm2:5670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5670)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_463e36d7276ad98c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5691)

  **Call shape [`Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5691):**

  ```lm2
  archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
  ```

  **C implementation:** [Ppmd7.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-930)

  Source: [Ppmd7.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-135) · [LMX adapter: archive.lm2:5681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5681)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_268116de36e5df14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7213)

  **Call shape [`Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7213):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1(input_p)
  ```

  **C implementation:** [Ppmd7.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-970)

  Source: [Ppmd7.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-119) · [LMX adapter: archive.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9a420dc2b9529c3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7218)

  **Call shape [`Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7218):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1_0(input_p)
  ```

  **C implementation:** [Ppmd7.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-988)

  Source: [Ppmd7.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-120) · [LMX adapter: archive.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_67008ba256df9164).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7225)

  void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

  **Call shape [`Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7225):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update2(input_p)
  ```

  **C implementation:** [Ppmd7.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-1016)

  Source: [Ppmd7.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=en#line-1005) · [Ppmd7.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-121) · [LMX adapter: archive.lm2:7204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f4cfc7d0816c0c7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6030)

  **Call shape [`XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6030):**

  ```lm2
  archive\lzma_sdk\XzCheck_Final(input_p input_digest)
  ```

  Source: [Xz.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-97) · [LMX adapter: archive.lm2:6022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6022) · [Xz.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-93) · [LMX adapter: archive.lm2:6022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6022)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_87cb8e97d322f752).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6042)

  **Call shape [`XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6042):**

  ```lm2
  archive\lzma_sdk\XzCheck_Init(input_p input_mode)
  ```

  Source: [Xz.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-95) · [LMX adapter: archive.lm2:6035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6035) · [Xz.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-93) · [LMX adapter: archive.lm2:6035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6035)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_722b45497f850207).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6017)

  **Call shape [`XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6017):**

  ```lm2
  archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
  ```

  Source: [Xz.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-96) · [LMX adapter: archive.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6008) · [Xz.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-93) · [LMX adapter: archive.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6008)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_49f8f083c267fd22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7402)

  **Call shape [`XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7402):**

  ```lm2
  archive\lzma_sdk\XzStatInfo_Clear(input_p)
  ```

  Source: [Xz.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-502) · [LMX adapter: archive.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7397) · [Xz.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-500) · [LMX adapter: archive.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7397)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_50f69c9e8bc1bf20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7411)

  **Call shape [`Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7411):**

  ```lm2
  archive\lzma_sdk\Xz_Construct(input_p)
  ```

  Source: [Xz.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-125) · [LMX adapter: archive.lm2:7407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7407) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:7407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7407)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fcdd9923d1554325).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6066)

  **Call shape [`Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6066):**

  ```lm2
  archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
  ```

  Source: [Xz.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-106) · [LMX adapter: archive.lm2:6059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6059)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_204286e8e6b2c457).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6054)

  **Call shape [`Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6054):**

  ```lm2
  archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
  ```

  Source: [Xz.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-107) · [LMX adapter: archive.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6047)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_208413b13a59d0cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6401)

  Xz.h - Xz interface Igor Pavlov : Public domain

  **Call shape [`Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6401):**

  ```lm2
  archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
  ```

  Source: [Xz.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-1) · [LMX adapter: archive.lm2:6391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6391) · [Xz.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-24) · [LMX adapter: archive.lm2:6391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6391)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ee478932fdf30738).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6218)

  **Call shape [`Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6218):**

  ```lm2
  archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
  ```

  Source: [Xz.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-198) · [LMX adapter: archive.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6206)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_fc3533fc3bb7331a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5000)

  **Call shape [`Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5000):**

  ```lm2
  archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
  ```

  Source: [Xz.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-25) · [LMX adapter: archive.lm2:4993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4993)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e35c24a860241f74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7442)

  **Call shape [`Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7442):**

  ```lm2
  archive\lzma_sdk\Xzs_Construct(input_p)
  ```

  Source: [Xz.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-141) · [LMX adapter: archive.lm2:7437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7437) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:7437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7437)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5abc4ae0f7388288).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6189)

  Xzs_ReadBackward() must be called for empty CXzs object. Xzs_ReadBackward() can return non empty object with (p->num != 0) even in case of error.

  **Call shape [`Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6189):**

  ```lm2
  archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
  ```

  Source: [Xz.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-143) · [LMX adapter: archive.lm2:6172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6172) · [Xz.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-147) · [LMX adapter: archive.lm2:6172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6172)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3d5563a82d6a5a9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14404)

  There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled.

  **Call shape [`ZSTD_CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14404):**

  ```lm2
  archive\zstd\CCtx_reset(input_cctx input_reset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled.

  With nbWorkers >= 1, it waits for the jobs already started to complete. Compression parameters and dictionary remain unchanged. They will be used to compress next frame.

  Resetting session never fails. - The parameters : changes all parameters back to "default". This also removes any reference to any dictionary or external sequence producer. Parameters can only be changed between 2 sessions (i.e. no compression is currently ongoing) otherwise the reset fails, and function returns an error value (which can be tested using ZSTD_isError()) - Both : similar to resetting the session, followed by resetting parameters.

  </details>

  **C implementation:** [zstd.c:24966](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24966)

  Source: [zstd.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-620) · [LMX adapter: archive.lm2:14393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14393) · [zstd.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-635) · [LMX adapter: archive.lm2:14393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14393)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d7bc88eb5f8d7f87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:635 (zstd: ZSTD_CCtx_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-635) · [LMX adapter: archive.lm2:14393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14393)

- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14989)

  Return a DCtx to clean state. Session and parameters can be reset jointly or separately. ZSTD_reset_parameters can only be used when no frame is being decompressed; otherwise it returns ZSTD_error_stage_wrong without resetting the parameters. ZSTD_reset_session_and_parameters also abandons any active frame. A successful parameter reset discards any referenced prefix or dictionary. See ZSTD_DCtx_refPrefix() for the effect of a session-only reset on a prefix.

  **Result:** : 0, or an error code, which can be tested with ZSTD_isError()

  **Call shape [`ZSTD_DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14989):**

  ```lm2
  archive\zstd\DCtx_reset(input_dctx input_reset)
  ```

  **C implementation:** [zstd.c:45155](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45155)

  Source: [zstd.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-714) · [LMX adapter: archive.lm2:14977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14977) · [zstd.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-724) · [LMX adapter: archive.lm2:14977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14977)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_49eb19328ba53014).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:724 (zstd: ZSTD_DCtx_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-724) · [LMX adapter: archive.lm2:14977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14977)

- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15822)

  < default compression level, specified by ZSTD_CLEVEL_DEFAULT, requires v1.5.0+

  **Call shape [`ZSTD_defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15822):**

  ```lm2
  archive\zstd\defaultCLevel()
  ```

  **C implementation:** [zstd.c:31933](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31933)

  Source: [zstd.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-286) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_dfaf2482220625de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:286 (zstd: ZSTD_defaultCLevel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-286) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L14948)

  Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).

  **Call shape [`ZSTD_endStream`](../../docs/core_catalog/bindings/archive.lm2#L14948):**

  ```lm2
  archive\zstd\endStream(input_zcs input_output)
  ```

  **C implementation:** [zstd.c:31777](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31777)

  Source: [zstd.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-902) · [LMX adapter: archive.lm2:14940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14940) · [zstd.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-903) · [LMX adapter: archive.lm2:14940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14940)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fe1d50c3f54854fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:903 (zstd: ZSTD_endStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-903) · [LMX adapter: archive.lm2:14940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14940)

- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L14955)

  Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).

  **Call shape [`ZSTD_flushStream`](../../docs/core_catalog/bindings/archive.lm2#L14955):**

  ```lm2
  archive\zstd\flushStream(input_zcs input_output)
  ```

  **C implementation:** [zstd.c:31770](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31770)

  Source: [zstd.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-900) · [LMX adapter: archive.lm2:14940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14940) · [zstd.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-901) · [LMX adapter: archive.lm2:14940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14940)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0edae9e26573f9c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:901 (zstd: ZSTD_flushStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-901) · [LMX adapter: archive.lm2:14940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14940)

- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L14935)

  Equivalent to:

  **Call shape [`ZSTD_initCStream`](../../docs/core_catalog/bindings/archive.lm2#L14935):**

  ```lm2
  archive\zstd\initCStream(input_zcs input_compressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ZSTD_CCtx_reset(zcs, ZSTD_reset_session_only);
  ZSTD_CCtx_refCDict(zcs, NULL); // clear the dictionary (if any)
  ZSTD_CCtx_setParameter(zcs, ZSTD_c_compressionLevel, compressionLevel);

  Note that ZSTD_initCStream() clears any previously set dictionary. Use the new API
  to compress with a dictionary.

  </details>

  **C implementation:** [zstd.c:29669](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29669)

  Source: [zstd.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-882) · [LMX adapter: archive.lm2:14927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14927) · [zstd.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-892) · [LMX adapter: archive.lm2:14927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14927)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fe3cad5a76fe302e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:892 (zstd: ZSTD_initCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-892) · [LMX adapter: archive.lm2:14927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14927)

- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002)

  **Call form `ZSTD_initCStream_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29627](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29627)

  Source: [zstd.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2750) · [LMX description: archives_zstd.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-213)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2750 (zstd: ZSTD_initCStream_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2750) · [LMX description: archives_zstd.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-213)

- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16056)

  Initialize/reset DStream state for new decompression operation. Call before new decompression operation using same DStream.

  **Call shape [`ZSTD_initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16056):**

  ```lm2
  archive\zstd\initDStream(input_zds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note : This function is redundant with the advanced API and equivalent to:
  ZSTD_DCtx_reset(zds, ZSTD_reset_session_only);
  ZSTD_DCtx_refDDict(zds, NULL);

  </details>

  **C implementation:** [zstd.c:44948](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44948)

  Source: [zstd.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-946) · [LMX adapter: archive.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16043) · [zstd.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-954) · [LMX adapter: archive.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4b578587d85d89db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:954 (zstd: ZSTD_initDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-954) · [LMX adapter: archive.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16043)

- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15377)

  ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer. Provided pointer *must be 8-bytes aligned*. Buffer must outlive object. how large workspace must be to support target scenario.

  **Result:** : pointer to object (same address as workspace, just different type),
  or NULL if error (size too small, incorrect alignment, etc.)
  Note : zstd will never resize nor malloc() when using a static buffer. If the object requires more memory than available,
  zstd will just error out (typically ZSTD_error_memory_allocation). Note 2 : there is no corresponding "free" function.

  Since workspace is allocated externally, it must be freed externally too. Note 3 : cParams : use ZSTD_getCParams() to convert a compression level
  into its associated cParams. Limitation 1 : currently not compatible with internal dictionary creation, triggered by
  ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
  ZSTD_initCStream_usingDict() or ZSTD_initDStream_usingDict().

  For one-shot decompression, ZSTD_decompress_usingDict() needs no allocation. Otherwise, use ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict(). Limitation 2 : static cctx currently not compatible with multi-threading.

  Limitation 3 : static dctx is incompatible with legacy support.

  **Call shape [`ZSTD_initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15377):**

  ```lm2
  archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
  ```

  **C implementation:** [zstd.c:23699](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23699)

  Source: [zstd.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1895) · [LMX adapter: archive.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15358) · [zstd.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1919) · [LMX adapter: archive.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15358)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b674299c1eca324c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1919 (zstd: ZSTD_initStaticCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1919) · [LMX adapter: archive.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15358)

- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15389)

  < same as ZSTD_initStaticCCtx()

  **Call shape [`ZSTD_initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15389):**

  ```lm2
  archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
  ```

  **C implementation:** [zstd.c:29525](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29525)

  Source: [zstd.h:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1920) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381) · [zstd.c:29525](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29525)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bcd3b262c5c0ff73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1920 (zstd: ZSTD_initStaticCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1920) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15400)

  **Call shape [`ZSTD_initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15400):**

  ```lm2
  archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
  ```

  **C implementation:** [zstd.c:43408](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43408)

  Source: [zstd.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1922) · [LMX adapter: archive.lm2:15393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15393)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_eb12b2fe87c7e12e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1922 (zstd: ZSTD_initStaticDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1922) · [LMX adapter: archive.lm2:15393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15393)

- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15412)

  < same as ZSTD_initStaticDCtx()

  **Call shape [`ZSTD_initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15412):**

  ```lm2
  archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
  ```

  **C implementation:** [zstd.c:44873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44873)

  Source: [zstd.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1923) · [LMX adapter: archive.lm2:15404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15404)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_956e2742c7fd5dd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1923 (zstd: ZSTD_initStaticDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1923) · [LMX adapter: archive.lm2:15404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15404)

- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15831)

  Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version. If this function returns 0, it means the library was compiled with non-standard compilation flags that change the output of the compressor. This is mainly used for Zstd's determinism test suite, which is only run when this function returns 1.

  **Call shape [`ZSTD_isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15831):**

  ```lm2
  archive\zstd\isDeterministicBuild()
  ```

  **C implementation:** [zstd.c:16067](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16067)

  Source: [zstd.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3226) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816) · [zstd.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3236) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b631dccf97cf6f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3236 (zstd: ZSTD_isDeterministicBuild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3236) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15837)

  < maximum compression level available

  **Call shape [`ZSTD_maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15837):**

  ```lm2
  archive\zstd\maxCLevel()
  ```

  **C implementation:** [zstd.c:31931](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31931)

  Source: [zstd.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-285) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4e215c2c331de2c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:285 (zstd: ZSTD_maxCLevel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-285) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15843)

  < minimum negative compression level allowed, requires v1.4.0+

  **Call shape [`ZSTD_minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15843):**

  ```lm2
  archive\zstd\minCLevel()
  ```

  **C implementation:** [zstd.c:31932](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31932)

  Source: [zstd.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-284) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_97ca6b7d954da259).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:284 (zstd: ZSTD_minCLevel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-284) · [LMX adapter: archive.lm2:15816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15816)

- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16003)

  **Call shape [`ZSTD_nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16003):**

  ```lm2
  archive\zstd\nextInputType(input_dctx)
  ```

  **C implementation:** [zstd.c:44414](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44414)

  Source: [zstd.h:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3222) · [LMX adapter: archive.lm2:15998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15998)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_43befd72b02b80f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3222 (zstd: ZSTD_nextInputType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3222) · [LMX adapter: archive.lm2:15998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15998)

- [`archive\resetCStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213)

  **Call form `ZSTD_resetCStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29561](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29561)

  Source: [zstd.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2806) · [LMX description: archives_zstd.lmx:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-239)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2806 (zstd: ZSTD_resetCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2806) · [LMX description: archives_zstd.lmx:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-239)

- [`archive\resetDStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682)

  **Call form `ZSTD_resetDStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44970](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44970)

  Source: [zstd.h:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2874) · [LMX description: archives_zstd.lmx:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-240)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2874 (zstd: ZSTD_resetDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2874) · [LMX description: archives_zstd.lmx:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-240)

- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15954)

  Tell how many bytes are ready to be flushed immediately. Useful for multithreading scenarios (nbWorkers >= 1). Probe the oldest active job, defined as oldest job not yet entirely flushed, and check its output buffer.

  **Result:** : amount of data stored in oldest job and ready to be flushed immediately.
  if @return == 0, it means either :
  + there is no active job (could be checked with ZSTD_frameProgression()), or
  + oldest job is still actively compressing data,
  but everything it has produced has also been flushed so far,
  therefore flush speed is limited by production speed of oldest job
  irrespective of the speed of concurrent (and newer) jobs.

  **Call shape [`ZSTD_toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15954):**

  ```lm2
  archive\zstd\toFlushNow(input_cctx)
  ```

  **C implementation:** [zstd.c:25505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25505)

  Source: [zstd.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2826) · [LMX adapter: archive.lm2:15937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15937) · [zstd.h:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2839) · [LMX adapter: archive.lm2:15937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15937)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4838977939ca9de9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2839 (zstd: ZSTD_toFlushNow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2839) · [LMX adapter: archive.lm2:15937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15937)

- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L10921)

  #define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

  **Call shape [`call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L10921):**

  ```lm2
  archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In darwin and perhaps other BSD variants off_t is a 64 bit value, hence no need for specific 64 bit functions

  </details>

  **C implementation:** [ioapi.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-31)

  Source: [ioapi.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-18) · [ioapi.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-165) · [LMX adapter: archive.lm2:10908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10908)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_543c76eec78cad8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L10951)

  **Call shape [`call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L10951):**

  ```lm2
  archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
  ```

  **C implementation:** [ioapi.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-40)

  Source: [ioapi.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-170) · [LMX adapter: archive.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10939)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_ec8ac7575e83e714).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L10934)

  **Call shape [`call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L10934):**

  ```lm2
  archive\minizip\call_ztell64(input_pfilefunc input_filestream)
  ```

  **C implementation:** [ioapi.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-53)

  Source: [ioapi.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-171) · [LMX adapter: archive.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10926)

  [Full method reference](../../docs/core_catalog/bindings/help/xlsxio_minizip.md#method-capi_1b1f2f90001348d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12347)

  Associate a gzFile with the file descriptor fd. File descriptors are obtained from calls like open, dup, creat, pipe or fileno (if the file has been previously opened with fopen). The mode parameter is as in gzopen. An 'e' in mode will set fd's flag to close the file on an execve() call. An 'N' in mode will set fd's non-blocking flag.

  **Call shape [`gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12347):**

  ```lm2
  archive\zlib\gzbuffer(input_file input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The next call of gzclose on the returned gzFile will also close the file
  descriptor fd, just like fclose(fdopen(fd, mode)) closes the file descriptor
  fd.  If you want to keep fd open, use fd = dup(fd_keep); gz = gzdopen(fd,
  mode);.  The duplicated descriptor should be saved to avoid a leak, since
  gzdopen does not close fd if it fails.  If you are using fileno() to get the
  file descriptor from a FILE *, then you will have to use dup() to avoid
  double-close()ing the file descriptor.  Both gzclose() and fclose() will
  close the associated file descriptor, so they need to have different file
  descriptors.

  gzdopen returns NULL if there was insufficient memory to allocate the
  gzFile state, if an invalid mode was specified (an 'r', 'w', or 'a' was not
  provided, or '+' was provided), or if fd is -1.  The file descriptor is not
  used until the next gz* read, write, seek, or close operation, so gzdopen
  will not detect if fd is invalid (unless fd is -1).

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-327)

  Source: [gzlib.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-326) · [zlib.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1409) · [LMX adapter: archive.lm2:12336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a1e00c410ab43255).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12137)

  Return true (1) if the end-of-file indicator for file has been set while reading, false (0) otherwise. Note that the end-of-file indicator is set only if the read tried to go past the end of the input, but came up short. Therefore, just like feof(), gzeof() may return false even if there is no more data to read, in the event that the last read request was for the exact number of bytes remaining in the input file. This will happen if the input file size is an exact multiple of the buffer size.

  **Call shape [`gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12137):**

  ```lm2
  archive\zlib\gzdirect(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If gzeof() returns true, then the read functions will return no more data,
  unless the end-of-file indicator is reset by gzclearerr() and the input file
  has grown since the previous end of file was detected.

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-684)

  Source: [gzread.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-683) · [zlib.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1721) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0a6af755a632c4c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12424)

  ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

  **Call shape [`gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12424):**

  ```lm2
  archive\zlib\gzdopen(input_fd input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open the gzip (.gz) file at path for reading and decompressing, or
  compressing and writing.

  The mode parameter is as in fopen ("rb" or "wb")
  but can also include a compression level ("wb9") or a strategy: 'f' for
  filtered data as in "wb6f", 'h' for Huffman-only compression as in "wb1h",
  'R' for run-length encoding as in "wb1R", or 'F' for fixed code compression
  as in "wb9F".  (See the description of deflateInit2 for more information
  about the strategy parameter.)  'T' will request transparent writing or
  appending with no compression and not using the gzip format. 'T' cannot be
  used to force transparent reading.

  Transparent reading is automatically
  performed if there is no gzip header at the start. Transparent reading can
  be disabled with the 'G' option, which will instead return an error if there
  is no gzip header. 'N' will open the file in non-blocking mode.

  'a' can be used instead of 'w' to request that the gzip stream that will
  be written be appended to the file.  '+' will result in an error, since
  reading and writing to the same gzip file is not supported.  The addition of
  'x' when writing will create the file exclusively, which fails if the file
  already exists.  On systems that support it, the addition of 'e' when
  reading or writing will set the flag to close the file on an execve() call.

  These functions, as well as gzip, will read and decode a sequence of gzip
  streams in a file.  The append function of gzopen() can be used to create
  such a file.  (Also see gzflush() for another way to do this.)  When
  appending, gzopen does not test whether the file begins with a gzip stream,
  nor does it look for the end of the gzip streams to begin appending.  gzopen
  will simply append a gzip stream to the existing file.

  gzopen can be used to read a file which is not in gzip format; in this
  case gzread will directly read from the file without decompression.  When
  reading, this will be detected automatically by looking for the magic two-
  byte gzip header.

  gzopen returns NULL if the file could not be opened, if there was
  insufficient memory to allocate the gzFile state, or if an invalid mode was
  specified (an 'r', 'w', or 'a' was not provided, or '+' was provided).
  errno can be checked to determine if the reason gzopen failed was that the
  file could not be opened. Note that if 'N' is in mode for non-blocking, the
  open() itself can fail in order to not block. In that case gzopen() will
  return NULL and errno will be EAGAIN or EWOULDBLOCK.

  The call to gzopen()
  can then be re-tried. If the application would like to block on opening the
  file, then it can use open() without O_NONBLOCK, and then gzdopen() with the
  resulting file descriptor and 'N' in the mode, which will set it to non-
  blocking.

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-303)

  Source: [gzlib.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-302) · [zlib.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1360) · [LMX adapter: archive.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9a76d5faa4712f98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12705)

  Read and decompress up to len uncompressed bytes from file into buf. If the input file is not in gzip format, gzread copies the given number of bytes into the buffer directly from the file.

  **Call shape [`gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12705):**

  ```lm2
  archive\zlib\gzfread(input_buf input_size input_nitems input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After reaching the end of a gzip stream in the input, gzread will continue
  to read, looking for another gzip stream.  Any number of gzip streams may be
  concatenated in the input file, and will all be decompressed by gzread().
  If something other than a gzip stream is encountered after a gzip stream,
  that remaining trailing garbage is ignored (and no error is returned).

  gzread can be used to read a gzip file that is being concurrently written. Upon reaching the end of the input, gzread will return with the available
  data. If the error code returned by gzerror is Z_OK or Z_BUF_ERROR, then
  gzclearerr can be used to clear the end of file indicator in order to permit
  gzread to be tried again.

  Z_OK indicates that a gzip stream was completed
  on the last gzread. Z_BUF_ERROR indicates that the input file ended in the
  middle of a gzip stream. Note that gzread does not return -1 in the event
  of an incomplete gzip stream.

  This error is deferred until gzclose(), which
  will return Z_BUF_ERROR if the last gzread ended in the middle of a gzip
  stream. Alternatively, gzerror can be used before gzclose to detect this
  case.

  gzread can be used to read a gzip file on a non-blocking device. If the
  input stalls and there is no uncompressed data to return, then gzread() will
  return -1, and errno will be EAGAIN or EWOULDBLOCK. gzread() can then be
  called again.

  gzread returns the number of uncompressed bytes actually read, less than
  len for end of file, or -1 for error.  If len is too large to fit in an int,
  then nothing is read, -1 is returned, and the error state is set to
  Z_STREAM_ERROR. If some data was read before an error, then that data is
  returned until exhausted, after which the next call will signal the error.

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-474)

  Source: [gzread.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-473) · [zlib.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1461) · [LMX adapter: archive.lm2:12692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9098d5c5caac5b42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12724)

  Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0. If the write destination is non-blocking, then gzwrite() may return a number of bytes written that is not 0 and less than len.

  **Call shape [`gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12724):**

  ```lm2
  archive\zlib\gzfwrite(input_buf input_size input_nitems input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If len does not fit in an int, then 0 is returned and nothing is written.

  -- see zlib.h --

  </details>

  **C implementation:** [gzwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-295)

  Source: [gzwrite.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-294) · [zlib.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1527) · [LMX adapter: archive.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a868d4771011d947).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12315)

  Compress and write the given null-terminated string s to file, excluding the terminating null character.

  **Call shape [`gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12315):**

  ```lm2
  archive\zlib\gzgets(input_file input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  gzputs returns the number of characters written, or -1 in case of error.
  The number of characters written may be less than the length of the string
  if the write destination is non-blocking.

  If the length of the string does not fit in an int, then -1 is returned
  and nothing is written.

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-618)

  Source: [gzread.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-617) · [zlib.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1583) · [LMX adapter: archive.lm2:12305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_286f3946baacb07a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12097)

  -- see zlib.h --

  **Call shape [`gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12097):**

  ```lm2
  archive\zlib\gzoffset(input_arg1)
  ```

  <a id="worked-capi_823ffe2616e2fc21"></a>
  **LMX example · `gzoffset`**

  Collect the inputs of `gzoffset` in one method description.

  ```lm2
  ReadGzoffset:
      archive\zlib\gzFile: inputGzFile1
      return: archive\zlib\z_off_t
      run:
          return: archive\zlib\gzoffset(inputGzFile1)
  ```

  Calling `run` yields a `z_off_t` value that another method of the same input type can receive.

  **C implementation:** [gzlib.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-494)

  Source: [gzlib.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-493) · [zlib.h:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2029) · [LMX adapter: archive.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12091)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_823ffe2616e2fc21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12081)

  -- see zlib.h --

  **Call shape [`gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12081):**

  ```lm2
  archive\zlib\gzoffset64(input_arg1)
  ```

  **C implementation:** [gzlib.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-473)

  Source: [gzlib.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-472) · [zlib.h:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1992) · [LMX adapter: archive.lm2:12075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12075)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_18ac386cd974b6da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12162)

  ZEXTERN z_off_t ZEXPORT gzseek(gzFile file, z_off_t offset, int whence);

  **Call shape [`gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12162):**

  ```lm2
  archive\zlib\gzrewind(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the starting position to offset relative to whence for the next gzread
  or gzwrite on file.  The offset represents a number of bytes in the
  uncompressed data stream.  The whence parameter is defined as in lseek(2);
  the value SEEK_END is not supported.

  If the file is opened for reading, this function is emulated but can be
  extremely slow.  If the file is opened for writing, only forward seeks are
  supported; gzseek then compresses a sequence of zeroes up to the new
  starting position. For reading or writing, any actual seeking is deferred
  until the next read or write operation, or close operation when writing.

  gzseek returns the resulting offset location as measured in bytes from
  the beginning of the uncompressed stream, or -1 in case of error, in
  particular if the file is opened for writing and the new starting position
  would be before the current position, or if the resulting position would
  not be representable in the offset type. If gzseek returns -1, the stream
  position is unchanged.

  -- see zlib.h --

  </details>

  **C implementation:** [gzlib.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-351)

  Source: [gzlib.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=en#line-350) · [zlib.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1669) · [LMX adapter: archive.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_39d5fe2fcc1c1a22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12439)

  Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error. If some data was read before an error, then that data is returned until exhausted, after which the next call will return -1 to signal the error.

  **Call shape [`gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12439):**

  ```lm2
  archive\zlib\gzungetc(input_c input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is implemented as a macro for speed. As such, it does not do all of
  the checking the other functions do. I.e. it does not check to see if file
  is NULL, nor whether the structure file points to has been clobbered or not.

  gzgetc can be used to read a gzip file on a non-blocking device. If the
  input stalls and there is no uncompressed data to return, then gzgetc() will
  return -1, and errno will be EAGAIN or EWOULDBLOCK. gzread() can then be
  called again.

  -- see zlib.h --

  </details>

  **C implementation:** [gzread.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-551)

  Source: [gzread.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=en#line-550) · [zlib.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1621) · [LMX adapter: archive.lm2:12429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12429)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_4ae43767855c2781).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12249)

  -- see zlib.h --

  **Call shape [`gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12249):**

  ```lm2
  archive\zlib\gzvprintf(input_file input_format input_va)
  ```

  **C implementation:** [gzwrite.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-420)

  Source: [gzwrite.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-419) · [zlib.h:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2058) · [LMX adapter: archive.lm2:12239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a065b82e35cc92ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13148)

  All memory allocated by inflateBackInit() is freed.

  **Call shape [`zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13148):**

  ```lm2
  archive\zlib\zlibCompileFlags()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateBackEnd() returns Z_OK on success, or Z_STREAM_ERROR if the stream
  state was inconsistent.

  </details>

  **C implementation:** [zutil.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=en#line-31)

  Source: [zlib.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1213) · [LMX adapter: archive.lm2:13142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13142) · [zlib.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1220) · [LMX adapter: archive.lm2:13142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_348355c35ddef6e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7040)

  **Call shape [`MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7040):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
  ```

  Source: [LzFind.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-145) · [LMX adapter: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7026)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a85fa87d89593bbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7045)

  **Call shape [`MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7045):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
  ```

  Source: [LzFind.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-144) · [LMX adapter: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7026)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c4d3981d8c654952).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
