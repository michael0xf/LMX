# Buffers and support operations

Buffers and support operations — the LZ4, LZMA SDK, miniz, MiniZip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_zstd.lm3) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-support"></a>
## Buffers and support operations

Codec contexts, buffers, lookup tables and parallel-processing facilities support compression. Pair creation and release within the same family; query version and capability information separately.

### Memory allocation and contexts

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `alloc`, `address`, `customMem` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | A thread function with its user parameter, initial event/semaphore state and thread-placement settings. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2914)
- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2926)
- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2939)
- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2951)
- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3011)
- [`archive\BigFree`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3023)
- [`archive\LZ4_createStream`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1833)
- [`archive\LZ4_createStreamHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1855) — LZ4_createStreamHC() and LZ4_freeStreamHC() : These functions create and release memory for LZ4 HC streaming state.
- [`archive\LZ4_freeStream`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2006)
- [`archive\LZ4_freeStreamHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2030)
- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4562)
- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4575)
- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4599)
- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4616)
- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4678)
- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4695)
- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4708)
- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4819)
- [`archive\MidFree`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4831)
- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4964)
- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5040)
- [`archive\MyFree`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5052)
- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5064)
- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5114)
- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5140)
- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5338)
- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5352)
- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5731)
- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5745)
- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5760)
- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5775)
- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6217)
- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6334)
- [`archive\ZSTD_createCCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2629)
- [`archive\ZSTD_createCCtx_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2651)
- [`archive\ZSTD_createCStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2725)
- [`archive\ZSTD_createCStream_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2736)
- [`archive\ZSTD_createDCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2748)
- [`archive\ZSTD_createDCtx_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2759)
- [`archive\ZSTD_createDStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2813)
- [`archive\ZSTD_createDStream_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2824)
- [`archive\ZSTD_createThreadPool`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2836)
- [`archive\ZSTD_freeCCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3221)
- [`archive\ZSTD_freeCStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3257)
- [`archive\ZSTD_freeDCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3269)
- [`archive\ZSTD_freeDStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3293)
- [`archive\ZSTD_freeThreadPool`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3305)
- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1428)
- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1442)
- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1455)
- [`archive\mz_free`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1633) — mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.
- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6387)
- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6399)

### Threads, events and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | A counter or progress information: processed input/output sizes, result and the selected worker-thread group. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3350)
- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3362)
- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3374)
- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3386)
- [`archive\Event_Close`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3492)
- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3504)
- [`archive\Event_Set`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3516)
- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3528)
- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3688)
- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3765)
- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3777)
- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4843)
- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4855)
- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4867)
- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4976)
- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4988)
- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5001)
- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5015)
- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5027)
- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5326)
- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5366)
- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5378)
- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5391)
- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5693)
- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5705)
- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5719)
- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5791)
- [`archive\ZSTD_CCtx_refThreadPool`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2005)

### Processor capabilities

| Arguments | Meaning and use |
| --- | --- |
| `data`, `size`, `pc`, `state` | For instruction transforms, data is the mutable byte buffer, size its length and pc the block’s starting address; state carries information between chunks. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | System-query or configuration arguments: a string buffer, the selected CPUID function, page settings and an allocation threshold. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3100)
- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3111)
- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3122)
- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3133)
- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3144)
- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3166)
- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3177)
- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3188)
- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3243)
- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3254)
- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3265)
- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3276)
- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3287)
- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6411)
- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6441)
- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6469)
- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6497)
- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6525)
- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6553)
- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6581)
- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6609)
- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6649)
- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6663)
- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6676)
- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2743)
- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6689)
- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6703)
- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6716)
- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6729)

### Keys and block encryption

| Arguments | Purpose and use |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | AES state, initialization vector and key. keySize is measured in bytes and is 16, 24 or 32; iv contains 16 bytes. |
| `data`, `numBlocks` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2820)
- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2833)
- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2847)
- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2861)
- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2875)
- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2886)

### Codec parameters and version information

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Expected input size, window limit or compression level. These settings control context operation and memory estimates. |
| `result`, `err`, `functionResult`, `code` | A result to check for an error, or an error code to translate to diagnostic text. |

