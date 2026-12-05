# Buffers and support operations

Buffers and support operations — the LZ4, LZMA SDK, miniz, MiniZip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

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

- `archive\AlignOffsetAlloc_CreateVTable`
- `archive\AutoResetEvent_Create`
- `archive\AutoResetEvent_CreateNotSignaled`
- `archive\AutoResetEvent_OptCreate_And_Reset`
- `archive\BigAlloc`
- `archive\BigFree`
- `archive\LZ4_createStream`
- `archive\LZ4_createStreamHC` — LZ4_createStreamHC() and LZ4_freeStreamHC() : These functions create and release memory for LZ4 HC streaming state.
- `archive\LZ4_freeStream`
- `archive\LZ4_freeStreamHC`
- `archive\ManualResetEvent_Create`
- `archive\ManualResetEvent_CreateNotSignaled`
- `archive\MatchFinderMt_Create`
- `archive\MatchFinderMt_CreateVTable`
- `archive\MatchFinder_Create`
- `archive\MatchFinder_CreateVTable`
- `archive\MatchFinder_Free`
- `archive\MidAlloc`
- `archive\MidFree`
- `archive\MtProgressThunk_CreateVTable`
- `archive\MyAlloc`
- `archive\MyFree`
- `archive\MyRealloc`
- `archive\Ppmd7_Alloc`
- `archive\Ppmd7_Free`
- `archive\Semaphore_Create`
- `archive\Semaphore_OptCreateInit`
- `archive\Thread_Create`
- `archive\Thread_Create_With_Affinity`
- `archive\Thread_Create_With_CpuSet`
- `archive\Thread_Create_With_Group`
- `archive\Xz_Free`
- `archive\Xzs_Free`
- `archive\ZSTD_createCCtx`
- `archive\ZSTD_createCCtx_advanced`
- `archive\ZSTD_createCStream`
- `archive\ZSTD_createCStream_advanced`
- `archive\ZSTD_createDCtx`
- `archive\ZSTD_createDCtx_advanced`
- `archive\ZSTD_createDStream`
- `archive\ZSTD_createDStream_advanced`
- `archive\ZSTD_createThreadPool`
- `archive\ZSTD_freeCCtx`
- `archive\ZSTD_freeCStream`
- `archive\ZSTD_freeDCtx`
- `archive\ZSTD_freeDStream`
- `archive\ZSTD_freeThreadPool`
- `archive\miniz_def_alloc_func`
- `archive\miniz_def_free_func`
- `archive\miniz_def_realloc_func`
- `archive\mz_free` — mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.
- `archive\z7_AlignedAlloc`
- `archive\z7_AlignedFree`

### Threads, events and synchronization

- `archive\CriticalSection_Delete`
- `archive\CriticalSection_Enter`
- `archive\CriticalSection_Init`
- `archive\CriticalSection_Leave`
- `archive\Event_Close`
- `archive\Event_Reset`
- `archive\Event_Set`
- `archive\Event_Wait`
- `archive\Handle_WaitObject`
- `archive\InterlockedDecrement`
- `archive\InterlockedIncrement`
- `archive\MtCoder_Code`
- `archive\MtCoder_Construct`
- `archive\MtCoder_Destruct`
- `archive\MtProgress_GetError`
- `archive\MtProgress_Init`
- `archive\MtProgress_ProgressAdd`
- `archive\MtProgress_Progress_ST`
- `archive\MtProgress_SetError`
- `archive\Semaphore_Close`
- `archive\Semaphore_Release1`
- `archive\Semaphore_ReleaseN`
- `archive\Semaphore_Wait`
- `archive\ThreadNextGroup_GetNext`
- `archive\ThreadNextGroup_Init`
- `archive\Thread_Close`
- `archive\Thread_Wait_Close`
- `archive\ZSTD_CCtx_refThreadPool`

### Processor capabilities

- `archive\CPU_IsSupported_AES`
- `archive\CPU_IsSupported_AVX`
- `archive\CPU_IsSupported_AVX2`
- `archive\CPU_IsSupported_AVX512F_AVX512VL`
- `archive\CPU_IsSupported_CMOV`
- `archive\CPU_IsSupported_CRYPTO`
- `archive\CPU_IsSupported_NEON`
- `archive\CPU_IsSupported_PageGB`
- `archive\CPU_IsSupported_SSE`
- `archive\CPU_IsSupported_SSE2`
- `archive\CPU_IsSupported_SSE41`
- `archive\CPU_IsSupported_SSSE3`
- `archive\CPU_IsSupported_VAES_AVX2`
- `archive\z7_BranchConvSt_X86_Dec`
- `archive\z7_BranchConv_ARM64_Dec`
- `archive\z7_BranchConv_ARMT_Dec`
- `archive\z7_BranchConv_ARM_Dec`
- `archive\z7_BranchConv_IA64_Dec`
- `archive\z7_BranchConv_PPC_Dec`
- `archive\z7_BranchConv_RISCV_Dec`
- `archive\z7_BranchConv_SPARC_Dec`
- `archive\z7_LargePage_Set`
- `archive\z7_SwapBytes2`
- `archive\z7_SwapBytes4`
- `archive\z7_SwapBytesPrepare`
- `archive\z7_sysctlbyname_Get`
- `archive\z7_sysctlbyname_Get_UInt32`
- `archive\z7_x86_cpuid`
- `archive\z7_x86_cpuid_GetMaxFunc`

### Keys and block encryption

