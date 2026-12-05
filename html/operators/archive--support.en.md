# Buffers and support operations

Buffers and support operations — the LZ4, LZMA SDK, miniz, MiniZip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_zstd.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_zstd.lmx) |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_zlib.lmx) |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_miniz.lmx) |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) | [Catalog](../../docs/core_catalog/catalog/xlsxio_minizip.lmx) |

<a id="purpose-support"></a>
## Buffers and support operations

- [`archive\AesCbc_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L97)
- [`archive\AesCtr_Code`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L98)
- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L99)
- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L100)
- [`archive\AesGenTables`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L101)
- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L102)
- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L104)
- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L106)
- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L107)
- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L108)
- [`archive\BigAlloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L121)
- [`archive\BigFree`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L123)
- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L131)
- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L132)
- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L133)
- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L134)
- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L135)
- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L137)
- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L138)
- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L139)
- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L146)
- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L147)
- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L148)
- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L149)
- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L150)
- [`archive\CriticalSection_Delete`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L165)
- [`archive\CriticalSection_Enter`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L167)
- [`archive\CriticalSection_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L169)
- [`archive\CriticalSection_Leave`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L170)
- [`archive\Delta_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L174)
- [`archive\Event_Close`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L179)
- [`archive\Event_Reset`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L183)
- [`archive\Event_Set`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L184)
- [`archive\Event_Wait`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L185)
- [`archive\GetMatchesSpec1`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L206)
- [`archive\HandlePtr_Close`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L214)
- [`archive\Handle_WaitObject`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L215)
- [`archive\HeapSort`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L218)
- [`archive\InterlockedDecrement`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L239)
- [`archive\InterlockedIncrement`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L240)
- [`archive\LZ4_createStream`](../../docs/core_catalog/catalog/systems_lz4.lmx#L134)
- [`archive\LZ4_createStreamHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L136) — LZ4_createStreamHC() and LZ4_freeStreamHC() : These functions create and release memory for LZ4 HC streaming state.
- [`archive\LZ4_freeStream`](../../docs/core_catalog/catalog/systems_lz4.lmx#L147)
- [`archive\LZ4_freeStreamHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L149)
- [`archive\LZ4_initStream`](../../docs/core_catalog/catalog/systems_lz4.lmx#L150) — v1.9.0+ An LZ4_stream_t structure must be initialized at least once.
- [`archive\LZ4_initStreamHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L151) — v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t.
- [`archive\LZ4_resetStream`](../../docs/core_catalog/catalog/systems_lz4.lmx#L155)
- [`archive\LZ4_resetStreamHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L156)
- [`archive\LZ4_resetStreamHC_fast`](../../docs/core_catalog/catalog/systems_lz4.lmx#L157)
- [`archive\LZ4_resetStream_fast`](../../docs/core_catalog/catalog/systems_lz4.lmx#L158) — v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).
- [`archive\LZ4_sizeofState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L163)
- [`archive\LZ4_sizeofStateHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L164)
- [`archive\LZ4_versionNumber`](../../docs/core_catalog/catalog/systems_lz4.lmx#L165)
- [`archive\LZ4_versionString`](../../docs/core_catalog/catalog/systems_lz4.lmx#L166)
- [`archive\LoadSecurityDlls`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L241)
- [`archive\LzFindPrepare`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L249)
- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L310)
- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L311)
- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L312)
- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L313)
- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L314)
- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L315)
- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L316)
- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L317)
- [`archive\MatchFinder_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L318)
- [`archive\MatchFinder_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L319)
- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L320)
- [`archive\MatchFinder_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L321)
- [`archive\MatchFinder_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L322)
- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L323)
- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L327)
- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L328)
- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L330)
- [`archive\MidAlloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L340)
- [`archive\MidFree`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L342)
- [`archive\MtCoder_Code`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L344)
- [`archive\MtCoder_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L345)
- [`archive\MtCoder_Destruct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L346)
- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L354)
- [`archive\MtProgress_GetError`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L356)
- [`archive\MtProgress_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L357)
- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L358)
- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L359)
- [`archive\MtProgress_SetError`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L360)
- [`archive\MyAlloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L361)
- [`archive\MyFree`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L362)
- [`archive\MyRealloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L363)
- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L364)
- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L376)
- [`archive\Ppmd7_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L377)
- [`archive\Ppmd7_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L378)
- [`archive\Ppmd7_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L383)
- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L384)
- [`archive\Ppmd7_Update1`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L385)
- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L386)
- [`archive\Ppmd7_Update2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L387)
- [`archive\Semaphore_Close`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L416)
- [`archive\Semaphore_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L419)
- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L421)
- [`archive\Semaphore_Release1`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L422)
- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L424)
- [`archive\Semaphore_Wait`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L425)
- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L466)
- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L467)
- [`archive\Thread_Close`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L469)
- [`archive\Thread_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L471)
- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L472)
- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L473)
- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L475)
- [`archive\Thread_Wait_Close`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L476)
- [`archive\XzCheck_Final`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L489)
- [`archive\XzCheck_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L490)
- [`archive\XzCheck_Update`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L491)
- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L502)
- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L507)
- [`archive\Xz_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L520)
- [`archive\Xz_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L523)
- [`archive\Xz_ParseHeader`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L527)
- [`archive\Xz_ReadHeader`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L528)
- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L529)
- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L530)
- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L531)
- [`archive\Xzs_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L533)
- [`archive\Xzs_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L534)
- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L537) — Xzs_ReadBackward() must be called for empty CXzs object.
- [`archive\ZSTD_CCtx_refThreadPool`](../../docs/core_catalog/catalog/archives_zstd.lmx#L82)
- [`archive\ZSTD_CCtx_reset`](../../docs/core_catalog/catalog/archives_zstd.lmx#L83) — There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one.
- [`archive\ZSTD_CCtx_setPledgedSrcSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L89) — Total input data size to be compressed as a single frame.
- [`archive\ZSTD_CStreamInSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L91)
- [`archive\ZSTD_CStreamOutSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L92)
- [`archive\ZSTD_DCtx_reset`](../../docs/core_catalog/catalog/archives_zstd.lmx#L100) — Return a DCtx to clean state.
- [`archive\ZSTD_DStreamInSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L106)
- [`archive\ZSTD_DStreamOutSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L107)
- [`archive\ZSTD_createCCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L137)
- [`archive\ZSTD_createCCtx_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L139)
- [`archive\ZSTD_createCStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L144)
- [`archive\ZSTD_createCStream_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L145)
- [`archive\ZSTD_createDCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L146)
- [`archive\ZSTD_createDCtx_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L147)
- [`archive\ZSTD_createDStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L151)
- [`archive\ZSTD_createDStream_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L152)
- [`archive\ZSTD_createThreadPool`](../../docs/core_catalog/catalog/archives_zstd.lmx#L153)
- [`archive\ZSTD_defaultCLevel`](../../docs/core_catalog/catalog/archives_zstd.lmx#L169)
- [`archive\ZSTD_endStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L170) — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).
- [`archive\ZSTD_estimateCCtxSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L171) — ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation.
- [`archive\ZSTD_estimateCStreamSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L176) — ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one.
- [`archive\ZSTD_estimateDCtxSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L179)
- [`archive\ZSTD_estimateDStreamSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L181)
- [`archive\ZSTD_flushStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L185) — Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).
- [`archive\ZSTD_freeCCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L187)
- [`archive\ZSTD_freeCStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L190)
- [`archive\ZSTD_freeDCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L191)
- [`archive\ZSTD_freeDStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L193)
- [`archive\ZSTD_freeThreadPool`](../../docs/core_catalog/catalog/archives_zstd.lmx#L195)
- [`archive\ZSTD_getErrorCode`](../../docs/core_catalog/catalog/archives_zstd.lmx#L204)
- [`archive\ZSTD_getErrorName`](../../docs/core_catalog/catalog/archives_zstd.lmx#L205)
- [`archive\ZSTD_getErrorString`](../../docs/core_catalog/catalog/archives_zstd.lmx#L206)
- [`archive\ZSTD_initCStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L212)
- [`archive\ZSTD_initCStream_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L213)
- [`archive\ZSTD_initCStream_srcSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L214)
- [`archive\ZSTD_initDStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L218) — Initialize/reset DStream state for new decompression operation.
- [`archive\ZSTD_initStaticCCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L221) — ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer.
- [`archive\ZSTD_initStaticCStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L223)
- [`archive\ZSTD_initStaticDCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L224)
- [`archive\ZSTD_initStaticDStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L226)
- [`archive\ZSTD_isDeterministicBuild`](../../docs/core_catalog/catalog/archives_zstd.lmx#L228) — Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version.
- [`archive\ZSTD_isError`](../../docs/core_catalog/catalog/archives_zstd.lmx#L229) — Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().
- [`archive\ZSTD_maxCLevel`](../../docs/core_catalog/catalog/archives_zstd.lmx#L232)
- [`archive\ZSTD_minCLevel`](../../docs/core_catalog/catalog/archives_zstd.lmx#L234)
- [`archive\ZSTD_nextInputType`](../../docs/core_catalog/catalog/archives_zstd.lmx#L235)
- [`archive\ZSTD_resetCStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L239)
- [`archive\ZSTD_resetDStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L240)
- [`archive\ZSTD_sizeof_CCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L243)
- [`archive\ZSTD_sizeof_CStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L245)
- [`archive\ZSTD_sizeof_DCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L246)
- [`archive\ZSTD_sizeof_DStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L248)
- [`archive\ZSTD_toFlushNow`](../../docs/core_catalog/catalog/archives_zstd.lmx#L249) — Tell how many bytes are ready to be flushed immediately.
- [`archive\ZSTD_versionNumber`](../../docs/core_catalog/catalog/archives_zstd.lmx#L250) — Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).
- [`archive\ZSTD_versionString`](../../docs/core_catalog/catalog/archives_zstd.lmx#L251)
- [`archive\call_zopen64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L53)
- [`archive\call_zseek64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L54)
- [`archive\call_ztell64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L55)
- [`archive\gzbuffer`](../../docs/core_catalog/catalog/base_zlib.lmx#L93)
- [`archive\gzdirect`](../../docs/core_catalog/catalog/base_zlib.lmx#L98)
- [`archive\gzdopen`](../../docs/core_catalog/catalog/base_zlib.lmx#L99) — Associate a gzFile with the file descriptor fd.
- [`archive\gzfread`](../../docs/core_catalog/catalog/base_zlib.lmx#L103) — Read and decompress up to nitems items of size size from file into buf, otherwise operating as gzread() does.
- [`archive\gzfwrite`](../../docs/core_catalog/catalog/base_zlib.lmx#L104) — Compress and write nitems items of size size from buf to file, duplicating the interface of stdio's fwrite(), with size_t request and return types.
- [`archive\gzgets`](../../docs/core_catalog/catalog/base_zlib.lmx#L108) — Read and decompress bytes from file into buf, until len-1 characters are read, or until a newline character is read and transferred to buf, or an end-of-file condition is encountered.
- [`archive\gzoffset`](../../docs/core_catalog/catalog/base_zlib.lmx#L110)
- [`archive\gzoffset64`](../../docs/core_catalog/catalog/base_zlib.lmx#L111)
- [`archive\gzrewind`](../../docs/core_catalog/catalog/base_zlib.lmx#L120)
- [`archive\gzungetc`](../../docs/core_catalog/catalog/base_zlib.lmx#L128)
- [`archive\gzvprintf`](../../docs/core_catalog/catalog/base_zlib.lmx#L129)
- [`archive\miniz__zError`](../../docs/core_catalog/catalog/systems_miniz.lmx#L216)
- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/catalog/systems_miniz.lmx#L83)
- [`archive\miniz_def_free_func`](../../docs/core_catalog/catalog/systems_miniz.lmx#L84)
- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/catalog/systems_miniz.lmx#L85)
- [`archive\mz_error`](../../docs/core_catalog/catalog/systems_miniz.lmx#L98)
- [`archive\mz_free`](../../docs/core_catalog/catalog/systems_miniz.lmx#L102) — mz_free() internally uses the MZ_FREE() macro (which by default calls free() unless you've modified the MZ_MALLOC macro) to release a block allocated from the heap.
- [`archive\mz_version`](../../docs/core_catalog/catalog/systems_miniz.lmx#L112)
- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L582)
- [`archive\z7_AlignedFree`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L583)
- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L584)
- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L586)
- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L588)
- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L590)
- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L592)
- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L594)
- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L596)
- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L598)
- [`archive\z7_LargePage_Set`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L603)
- [`archive\z7_SwapBytes2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L604)
- [`archive\z7_SwapBytes4`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L605)
- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L606)
- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L607)
- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L608)
- [`archive\z7_x86_cpuid`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L609)
- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L610)
- [`archive\zlibCompileFlags`](../../docs/core_catalog/catalog/base_zlib.lmx#L168)
- [`archive\zlibVersion`](../../docs/core_catalog/catalog/base_zlib.lmx#L169) — The application can compare zlibVersion and ZLIB_VERSION for consistency.
- [`archive\zlib__zError`](../../docs/core_catalog/catalog/base_zlib.lmx#L161)

<a id="example-capi_4ff949c990ba23b6"></a>
### Example: `archive\ZSTD_versionNumber`

Read the exact version of the pinned Zstandard snapshot.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_4ff949c990ba23b6\invoke()
```

The example check expects: `10600`.

[Example and result check](../../docs/core_catalog/bindings/archives_zstd.help.lmx)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