- [`archive\LZ4_sizeofState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L983)
- [`archive\LZ4_sizeofStateHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L989)
- [`archive\LZ4_versionNumber`](../../docs/core_catalog/bindings/systems_lz4.lm3#L995)
- [`archive\LZ4_versionString`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2215)
- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6006)
- [`archive\ZSTD_CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2097) — Total input data size to be compressed as a single frame.
- [`archive\ZSTD_CStreamInSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1531)
- [`archive\ZSTD_CStreamOutSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1537)
- [`archive\ZSTD_DStreamInSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1543)
- [`archive\ZSTD_DStreamOutSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1549)
- [`archive\ZSTD_estimateCCtxSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1569) — ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation.
- [`archive\ZSTD_estimateCStreamSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1586) — ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one.
- [`archive\ZSTD_estimateDCtxSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1594)
- [`archive\ZSTD_estimateDStreamSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1600)
- [`archive\ZSTD_getErrorCode`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3422)
- [`archive\ZSTD_getErrorName`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3434)
- [`archive\ZSTD_getErrorString`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3446)
- [`archive\ZSTD_initCStream_srcSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3555)
- [`archive\ZSTD_isError`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1614) — Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().
- [`archive\ZSTD_sizeof_CCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3870)
- [`archive\ZSTD_sizeof_CStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3894)
- [`archive\ZSTD_sizeof_DCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3906)
- [`archive\ZSTD_sizeof_DStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3930)
- [`archive\ZSTD_versionNumber`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1642) — Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).
- [`archive\ZSTD_versionString`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3954)
- [`archive\miniz__zError`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3108)
- [`archive\mz_error`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1621)
- [`archive\mz_version`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1737)
- [`archive\zlibVersion`](../../docs/core_catalog/bindings/base_zlib.lm3#L2142) — The application can compare zlibVersion and ZLIB_VERSION for consistency.
- [`archive\zlib__zError`](../../docs/core_catalog/bindings/base_zlib.lm3#L2119)

<a id="example-capi_4ff949c990ba23b6"></a>
#### Example: `archive\ZSTD_versionNumber`

Read the exact version of the pinned Zstandard snapshot.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_4ff949c990ba23b6\invoke()
```

The example check expects: `10600`.

[LMX example](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L56)

### Stream state and algorithm helpers

| Arguments | Meaning and use |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | The object acted on by the method: codec state, a pool, a thread or synchronization primitive. Pass it between operations of the same family. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Memory, its capacity and the chosen allocator. A workspace must remain available while the state placed in it is used. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | A file stream, byte buffer and its length; offset/origin select a position, while filename or fd selects the source. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Repeated-sequence search state: length limit, current position and match candidate; distances receives match lengths and distances. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3428)
- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3655)
- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3676)
- [`archive\HeapSort`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3726)
- [`archive\LZ4_initStream`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2042) — v1.9.0+ An LZ4_stream_t structure must be initialized at least once.
- [`archive\LZ4_initStreamHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2055) — v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t.
- [`archive\LZ4_resetStream`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2110)
- [`archive\LZ4_resetStreamHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2122)
- [`archive\LZ4_resetStreamHC_fast`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2135)
- [`archive\LZ4_resetStream_fast`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2148) — v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).
- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2728)
- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2733)
- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4587)
- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4629)
- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4642)
- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4654)
- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4666)
- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4721)
- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4733)
- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4781)
- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4793)
- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4807)
- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5077)
- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5128)
- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5153)
- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5166)
- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5180)
- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5192)
- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5204)
- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5831)
- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5844)
- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5857)
- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6030)
- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6178)
- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6254)
- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6267)
- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6280)
- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6294)
- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6309)
- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6322)
- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6371) — Xzs_ReadBackward() must be called for empty CXzs object.
- [`archive\ZSTD_CCtx_reset`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2018) — There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one.
- [`archive\ZSTD_DCtx_reset`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2210) — Return a DCtx to clean state.
- [`archive\ZSTD_defaultCLevel`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1563)
- [`archive\ZSTD_endStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3068) — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).
- [`archive\ZSTD_flushStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3195) — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).
- [`archive\ZSTD_initCStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3526)
- [`archive\ZSTD_initCStream_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3539)
- [`archive\ZSTD_initDStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3612) — Initialize/reset DStream state for new decompression operation.
- [`archive\ZSTD_initStaticCCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3651) — ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer.
- [`archive\ZSTD_initStaticCStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3682)
- [`archive\ZSTD_initStaticDCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3695)
- [`archive\ZSTD_initStaticDStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3725)
- [`archive\ZSTD_isDeterministicBuild`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1608) — Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version.
- [`archive\ZSTD_maxCLevel`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1622)
- [`archive\ZSTD_minCLevel`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1628)
- [`archive\ZSTD_nextInputType`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3791)
- [`archive\ZSTD_resetCStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3845)
- [`archive\ZSTD_resetDStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3858)
- [`archive\ZSTD_toFlushNow`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3942) — Tell how many bytes are ready to be flushed immediately.
- [`archive\call_zopen64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L549)
- [`archive\call_zseek64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L563)
- [`archive\call_ztell64`](../../docs/core_catalog/bindings/xlsxio_minizip.lm3#L578)
- [`archive\gzbuffer`](../../docs/core_catalog/bindings/base_zlib.lm3#L1354)
- [`archive\gzdirect`](../../docs/core_catalog/bindings/base_zlib.lm3#L1415)
- [`archive\gzdopen`](../../docs/core_catalog/bindings/base_zlib.lm3#L1427) — Associate a gzFile with the file descriptor fd.
- [`archive\gzfread`](../../docs/core_catalog/bindings/base_zlib.lm3#L1478) — Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does.
- [`archive\gzfwrite`](../../docs/core_catalog/bindings/base_zlib.lm3#L1493) — Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types.
- [`archive\gzgets`](../../docs/core_catalog/bindings/base_zlib.lm3#L1532) — Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered.
- [`archive\gzoffset`](../../docs/core_catalog/bindings/base_zlib.lm3#L1546)
- [`archive\gzoffset64`](../../docs/core_catalog/bindings/base_zlib.lm3#L1558)
- [`archive\gzrewind`](../../docs/core_catalog/bindings/base_zlib.lm3#L1663)
- [`archive\gzungetc`](../../docs/core_catalog/bindings/base_zlib.lm3#L1741)
- [`archive\gzvprintf`](../../docs/core_catalog/bindings/base_zlib.lm3#L1754)
- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/base_zlib.lm3#L2131)
- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4745)
- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4757)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
