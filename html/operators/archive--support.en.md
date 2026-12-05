# Buffers and support operations

Buffers and support operations — the LZ4, LZMA SDK, miniz, MiniZip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3441) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L15366) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13469) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1123) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L9339) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12166) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-support"></a>
## Buffers and support operations

Codec contexts, buffers, lookup tables and parallel-processing facilities support compression. Pair creation and release within the same family; query version and capability information separately.

### Memory allocation and contexts

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `alloc`, `address`, `customMem` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | A thread function with its user parameter, initial event/semaphore state and thread-placement settings. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L18988)
- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L18989)
- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L18990)
- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L18991)
- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L18996)
- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L18997)
- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L19439)
- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L19441) — LZ4_createStreamHC() and LZ4_freeStreamHC() : These functions create and release memory for LZ4 HC streaming state.
- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L19515)
- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L19517)
- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L19195)
- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L19196)
- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L19198)
- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19199)
- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L19204)
- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19205)
- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L19206)
- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L19215)
- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L19216)
- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19227)
- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L19233)
- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L19234)
- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L19235)
- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L19239)
- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L19241)
- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L19257)
- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L19258)
- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L19287)
- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L19288)
- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L19289)
- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L19290)
- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L19342)
- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L19351)
- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L19423)
- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19425)
- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L19430)
- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19431)
- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L19432)
- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19433)
- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L19437)
- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19438)
- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L19442)
- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L19508)
- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L19511)
- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L19512)
- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L19514)
- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L19518)
- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L19632)
- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L19633)
- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L19634)
- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L19661) — mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.
- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L19826)
- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L19827)

### Threads, events and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | A counter or progress information: processed input/output sizes, result and the selected worker-thread group. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L19049)
- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L19050)
- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L19051)
- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L19052)
- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L19073)
- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L19074)
- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L19075)
- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L19076)
- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L19088)
- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L19094)
- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L19095)
- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L19217)
- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19218)
- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L19219)
- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L19228)
- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L19229)
- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L19230)
- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L19231)
- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L19232)
- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L19256)
- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L19259)
- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L19260)
- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L19261)
- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L19284)
- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L19285)
- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L19286)
- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L19291)
- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L19016)

### Processor capabilities

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `pc`, `state` | For instruction transforms, data is the mutable byte buffer, size its length and pc the block’s starting address; state carries information between chunks. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | System-query or configuration arguments: a string buffer, the selected CPUID function, page settings and an allocation threshold. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L19024)
- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L19025)
- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L19026)
- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L19027)
- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L19028)
- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L19030)
- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L19031)
- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L19032)
- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L19037)
- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L19038)
- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L19039)
- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L19040)
- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L19041)
- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19828)
- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19830)
- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19832)
- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19834)
- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19836)
- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19838)
- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19840)
- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L19842)
- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L19845)
- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L19846)
- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L19847)
- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L19848)
- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L19849)
- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L19850)
- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L19851)
- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L19852)

### Keys and block encryption

| Arguments | Purpose and use |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | AES state, initialization vector and key. keySize is measured in bytes and is 16, 24 or 32; iv contains 16 bytes. |
| `data`, `numBlocks` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L18981)
- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L18982)
- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L18983)
- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L18984)
- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L18985)
- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L18986)

### Codec parameters and version information

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Expected input size, window limit or compression level. These settings control context operation and memory estimates. |
| `result`, `err`, `functionResult`, `code` | A result to check for an error, or an error code to translate to diagnostic text. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L19757)
- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L19758)
- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L19823)
- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L19824)
- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L19326)
- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L19023) — Total input data size to be compressed as a single frame.
- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L19042)
- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L19043)
- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L19064)
- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L19065)
- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L19488) — ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation.
- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L19493) — ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one.
- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L19496)
- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L19498)
- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L19527)
- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L19528)
- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L19529)
- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/archive.lm2#L19606)
- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L19623) — Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().
- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L19759)
- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L19761)
- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L19762)
- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L19764)
- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L18973) — Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).
- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L18974)
- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L19853)
- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L19660)
- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L19669)
- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L19918) — The application can compare zlibVersion and ZLIB_VERSION for consistency.
- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L15363)

<a id="example-capi_4ff949c990ba23b6"></a>
#### Example: `archive\zstd\versionNumber`

Read the exact version of the pinned Zstandard snapshot.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: archive\zstd\versionNumber()
```

The example check expects: `10600`.

[LMX example](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L58)

### Stream state and algorithm helpers

| Arguments | Meaning and use |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | A file stream, byte buffer and its length; offset/origin select a position, while filename or fd selects the source. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Repeated-sequence search state: length limit, current position and match candidate; distances receives match lengths and distances. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L19068)
- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L19086)
- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L19087)
- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L19091)
- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L19619) — v1.9.0+ An LZ4_stream_t structure must be initialized at least once.
- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L19620) — v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t.
- [`archive\resetStream`](../../docs/core_catalog/bindings/archive.lm2#L19748)
- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L19749)
- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L19750)
- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L19751) — v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).
- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L19141)
- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L19147)
- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19197)
- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L19200)
- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L19201)
- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L19202)
- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19203)
- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L19207)
- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L19208)
- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L19212)
- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L19213)
- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L19214)
- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L19236)
- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19240)
- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L19242)
- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L19243)
- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L19244)
- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L19245)
- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L19246)
- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L19313)
- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L19314)
- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L19315)
- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L19328)
- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19339)
- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L19345)
- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L19346)
- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L19347)
- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L19348)
- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L19349)
- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19350)
- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L19354) — Xzs_ReadBackward() must be called for empty CXzs object.
- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L19017) — There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one.
- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L19060) — Return a DCtx to clean state.
- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L19467)
- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L19487) — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).
- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L19506) — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).
- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L19604)
- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19605)
- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L19610) — Initialize/reset DStream state for new decompression operation.
- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L19613) — ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer.
- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L19615)
- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L19616)
- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L19618)
- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L19622) — Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version.
- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L19629)
- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L19631)
- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L19742)
- [`archive\resetCStream`](../../docs/core_catalog/bindings/archive.lm2#L19746)
- [`archive\resetDStream`](../../docs/core_catalog/bindings/archive.lm2#L19747)
- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L19784) — Tell how many bytes are ready to be flushed immediately.
- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L19375)
- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L19376)
- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L19377)
- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L19536)
- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L19541)
- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L19542) — Associate a gzFile with the file descriptor fd.
- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L19546) — Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does.
- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L19547) — Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types.
- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L19550) — Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered.
- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L19551)
- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L19552)
- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L19560)
- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L19566)
- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L19567)
- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L19917)
- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L19209)
- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L19210)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