- `archive\AesCbc_Init`
- `archive\AesCtr_Code`
- `archive\AesCtr_Code_HW`
- `archive\AesCtr_Code_HW_256`
- `archive\AesGenTables`
- `archive\Aes_SetKey_Dec`

### Codec parameters and version information

- `archive\LZ4_sizeofState`
- `archive\LZ4_sizeofStateHC`
- `archive\LZ4_versionNumber`
- `archive\LZ4_versionString`
- `archive\XzFlags_GetCheckSize`
- `archive\ZSTD_CCtx_setPledgedSrcSize` — Total input data size to be compressed as a single frame.
- `archive\ZSTD_CStreamInSize`
- `archive\ZSTD_CStreamOutSize`
- `archive\ZSTD_DStreamInSize`
- `archive\ZSTD_DStreamOutSize`
- `archive\ZSTD_estimateCCtxSize` — ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation.
- `archive\ZSTD_estimateCStreamSize` — ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one.
- `archive\ZSTD_estimateDCtxSize`
- `archive\ZSTD_estimateDStreamSize`
- `archive\ZSTD_getErrorCode`
- `archive\ZSTD_getErrorName`
- `archive\ZSTD_getErrorString`
- `archive\ZSTD_initCStream_srcSize`
- `archive\ZSTD_isError` — Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().
- `archive\ZSTD_sizeof_CCtx`
- `archive\ZSTD_sizeof_CStream`
- `archive\ZSTD_sizeof_DCtx`
- `archive\ZSTD_sizeof_DStream`
- `archive\ZSTD_versionNumber` — Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).
- `archive\ZSTD_versionString`
- `archive\miniz__zError`
- `archive\mz_error`
- `archive\mz_version`
- `archive\zlibVersion` — The application can compare zlibVersion and ZLIB_VERSION for consistency.
- `archive\zlib__zError`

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

- `archive\Delta_Init`
- `archive\GetMatchesSpec1`
- `archive\HandlePtr_Close`
- `archive\HeapSort`
- `archive\LZ4_initStream` — v1.9.0+ An LZ4_stream_t structure must be initialized at least once.
- `archive\LZ4_initStreamHC` — v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t.
- `archive\LZ4_resetStream`
- `archive\LZ4_resetStreamHC`
- `archive\LZ4_resetStreamHC_fast`
- `archive\LZ4_resetStream_fast` — v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).
- `archive\LoadSecurityDlls`
- `archive\LzFindPrepare`
- `archive\MatchFinderMt_Construct`
- `archive\MatchFinderMt_Destruct`
- `archive\MatchFinderMt_InitMt`
- `archive\MatchFinderMt_ReleaseStream`
- `archive\MatchFinder_Construct`
- `archive\MatchFinder_Init`
- `archive\MatchFinder_Init_4`
- `archive\MatchFinder_NeedMove`
- `archive\MatchFinder_Normalize3`
- `archive\MatchFinder_ReadIfRequired`
- `archive\My_SetDefaultDllDirectories`
- `archive\Ppmd7_Construct`
- `archive\Ppmd7_Init`
- `archive\Ppmd7_MakeEscFreq`
- `archive\Ppmd7_Update1`
- `archive\Ppmd7_Update1_0`
- `archive\Ppmd7_Update2`
- `archive\XzCheck_Final`
- `archive\XzCheck_Init`
- `archive\XzCheck_Update`
- `archive\XzStatInfo_Clear`
- `archive\Xz_Construct`
- `archive\Xz_ParseHeader`
- `archive\Xz_ReadHeader`
- `archive\Xz_ReadVarInt`
- `archive\Xz_StateCoder_Bc_SetFromMethod_Func`
- `archive\Xz_WriteVarInt`
- `archive\Xzs_Construct`
- `archive\Xzs_ReadBackward` — Xzs_ReadBackward() must be called for empty CXzs object.
- `archive\ZSTD_CCtx_reset` — There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one.
- `archive\ZSTD_DCtx_reset` — Return a DCtx to clean state.
- `archive\ZSTD_defaultCLevel`
- `archive\ZSTD_endStream` — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).
- `archive\ZSTD_flushStream` — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).
- `archive\ZSTD_initCStream`
- `archive\ZSTD_initCStream_advanced`
- `archive\ZSTD_initDStream` — Initialize/reset DStream state for new decompression operation.
- `archive\ZSTD_initStaticCCtx` — ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer.
- `archive\ZSTD_initStaticCStream`
- `archive\ZSTD_initStaticDCtx`
- `archive\ZSTD_initStaticDStream`
- `archive\ZSTD_isDeterministicBuild` — Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version.
- `archive\ZSTD_maxCLevel`
- `archive\ZSTD_minCLevel`
- `archive\ZSTD_nextInputType`
- `archive\ZSTD_resetCStream`
- `archive\ZSTD_resetDStream`
- `archive\ZSTD_toFlushNow` — Tell how many bytes are ready to be flushed immediately.
- `archive\call_zopen64`
- `archive\call_zseek64`
- `archive\call_ztell64`
- `archive\gzbuffer`
- `archive\gzdirect`
- `archive\gzdopen` — Associate a gzFile with the file descriptor fd.
- `archive\gzfread` — Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does.
- `archive\gzfwrite` — Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types.
- `archive\gzgets` — Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered.
- `archive\gzoffset`
- `archive\gzoffset64`
- `archive\gzrewind`
- `archive\gzungetc`
- `archive\gzvprintf`
- `archive\zlibCompileFlags`
- `archive\MatchFinder_Init_HighHash`
- `archive\MatchFinder_Init_LowHash`

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
