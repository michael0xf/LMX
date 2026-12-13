# Compression

Compression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3224) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_zstd.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13903) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_zlib.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12291) | DEFLATE/zlib compression with checksums and streaming state. |
| heatshrink | [Help](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12) | Streaming compression for constrained systems uses sink, poll and finish states rather than assuming one input call produces all output. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_lz4.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L991) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_miniz.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8557) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-compression"></a>
## Compression

One-shot compression processes a complete buffer; streaming processes successive chunks through a retained context. Size the destination with the bound function, then retain the actual number of bytes produced.

### Block transforms and encryption

AES, BCJ2 and Delta transform blocks using their own algorithms; their state is separate from compression-codec state.

| Arguments | Purpose and use |
| --- | --- |
| `ivAes`, `aes`, `key`, `keySize` | `ivAes` holds CBC state and the expanded key. `Aes_SetKey_Enc` prepares `aes` from input `key`; `keySize` is 16, 24 or 32 bytes. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. Delta also transforms `data` in place: `size` is the byte count, `delta` is the backward distance and `state` retains history between chunks. |
| `p` | BCJ2 state holds its input and output stream positions. `Init` prepares the state; `Encode` or `Decode` processes available data. |

- [`archive\AesCbc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L6488)

  **Call shape [`AesCbc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L6488):**

  ```lm2
  archive\lzma_sdk\AesCbc_Encode(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-47) · [LMX adapter: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6c112a4d19b29c3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6496)

  **Call shape [`AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6496):**

  ```lm2
  archive\lzma_sdk\AesCbc_Encode_HW(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-51) · [LMX adapter: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_27a1ccc3c5d43a84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archive.lm2#L6553)

  **Call shape [`Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archive.lm2#L6553):**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Enc(input_aes input_key input_keySize)
  ```

  Source: [Aes.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-24) · [LMX adapter: archive.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6537)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d846925604349a1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L7036)

  at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream

  **Call shape [`Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L7036):**

  ```lm2
  archive\lzma_sdk\Bcj2Enc_Encode(input_p)
  ```

  Source: [Bcj2.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-294) · [LMX adapter: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7028) · [Bcj2.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-302) · [LMX adapter: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7028)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8059e7128a56d11b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/bindings/archive.lm2#L7042)

  **Call shape [`Bcj2Enc_Init`](../../docs/core_catalog/bindings/archive.lm2#L7042):**

  ```lm2
  archive\lzma_sdk\Bcj2Enc_Init(input_p)
  ```

  <a id="worked-capi_df1b693f0808e2ca"></a>
  **LMX example · `Bcj2Enc_Init`**

  Call `Bcj2Enc_Init` only after a settings change.

  ```lm2
  if: settingsChanged
      archive\lzma_sdk\Bcj2Enc_Init(p)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [Bcj2.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-291) · [LMX adapter: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7028) · [Bcj2.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-289) · [LMX adapter: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7028)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_df1b693f0808e2ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Delta_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5389)

  **Call shape [`Delta_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5389):**

  ```lm2
  archive\lzma_sdk\Delta_Encode(input_state input_delta input_data input_size)
  ```

  **C implementation:** [Delta.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-16)

  Source: [Delta.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-14) · [LMX adapter: archive.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5369)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bc446e375607c66a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

  <a id="scenario-more_data_lzma_delta"></a>
  **Prepare samples with a delta filter**

  A delta filter replaces bytes with differences from earlier samples; repeated differences can then compress well. Use a distance of one byte for samples 10, 13, 16, 19.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"

  LzmaDelta:
      return: int
      run:
          [256]uint8_t: state
          [4]uint8_t:
              samples := [10, 13, 16, 19]
              original := [10, 13, 16, 19]
          archive\Delta_Init(@state[0])
          archive\Delta_Encode(@state[0], 1, @samples[0], 4)
          Standard\assert(samples[0] = 10 && samples[1] = 3 && samples[2] = 3 && samples[3] = 3)
          archive\Delta_Init(@state[0])
          archive\Delta_Decode(@state[0], 1, @samples[0], 4)
          Standard\assert(Standard\memcmp(@samples[0], @original[0], 4) = 0)
          Standard\puts("delta: 10, 3, 3, 3; restored 4 samples")
          return: 0
  ```

  The encoded sequence is 10, 3, 3, 3. Reset the state before decoding and verify exact recovery of the original four samples.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_lzma_delta.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_lzma_delta.lm3&lang=en&ref=main#line-1)

### Size bounds and parameters

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `sourceLen`, `source_len`, `inputSize` | `src` is the input buffer; the other parameters specify input bytes. `compressBound` estimates output capacity, whereas `ZSTD_sequenceBound` estimates a count of `ZSTD_Sequence` elements. |
| `dst`, `targetDstSize` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `strm`, `pStream`, `LZ4_streamHCPtr`, `stateHC`, `state` | Working encoder state. In `*Props_Init` and `*Props_Normalize`, `p` is a mutable settings object; in `Xz_GetPackSize`, it is the XZ stream description. |
| `props`, `props2`, `compressionLevel`, `level`, `acceleration`, `preferencesPtr`, `prefsPtr`, `params`, `strategy` | Input compression settings: level and strategy, LZMA settings or LZ4 frame preferences. `acceleration` controls LZ4 match-search speed. |
| `srcSizePtr` | In `LZ4_*_destSize`, holds available input bytes before the call and consumed bytes afterward. `targetDstSize` limits output; the return value reports bytes written. |
| `sequenceProducer`, `sequenceProducerState` | The Zstandard callback produces literal/match sequences and receives its associated user state. |
| `expectedDataSiize` | Expected total LZMA/XZ input size in bytes. `expectedDataSiize` retains the adapter’s spelling. |
| `properties`, `size` | `LzmaEnc_WriteProperties` writes format properties to `properties`; `size` supplies capacity and then receives the written size. |
| `good_length`, `max_lazy`, `nice_length`, `max_chain` | `deflateTune` match-length and search limits. `max_chain` limits the number of chain entries examined. |

- [`archive\LZ4F_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L2683)

  Provides minimum dstCapacity required to guarantee success of LZ4F_compressUpdate(), given a srcSize and preferences, for a worst case scenario. Smaller capacities are allowed, but then the operation may fail. When srcSize==0, LZ4F_compressBound() provides a dstCapacity for LZ4F_flush() and LZ4F_compressEnd() instead : in single-threaded mode, their output remains strictly below it, so that a single invocation completes them ; with nbWorkers >= 1, each invocation emits at least one job, see LZ4F_preferences_t.nbWorkers.

  **Result:** is always the same for a srcSize and prefsPtr.
  prefsPtr is optional : when NULL is provided, preferences will be set to cover worst case scenario.
  tech details :
  if automatic flushing is not enabled, counts (srcSize / blockSize + 1) blocks, stored uncompressed :
  internal buffer might already be filled by up to (blockSize-1) bytes, emitted as a separate partial block
  when switching between compressed and uncompressed input, or remaining from an incomplete LZ4F_flush().

  With nbWorkers >= 1 (and no autoFlush), jobs replace blocks : it counts ceil(srcSize / jobSize) jobs (1 job if srcSize == 0),
  see LZ4F_preferences_t.nbWorkers. It also includes frame footer (ending + checksum), since it might be generated by LZ4F_compressEnd().
  doesn't include frame header, as it was already generated by LZ4F_compressBegin().

  minimum capacity of dstBuffer for a given srcSize to handle worst case scenario.
  LZ4F_preferences_t structure is optional : if NULL, preferences will be set to cover worst case scenario.
  This function cannot fail.

  **Call shape [`LZ4F_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L2683):**

  ```lm2
  archive\lz4\LZ4F_compressBound(input_srcSize input_prefsPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Provides minimum dstCapacity required to guarantee success of LZ4F_compressUpdate(), given a srcSize and preferences, for a worst case scenario. Smaller capacities are allowed, but then the operation may fail. When srcSize==0, LZ4F_compressBound() provides a dstCapacity for LZ4F_flush() and LZ4F_compressEnd() instead : in single-threaded mode, their output remains strictly below it, so that a single invocation completes them ; with nbWorkers >= 1, each invocation emits at least one job, see LZ4F_preferences_t.nbWorkers.

  Note that the result is only valid for a single invocation of LZ4F_compressUpdate(). When invoking LZ4F_compressUpdate() multiple times, if the output buffer is gradually filled up instead of emptied and re-used from its start, one must check if there is enough remaining capacity before each invocation, using LZ4F_compressBound().

  LZ4F_compressBound() :

  </details>

  **C implementation:** [lz4frame.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-1128)

  Source: [lz4frame.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-1123) · [lz4frame.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-390) · [LMX adapter: archive.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2662)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6d7e0d1c4c02c5e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:412 (lz4: LZ4F_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-412) · [LMX adapter: archive.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2662)

- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/archive.lm2#L2658)

  Returns the maximum possible compressed size with LZ4F_compressFrame() given srcSize and preferences. `preferencesPtr` is optional. It can be replaced by NULL, in which case, the function will assume default preferences. Note : this result is only usable with LZ4F_compressFrame(). It may also be relevant to LZ4F_compressUpdate() _only if_ no flush() operation is ever performed.

  **Call shape [`LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/archive.lm2#L2658):**

  ```lm2
  archive\lz4\LZ4F_compressFrameBound(input_srcSize input_preferencesPtr)
  ```

  **C implementation:** [lz4frame.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-470)

  Source: [lz4frame.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-288) · [LMX adapter: archive.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2646) · [lz4frame.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-294) · [LMX adapter: archive.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2646)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_edec6f0d099544d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:294 (lz4: LZ4F_compressFrameBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-294) · [LMX adapter: archive.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2646)

- [`archive\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L1313)

  Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size). Macro LZ4_COMPRESSBOUND() is also provided for compilation-time evaluation (stack memory allocation for example). Note that LZ4_compress_default() compresses faster when dstCapacity is >= LZ4_compressBound(srcSize)

  **Result:** maximum output size in a "worst case" scenario
  or 0, if input size is incorrect (too large or negative)

  **LMX example:**

  ```lm2
  archive\lz4\compressBound(0)
  ```

  Expected result — `16`.

  **Call shape [`LZ4_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L1313):**

  ```lm2
  archive\lz4\compressBound(input_inputSize)
  ```

  **C implementation:** [lz4.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-779)

  Source: [lz4.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-224) · [LMX adapter: archive.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1303) · [lz4.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-233) · [LMX adapter: archive.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1303)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_0ee85d15bc2c0093).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:233 (lz4: LZ4_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-233) · [LMX adapter: archive.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1303)

- [`archive\compress_HC_continue_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2086)

  v1.9.0+ Similar to LZ4_compress_HC_continue(), but will read as much data as possible from `src` to fit into `targetDstSize` budget. Result is provided into 2 parts :

  **Result:** : the number of bytes written into 'dst' (necessarily <= targetDstSize)
  or 0 if compression fails.
  `srcSizePtr` : on success, *srcSizePtr will be updated to indicate how much bytes were read from `src`.
  Note that this function may not consume the entire input.

  **Call shape [`LZ4_compress_HC_continue_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2086):**

  ```lm2
  archive\lz4\compress_HC_continue_destSize(input_LZ4_streamHCPtr input_src input_dst input_srcSizePtr input_targetDstSize)
  ```

  **C implementation:** [lz4hc.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1845)

  Source: [lz4hc.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-167) · [LMX adapter: archive.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2066) · [lz4hc.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-177) · [LMX adapter: archive.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2066)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2ecfc1ead01a8e0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\compress_HC_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2465)

  v1.9.0+ Will compress as much data as possible from `src` to fit into `targetDstSize` budget. Result is provided in 2 parts :

  **Result:** : the number of bytes written into 'dst' (necessarily <= targetDstSize)
  or 0 if compression fails.
  `srcSizePtr` : on success, *srcSizePtr is updated to indicate how much bytes were read from `src`

  **Call shape [`LZ4_compress_HC_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2465):**

  ```lm2
  archive\lz4\compress_HC_destSize(input_stateHC input_src input_dst input_srcSizePtr input_targetDstSize input_compressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  state is presumed sized correctly (>= sizeof(LZ4_streamHC_t))

  </details>

  **C implementation:** [lz4hc.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1639)

  Source: [lz4hc.c:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1638) · [lz4hc.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-86) · [LMX adapter: archive.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2445)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_1da1619925921289).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\compress_destSize`](../../docs/core_catalog/bindings/archive.lm2#L1561)

  Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'. This function either compresses the entire 'src' content into 'dst' if it's large enough, or fill 'dst' buffer completely with as much data as possible from 'src'. note: acceleration parameter is fixed to "default".

  **Result:** : Nb bytes written into 'dst' (necessarily <= dstCapacity)
  or 0 if compression fails.

  Note : 'targetDstSize' must be >= 1, because it's the smallest valid lz4 payload.

  Note 2:from v1.8.2 to v1.9.1, this function had a bug (fixed in v1.9.2+):
  the produced compressed content could, in rare circumstances,
  require to be decompressed into a destination buffer
  larger by at least 1 byte than decompressesSize.
  If an application uses `LZ4_compress_destSize()`,
  it's highly recommended to update liblz4 to v1.9.2 or better.
  If this can't be done or ensured,
  the receiving decompression function should provide
  a dstCapacity which is > decompressedSize, by at least 1 byte.
  See https://github.com/lz4/lz4/issues/859 for details

  **Call shape [`LZ4_compress_destSize`](../../docs/core_catalog/bindings/archive.lm2#L1561):**

  ```lm2
  archive\lz4\compress_destSize(input_src input_dst input_srcSizePtr input_targetDstSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  *srcSizePtr : in+out parameter. Initially contains size of input.
  Will be modified to indicate how many bytes where read from 'src' to fill 'dst'.
  New value is necessarily <= input value.

  </details>

  **C implementation:** [lz4.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1636)

  Source: [lz4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-255) · [LMX adapter: archive.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1538) · [lz4.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-281) · [LMX adapter: archive.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1538)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_d81facf8a6b1433c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:281 (lz4: LZ4_compress_destSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-281) · [LMX adapter: archive.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1538)

- [`archive\compress_destSize_extState`](../../docs/core_catalog/bindings/archive.lm2#L2487)

  introduced in v1.10.0 Same as LZ4_compress_destSize(), but using an externally allocated state. Also: exposes @acceleration

  **Call shape [`LZ4_compress_destSize_extState`](../../docs/core_catalog/bindings/archive.lm2#L2487):**

  ```lm2
  archive\lz4\compress_destSize_extState(input_state input_src input_dst input_srcSizePtr input_targetDstSize input_acceleration)
  ```

  **C implementation:** [lz4.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1627)

  Source: [lz4.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-630) · [LMX adapter: archive.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2469) · [lz4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-634) · [LMX adapter: archive.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2469)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_8515a2519fe9eb72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:634 (lz4: LZ4_compress_destSize_extState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-634) · [LMX adapter: archive.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2469)

- [`archive\Lzma2EncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7180)

  **Call shape [`Lzma2EncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7180):**

  ```lm2
  archive\lzma_sdk\Lzma2EncProps_Init(input_p)
  ```

  Source: [Lzma2Enc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-24) · [LMX adapter: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7175) · [Lzma2Enc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-22) · [LMX adapter: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e2b0589698563d9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2EncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7186)

  **Call shape [`Lzma2EncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7186):**

  ```lm2
  archive\lzma_sdk\Lzma2EncProps_Normalize(input_p)
  ```

  Source: [Lzma2Enc.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-25) · [LMX adapter: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7175) · [Lzma2Enc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-22) · [LMX adapter: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7175)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_51f8e6813c822bd5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4619)

  **Call shape [`Lzma2Enc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4619):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_SetDataSize(input_p input_expectedDataSiize)
  ```

  Source: [Lzma2Enc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-47) · [LMX adapter: archive.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4613)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_151d319bdff3ecf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4632)

  **Call shape [`Lzma2Enc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4632):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_SetProps(input_p input_props)
  ```

  Source: [Lzma2Enc.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-46) · [LMX adapter: archive.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4624) · [Lzma2Enc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-22) · [LMX adapter: archive.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4624)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ca29934f029a232d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L3494)

  **Call shape [`Lzma2Enc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L3494):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_WriteProperties(input_p)
  ```

  Source: [Lzma2Enc.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-48) · [LMX adapter: archive.lm2:3489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3489)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ebd4f68894271d78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncProps_GetDictSize`](../../docs/core_catalog/bindings/archive.lm2#L7690)

  **Call shape [`LzmaEncProps_GetDictSize`](../../docs/core_catalog/bindings/archive.lm2#L7690):**

  ```lm2
  archive\lzma_sdk\LzmaEncProps_GetDictSize(input_props2)
  ```

  Source: [LzmaEnc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-43) · [LMX adapter: archive.lm2:7684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7684) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:7684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7684)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_aa6ea01878db3f15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7205)

  **Call shape [`LzmaEncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7205):**

  ```lm2
  archive\lzma_sdk\LzmaEncProps_Init(input_p)
  ```

  Source: [LzmaEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7200) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7200)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_34172ad2da898484).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7211)

  **Call shape [`LzmaEncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7211):**

  ```lm2
  archive\lzma_sdk\LzmaEncProps_Normalize(input_p)
  ```

  Source: [LzmaEnc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-42) · [LMX adapter: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7200) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7200)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d33cd1e66e3ff8dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/bindings/archive.lm2#L3548)

  **Call shape [`LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/bindings/archive.lm2#L3548):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_IsWriteEndMark(input_p)
  ```

  Source: [LzmaEnc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-69) · [LMX adapter: archive.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3543)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b51c9756c01df2e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4674)

  **Call shape [`LzmaEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4674):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_SetDataSize(input_p input_expectedDataSiize)
  ```

  Source: [LzmaEnc.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-67) · [LMX adapter: archive.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4668)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_00806b834bf773df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4726)

  **Call shape [`LzmaEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4726):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_SetProps(input_p input_props)
  ```

  Source: [LzmaEnc.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-66) · [LMX adapter: archive.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4718) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4718)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_edbef6ce52337374).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L4688)

  **Call shape [`LzmaEnc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L4688):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_WriteProperties(input_p input_properties input_size)
  ```

  Source: [LzmaEnc.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-68) · [LMX adapter: archive.lm2:4679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4679)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e44bc8909a8ba438).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4782)

  **Call shape [`XzEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4782):**

  ```lm2
  archive\lzma_sdk\XzEnc_SetDataSize(input_p input_expectedDataSiize)
  ```

  Source: [XzEnc.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-52) · [LMX adapter: archive.lm2:4776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4776)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5eae06bea828ca52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4795)

  **Call shape [`XzEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4795):**

  ```lm2
  archive\lzma_sdk\XzEnc_SetProps(input_p input_props)
  ```

  Source: [XzEnc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-51) · [LMX adapter: archive.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4787) · [XzEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4787)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d0a72de0f62d9f8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzFilterProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7593)

  **Call shape [`XzFilterProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7593):**

  ```lm2
  archive\lzma_sdk\XzFilterProps_Init(input_p)
  ```

  Source: [XzEnc.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-26) · [LMX adapter: archive.lm2:7588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7588) · [XzEnc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-24) · [LMX adapter: archive.lm2:7588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7588)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_96735bd0cda0115f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7603)

  **Call shape [`XzProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7603):**

  ```lm2
  archive\lzma_sdk\XzProps_Init(input_p)
  ```

  Source: [XzEnc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-43) · [LMX adapter: archive.lm2:7598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7598) · [XzEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:7598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7598)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a35956fddf606937).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_GetPackSize`](../../docs/core_catalog/bindings/archive.lm2#L7701)

  **Call shape [`Xz_GetPackSize`](../../docs/core_catalog/bindings/archive.lm2#L7701):**

  ```lm2
  archive\lzma_sdk\Xz_GetPackSize(input_p)
  ```

  Source: [Xz.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-131) · [LMX adapter: archive.lm2:7695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7695) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:7695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7695)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b39f2d9f97fe21f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L14990)

  Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params. This is used for accurate size estimation with ZSTD_estimateCCtxSize_usingCCtxParams(), which is needed when creating a ZSTD_CCtx with ZSTD_initStaticCCtx().

  **Call shape [`ZSTD_CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L14990):**

  ```lm2
  archive\zstd\CCtxParams_registerSequenceProducer(input_params input_sequenceProducerState input_sequenceProducer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you are using the external sequence producer API in a scenario where ZSTD_initStaticCCtx()
  is required, then this function is for you. Otherwise, you probably don't need it.

  See tests/zstreamtest.c for example usage.

  </details>

  **C implementation:** [zstd.c:32088](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32088)

  Source: [zstd.h:3038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3038) · [LMX adapter: archive.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14978) · [zstd.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3048) · [LMX adapter: archive.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14978)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ec358fa1f7ee7801).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3048 (zstd: ZSTD_CCtxParams_registerSequenceProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3048) · [LMX adapter: archive.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14978)

- [`archive\zstd\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L16610)

  < maximum compressed size in worst case single-pass scenario

  **Upstream usage excerpt:**

  ```c

  static void compress_orDie(const char* fname, const char* oname)
  {
      size_t fSize;
      void* const fBuff = mallocAndLoadFile_orDie(fname, &fSize);
      size_t const cBuffSize = ZSTD_compressBound(fSize);
      void* const cBuff = malloc_orDie(cBuffSize);

      /* Compress.
       * If you are doing many compressions, you may want to reuse the context.
       * See the multiple_simple_compression.c example.
       */
      size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L16610):**

  ```lm2
  archive\zstd\compressBound(input_srcSize)
  ```

  **C implementation:** [zstd.c:23641](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23641)

  Source: [zstd.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-272) · [LMX adapter: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604) · [simple_compression.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_compression.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c8501e55fe98b393).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:272 (zstd: ZSTD_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-272) · [LMX adapter: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604)

- [`archive\findFrameCompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14542)

  Requires v1.4.0+ `src` should point to the start of a ZSTD frame or skippable frame. `srcSize` must be >= first frame size

  **Result:** : the compressed size of the first frame starting at `src`,
  suitable to pass as `srcSize` to `ZSTD_decompress` or similar,
  or an error code if input is invalid
  Note 1: this method is called _find*() because it's not enough to read the header,
  it may have to scan through the frame's content, to reach its end.
  Note 2: this method also works with Skippable Frames. In which case,
  it returns the size of the complete skippable frame,
  which is always equal to its content size + 8 bytes for headers.

  **Call shape [`ZSTD_findFrameCompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14542):**

  ```lm2
  archive\zstd\findFrameCompressedSize(input_src input_srcSize)
  ```

  <a id="worked-capi_aa79a7c76921c349"></a>
  **LMX example · `ZSTD_findFrameCompressedSize`**

  Compare the result of `findFrameCompressedSize` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := archive\zstd\findFrameCompressedSize(src srcSize)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [zstd.c:43946](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43946)

  Source: [zstd.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-216) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512) · [zstd.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-227) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_aa79a7c76921c349).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:227 (zstd: ZSTD_findFrameCompressedSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-227) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

- [`archive\sequenceBound`](../../docs/core_catalog/bindings/archive.lm2#L16618)

  `srcSize` : size of the input buffer

  **Result:** : upper-bound for the number of sequences that can be generated
  from a buffer of srcSize bytes

  note : returns number of sequences - to get bytes, multiply by sizeof(ZSTD_Sequence).

  **Call shape [`ZSTD_sequenceBound`](../../docs/core_catalog/bindings/archive.lm2#L16618):**

  ```lm2
  archive\zstd\sequenceBound(input_srcSize)
  ```

  **C implementation:** [zstd.c:27044](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27044)

  Source: [zstd.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1656) · [LMX adapter: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604) · [zstd.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1663) · [LMX adapter: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7dbefc9b47df67de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1663 (zstd: ZSTD_sequenceBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1663) · [LMX adapter: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604)

- [`archive\compressBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13604)

  =========================================================================== If the default memLevel or windowBits for deflateInit() is changed, then this function needs to be updated.

  **Call shape [`compressBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13604):**

  ```lm2
  archive\zlib\compressBound_z(input_sourceLen)
  ```

  **C implementation:** [compress.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-91)

  Source: [compress.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-87) · [zlib.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1312) · [LMX adapter: archive.lm2:13597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c30b04673b66d467).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13385)

  ========================================================================= For the default windowBits of 15 and memLevel of 8, this function returns a close to exact, as well as small, upper bound on the compressed size. This is an expansion of ~0.03%, plus a small constant.

  **Call shape [`deflateBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13385):**

  ```lm2
  archive\zlib\deflateBound_z(input_strm input_sourceLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For any setting other than those defaults for windowBits and memLevel, one
  of two worst case bounds is returned. This is at most an expansion of ~4% or
  ~13%, plus a small constant.

  Both the 0.03% and 4% derive from the overhead of stored blocks. The first
  one is for stored blocks of 16383 bytes (memLevel == 8), whereas the second
  is for stored blocks of 127 bytes (the worst case memLevel == 1). The
  expansion results from five bytes of header for each stored block.

  The larger expansion of 13% results from a window size less than or equal to
  the symbols buffer size (windowBits <= memLevel + 7). In that case some of
  the data being compressed may have slid out of the sliding window, impeding
  a stored block from being emitted. Then the only choice is a fixed or
  dynamic block, where a fixed block limits the maximum expansion to 9 bits
  per 8-bit byte, plus 10 bits for every block. The smallest block size for
  which this can occur is 255 (memLevel == 2).

  Shifts are used to approximate divisions, for speed.

  </details>

  **C implementation:** [deflate.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-875)

  Source: [deflate.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-851) · [zlib.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-771) · [LMX adapter: archive.lm2:13375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_e2879a1aa3425556).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateParams`](../../docs/core_catalog/bindings/archive.lm2#L13205)

  This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state. The stream will leave the compression level and any other attributes that may have been set unchanged. total_in, total_out, adler, and msg are initialized.

  **Call shape [`deflateParams`](../../docs/core_catalog/bindings/archive.lm2#L13205):**

  ```lm2
  archive\zlib\deflateParams(input_strm input_level input_strategy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflateReset returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent (such as zalloc or state being Z_NULL).

  </details>

  **C implementation:** [deflate.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-793)

  Source: [zlib.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-705) · [LMX adapter: archive.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13193) · [zlib.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-715) · [LMX adapter: archive.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_dac5e153fedd9bb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateTune`](../../docs/core_catalog/bindings/archive.lm2#L13224)

  Dynamically update the compression level and compression strategy. The interpretation of level and strategy is as in deflateInit2(). This can be used to switch between compression and straight copy of the input data, or to switch to a different kind of input data requiring a different strategy.

  **Call shape [`deflateTune`](../../docs/core_catalog/bindings/archive.lm2#L13224):**

  ```lm2
  archive\zlib\deflateTune(input_strm input_good_length input_max_lazy input_nice_length input_max_chain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Dynamically update the compression level and compression strategy. The interpretation of level and strategy is as in deflateInit2(). This can be used to switch between compression and straight copy of the input data, or to switch to a different kind of input data requiring a different strategy.

  If the compression approach (which is a function of the level) or the strategy is changed, and if there have been any deflate() calls since the state was initialized or reset, then the input available so far is compressed with the old level and strategy using deflate(strm, Z_BLOCK). There are three approaches for the compression levels 0, 1..3, and 4..9 respectively. The new level and strategy will take effect at the next call of deflate().

  If a deflate(strm, Z_BLOCK) is performed by deflateParams(), and it does
  not have enough output space to complete, then the parameter change will not
  take effect.  In this case, deflateParams() can be called again with the
  same parameters and more output space to try again.

  In order to assure a change in the parameters on the first try, the
  deflate stream should be flushed using deflate() with Z_BLOCK or other flush
  request until strm.avail_out is not zero, before calling deflateParams().
  Then no more input data should be provided before the deflateParams() call.
  If this is done, the old level and strategy will be applied to the data
  compressed before deflateParams(), and the new level and strategy will be
  applied to the data compressed after deflateParams().

  deflateParams returns Z_OK on success, Z_STREAM_ERROR if the source stream
  state was inconsistent or if a parameter was invalid, or Z_BUF_ERROR if
  there was not enough output space to complete the compression of the
  available input data before a change in the strategy or approach.  Note that
  in the case of a Z_BUF_ERROR, the parameters are not changed.  A return
  value of Z_BUF_ERROR is not fatal, in which case deflateParams() can be
  retried with more output space.

  </details>

  **C implementation:** [deflate.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-838)

  Source: [zlib.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-718) · [LMX adapter: archive.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13210) · [zlib.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-753) · [LMX adapter: archive.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6a181ca348b0264d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\miniz\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10330)

  **Call shape [`compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10330):**

  ```lm2
  archive\miniz\compressBound(input_source_len)
  ```

  **Implementation in header:** [miniz.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534) · [LMX adapter: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

  Source: [miniz.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534) · [LMX adapter: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_176c324ae8a006ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:534 (miniz: compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-534) · [LMX adapter: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

- [`archive\deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8979)

  **Call shape [`deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8979):**

  ```lm2
  archive\miniz\deflateBound(input_pStream input_source_len)
  ```

  **Implementation in header:** [miniz.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

  Source: [miniz.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d3d8d8ba3bad46b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:522 (miniz: deflateBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-522) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

- [`archive\mz_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10337)

  mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().

  **Call shape [`mz_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10337):**

  ```lm2
  archive\miniz\mz_compressBound(input_source_len)
  ```

  **C implementation:** [miniz.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-353)

  Source: [miniz.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-405) · [LMX adapter: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325) · [miniz.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-406) · [LMX adapter: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f3b4f0cf04ba26ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:406 (miniz: mz_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-406) · [LMX adapter: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10325)

- [`archive\mz_deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8987)

  mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.

  **Call shape [`mz_deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8987):**

  ```lm2
  archive\miniz\mz_deflateBound(input_pStream input_source_len)
  ```

  **C implementation:** [miniz.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-311)

  Source: [miniz.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-397) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972) · [miniz.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-398) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_05b18431bedbddd3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:398 (miniz: mz_deflateBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-398) · [LMX adapter: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8972)

- [`archive\zlib\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L13476)

  Compresses the source buffer into the destination buffer. The level parameter has the same meaning as in deflateInit. sourceLen is the byte length of the source buffer. Upon entry, destLen is the total size of the destination buffer, which must be at least the value returned by compressBound(sourceLen). Upon exit, destLen is the actual size of the compressed data.

  **Call shape [`compressBound`](../../docs/core_catalog/bindings/archive.lm2#L13476):**

  ```lm2
  archive\zlib\compressBound(input_sourceLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compress2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_BUF_ERROR if there was not enough room in the output buffer,
  Z_STREAM_ERROR if the level parameter is invalid.

  </details>

  **C implementation:** [compress.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-96)

  Source: [zlib.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1298) · [LMX adapter: archive.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13467) · [zlib.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1311) · [LMX adapter: archive.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c96172ff21b7735e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlib\deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L13370)

  Fine tune deflate's internal compression parameters. This should only be used by someone who understands the algorithm used by zlib's deflate for searching for the best matching string, and even then only by the most fanatic optimizer trying to squeeze out the last compressed bit for their specific input data. Read the deflate.c source code for the meaning of the max_lazy, good_length, nice_length, and max_chain parameters.

  **Call shape [`deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L13370):**

  ```lm2
  archive\zlib\deflateBound(input_strm input_sourceLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflateTune() can be called after deflateInit() or deflateInit2(), and
  returns Z_OK on success, or Z_STREAM_ERROR for an invalid deflate stream.

  </details>

  **C implementation:** [deflate.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-948)

  Source: [zlib.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-758) · [LMX adapter: archive.lm2:13359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13359) · [zlib.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-770) · [LMX adapter: archive.lm2:13359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_2f397ebbe75c4840).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

<a id="example-capi_0ee85d15bc2c0093"></a>
#### LMX example · `LZ4_compressBound`

Reserve four bytes for a block header before compressing ten bytes with LZ4.

```lm2
BlockWithHeader:
    return: int
    run:
        int: sourceBytes := 10, capacity := archive\lz4\compressBound(sourceBytes)
        if: capacity = 0
            return: 0
        return: capacity + 4
```

The compressed output bound is 26 bytes. With the header, reserve 30 bytes. Record the actual length after compression.

[`LZ4_compressBound`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_0ee85d15bc2c0093) · [Reference inputs](../../docs/core_catalog/bindings/systems_lz4.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/systems_lz4.help.lm2#L65)

**Practical examples**

- [Transfer an LZ4 block with its length](../../docs/core_catalog/bindings/help/systems_lz4.md#scenario-lz4-block-roundtrip)
- [Choose a deeper LZ4 match search](../../docs/core_catalog/bindings/help/systems_lz4.md#scenario-lz4-high-compression)

<a id="example-capi_c96172ff21b7735e"></a>
#### LMX example · `compressBound`

Before compressing 100 bytes, find the extra space needed beyond the input length. `compressBound` gives an upper bound on the output size.

```lm2
CompressionMargin:
    return: archive\zlib\uLong
    run:
        archive\zlib\uLong: sourceBytes := 100
        archive\zlib\uLong: capacity := archive\zlib\compressBound(sourceBytes)
        return: capacity - sourceBytes
```

A capacity of 113 bytes suffices, so the margin is 13. After compression, keep the actual number of bytes produced.

[`compressBound`](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c96172ff21b7735e) · [Reference inputs](../../docs/core_catalog/bindings/base_zlib.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/base_zlib.help.lm2#L71)

**Practical examples**

- [Combine checksums of two blocks](../../docs/core_catalog/bindings/help/base_zlib.md#scenario-zlib-combine-checksums)
- [Update Adler-32 while reading chunks](../../docs/core_catalog/bindings/help/base_zlib.md#scenario-zlib-incremental-adler)
- [Compress a message and restore every byte](../../docs/core_catalog/bindings/help/base_zlib.md#scenario-zlib-message-roundtrip)

### Creating, resetting and releasing contexts

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dstCapacity` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `pStream`, `strm`, `p`, `hse`, `cctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `level`, `strategy`, `window_bits`, `compressionLevel`, `acceleration`, `windowBits`, `method`, `mem_level`, `memLevel` | Level and strategy configure compression. In zlib/miniz, `method` selects the method, `windowBits`/`window_bits` the window size and stream format, and `memLevel`/`mem_level` the working-memory level. |
| `alloc`, `allocBig`, `customMem`, `pPut_buf_func`, `pPut_buf_user` | `alloc` and additional allocators manage LZMA/XZ memory; `customMem` supplies LZ4F allocation and release functions. In miniz, `pPut_buf_func` receives completed output chunks with `pPut_buf_user`. |
| `window_sz2`, `lookahead_sz2` | Heatshrink specifies window and lookahead sizes as powers of two: a value `n` means `2^n` bytes. |
| `cctxPtr`, `version`, `stream_size` | `cctxPtr` receives a new LZ4F context; `version` supplies `LZ4F_VERSION`. For zlib, `version` is the `ZLIB_VERSION` string and `stream_size` is the size of `z_stream`. |
| `d`, `pComp`, `flags` | `d`/`pComp` is miniz tdefl state; `flags` configures encoding in `tdefl_init`. |

- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2553)

  The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression. This is achieved using LZ4F_createCompressionContext(), which takes as argument a version, and a pointer to LZ4F_cctx*, to write the resulting pointer into. provided MUST be LZ4F_VERSION. It is intended to track potential version mismatch, notably when using DLL.

  **Call shape [`LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2553):**

  ```lm2
  archive\lz4\LZ4F_createCompressionContext(input_cctxPtr input_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression. This is achieved using LZ4F_createCompressionContext(), which takes as argument a version, and a pointer to LZ4F_cctx*, to write the resulting pointer into. provided MUST be LZ4F_VERSION. It is intended to track potential version mismatch, notably when using DLL.

  The function provides a pointer to a fully allocated LZ4F_cctx object. MUST be != NULL. If @return != zero, context creation failed.

  A created compression context can be employed multiple times for consecutive streaming operations. Once all streaming compression jobs are completed, the state object can be released using LZ4F_freeCompressionContext(). Note1 : LZ4F_freeCompressionContext() is always successful.

  Its return value can be ignored. Note2 : LZ4F_freeCompressionContext() works fine with NULL input pointers (do nothing).

  LZ4F_createCompressionContext() :
  The first thing to do is to create a compressionContext object, which will be used in all compression operations.
  This is achieved using LZ4F_createCompressionContext(), which takes as argument a version and an LZ4F_preferences_t structure.
  The version provided MUST be LZ4F_VERSION. It is intended to track potential incompatible differences between different binaries.
  The function will provide a pointer to an allocated LZ4F_compressionContext_t object.
  If the result LZ4F_errorCode_t is not OK_NoError, there was an error during context creation.
  Object can release its memory using LZ4F_freeCompressionContext();

  </details>

  **C implementation:** [lz4frame.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-785)

  Source: [lz4frame.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-776) · [lz4frame.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-339) · [LMX adapter: archive.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2542)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_5f4bfc960aab214d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:354 (lz4: LZ4F_createCompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-354) · [LMX adapter: archive.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2542)

- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1358)

  -********************************* Advanced compression functions *********************************

  **Call shape [`LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1358):**

  ```lm2
  archive\lz4\LZ4F_createCompressionContext_advanced(input_customMem input_version)
  ```

  **C implementation:** [lz4frame.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-763)

  Source: [lz4frame.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-758) · [lz4frame.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-898) · [LMX adapter: archive.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1349)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_cc52dedfe58be919).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:898 (lz4: LZ4F_createCompressionContext_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-898) · [LMX adapter: archive.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1349)

- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2814)

  **Call shape [`LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2814):**

  ```lm2
  archive\lz4\LZ4F_freeCompressionContext(input_cctx)
  ```

  **C implementation:** [lz4frame.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-796)

  Source: [lz4frame.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-355) · [LMX adapter: archive.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2808)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f5c52f591f5cb304).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:355 (lz4: LZ4F_freeCompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-355) · [LMX adapter: archive.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2808)

- [`archive\compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2440)

  A variant of LZ4_compress_HC_extStateHC().

  **Call shape [`LZ4_compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2440):**

  ```lm2
  archive\lz4\compress_HC_extStateHC_fastReset(input_state input_src input_dst input_srcSize input_dstCapacity input_compressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Using this variant avoids an expensive initialization step. It is only safe
  to call if the state buffer is known to be correctly initialized already
  (see above comment on LZ4_resetStreamHC_fast() for a definition of
  "correctly initialized"). From a high level, the difference is that this
  function initializes the provided state with a call to
  LZ4_resetStreamHC_fast() while LZ4_compress_HC_extStateHC() starts with a
  call to LZ4_initStreamHC().

  state is presumed correctly initialized,
  in which case its size and alignment have already been validate

  </details>

  **C implementation:** [lz4hc.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1600)

  Source: [lz4hc.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1598) · [lz4hc.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-380) · [LMX adapter: archive.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2425)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_45470915828328f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2421)

  A variant of LZ4_compress_fast_extState().

  **Call shape [`LZ4_compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2421):**

  ```lm2
  archive\lz4\compress_fast_extState_fastReset(input_state input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Using this variant avoids an expensive initialization step.
  It is only safe to call if the state buffer is known to be correctly initialized already
  (see above comment on LZ4_resetStream_fast() for a definition of "correctly initialized").
  From a high level, the difference is that
  this function initializes the provided state with a call to something like LZ4_resetStream_fast()
  while LZ4_compress_fast_extState() starts with a call to LZ4_initStream().

  LZ4_compress_fast_extState_fastReset() :
  A variant of LZ4_compress_fast_extState().

  Using this variant avoids an expensive initialization step. It is only safe
  to call if the state buffer is known to be correctly initialized already
  (see comment in lz4.h on LZ4_resetStream_fast() for a definition of
  "correctly initialized").

  </details>

  **C implementation:** [lz4.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1569)

  Source: [lz4.c:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1560) · [lz4.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-618) · [LMX adapter: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2395)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_96bf5921acdc9697).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:628 (lz4: LZ4_compress_fast_extState_fastReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-628) · [LMX adapter: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2395)

- [`archive\Lzma2Enc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4256)

  Z7_DECLARE_HANDLE(CLzma2EncHandle)

  **Call shape [`Lzma2Enc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4256):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_Create(input_alloc input_allocBig)
  ```

  Source: [Lzma2Enc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-42) · [LMX adapter: archive.lm2:4249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4249) · [Lzma2Enc.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-44) · [LMX adapter: archive.lm2:4249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4249)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_756b24afadc650b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3502)

  **Call shape [`Lzma2Enc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3502):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_Destroy(input_p)
  ```

  Source: [Lzma2Enc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-45) · [LMX adapter: archive.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3498)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c0d11dec3f9aa958).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4298)

  Z7_DECLARE_HANDLE(CLzmaEncHandle)

  **Call shape [`LzmaEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4298):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_Create(input_alloc)
  ```

  Source: [LzmaEnc.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-61) · [LMX adapter: archive.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4292) · [LzmaEnc.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-63) · [LMX adapter: archive.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4292)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_94339ddec32d49c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L4663)

  **Call shape [`LzmaEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L4663):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_Destroy(input_p input_alloc input_allocBig)
  ```

  Source: [LzmaEnc.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-64) · [LMX adapter: archive.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4656)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_932e9d642a4e8b86).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4267)

  Z7_DECLARE_HANDLE(CXzEncHandle)

  **Call shape [`XzEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4267):**

  ```lm2
  archive\lzma_sdk\XzEnc_Create(input_alloc input_allocBig)
  ```

  Source: [XzEnc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-47) · [LMX adapter: archive.lm2:4260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4260) · [XzEnc.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-49) · [LMX adapter: archive.lm2:4260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4260)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_e4e67b2a14f85836).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3914)

  **Call shape [`XzEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3914):**

  ```lm2
  archive\lzma_sdk\XzEnc_Destroy(input_p)
  ```

  Source: [XzEnc.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-50) · [LMX adapter: archive.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3910)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_838816b18ad119c8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8906)

  Compatiblity with zlib API. See called functions for documentation

  **Call shape [`deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8906):**

  ```lm2
  archive\miniz\deflateInit(input_pStream input_level)
  ```

  **Implementation in header:** [miniz.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

  Source: [miniz.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-501) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3ee4f2b0d810cc13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:502 (miniz: deflateInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-502) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

- [`archive\deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8953)

  **Call shape [`deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8953):**

  ```lm2
  archive\miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
  ```

  **Implementation in header:** [miniz.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506) · [LMX adapter: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

  Source: [miniz.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506) · [LMX adapter: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_4e91f329c21442f9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:506 (miniz: deflateInit2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-506) · [LMX adapter: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

- [`archive\deflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L13245)

  **Call shape [`deflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L13245):**

  ```lm2
  archive\zlib\deflateInit2_(input_strm input_level input_method input_windowBits input_memLevel input_strategy input_version input_stream_size)
  ```

  **C implementation:** [deflate.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-387)

  Source: [zlib.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1917) · [LMX adapter: archive.lm2:13229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13229)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c302209dfbb81ea5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L13147)

  deflateInit and inflateInit are macros to allow checking the zlib version and the compiler's view of z_stream:

  **Call shape [`deflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L13147):**

  ```lm2
  archive\zlib\deflateInit_(input_strm input_level input_version input_stream_size)
  ```

  **C implementation:** [deflate.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-379)

  Source: [zlib.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1910) · [LMX adapter: archive.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13134) · [zlib.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1913) · [LMX adapter: archive.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_db085480176c5ee7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13626)

  **Call shape [`deflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13626):**

  ```lm2
  archive\zlib\deflateResetKeep(input_arg1)
  ```

  **C implementation:** [deflate.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-644)

  Source: [zlib.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2051) · [LMX adapter: archive.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13621) · [deflate.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-644)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d4317138babdac47).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\heatshrink_encoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L268)

  Allocate a new encoder struct and its buffers. Returns NULL on error.

  **Call shape [`heatshrink_encoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L268):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_alloc(input_window_sz2 input_lookahead_sz2)
  ```

  **C implementation:** [heatshrink_encoder.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-70)

  Source: [heatshrink_encoder.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-81) · [LMX adapter: archive.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-261) · [heatshrink_encoder.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-261)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_fd628a7f774b29bc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:83 (heatshrink: heatshrink_encoder_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-261)

- [`archive\heatshrink_encoder_free`](../../docs/core_catalog/bindings/archive.lm2#L249)

  Free an encoder.

  **Call shape [`heatshrink_encoder_free`](../../docs/core_catalog/bindings/archive.lm2#L249):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_free(input_hse)
  ```

  **C implementation:** [heatshrink_encoder.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-106)

  Source: [heatshrink_encoder.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-86) · [LMX adapter: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-243) · [heatshrink_encoder.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_8d6e64b00066c6c1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:87 (heatshrink: heatshrink_encoder_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-243)

- [`archive\heatshrink_encoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L256)

  Reset an encoder.

  **Call shape [`heatshrink_encoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L256):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_reset(input_hse)
  ```

  **C implementation:** [heatshrink_encoder.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-118)

  Source: [heatshrink_encoder.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-90) · [LMX adapter: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-243) · [heatshrink_encoder.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-91) · [LMX adapter: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_4f059dbaf5fcefb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:91 (heatshrink: heatshrink_encoder_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-91) · [LMX adapter: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-243)

- [`archive\deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10200)

  **Call shape [`deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10200):**

  ```lm2
  archive\miniz\deflateReset(input_pStream)
  ```

  **Implementation in header:** [miniz.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  Source: [miniz.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9d26dff42507450a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:510 (miniz: deflateReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-510) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\mz_deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8915)

  MZ_MEM_ERROR on out of memory.

  **Call shape [`mz_deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8915):**

  ```lm2
  archive\miniz\mz_deflateInit(input_pStream input_level)
  ```

  **C implementation:** [miniz.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-191)

  Source: [miniz.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-366) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896) · [miniz.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-367) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_8b160baf0bceddbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:367 (miniz: mz_deflateInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-367) · [LMX adapter: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8896)

- [`archive\mz_deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8967)

  mem_level must be between [1, 9] (it's checked but ignored by miniz.c)

  **Call shape [`mz_deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8967):**

  ```lm2
  archive\miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
  ```

  **C implementation:** [miniz.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-196)

  Source: [miniz.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-373) · [LMX adapter: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939) · [miniz.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-374) · [LMX adapter: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_09a1b5e3c4e812f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:374 (miniz: mz_deflateInit2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-374) · [LMX adapter: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8939)

- [`archive\mz_deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10229)

  Quickly resets a compressor without having to reallocate anything. Same as calling mz_deflateEnd() followed by mz_deflateInit()/mz_deflateInit2().

  **Call shape [`mz_deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10229):**

  ```lm2
  archive\miniz\mz_deflateReset(input_pStream)
  ```

  **C implementation:** [miniz.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-232)

  Source: [miniz.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-376) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-377) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_98558f4f5728cb97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:377 (miniz: mz_deflateReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-377) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\tdefl_compressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10438)

  structure size and allocation mechanism.

  **Call shape [`tdefl_compressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10438):**

  ```lm2
  archive\miniz\tdefl_compressor_alloc()
  ```

  **C implementation:** [miniz_tdef.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1583)

  Source: [miniz_tdef.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-190) · [LMX adapter: archive.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10432) · [miniz_tdef.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-191) · [LMX adapter: archive.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10432)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3322e95e25579dd6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:191 (miniz: tdefl_compressor_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-191) · [LMX adapter: archive.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10432)

- [`archive\tdefl_compressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10637)

  **Call shape [`tdefl_compressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10637):**

  ```lm2
  archive\miniz\tdefl_compressor_free(input_pComp)
  ```

  **C implementation:** [miniz_tdef.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1588)

  Source: [miniz_tdef.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-192) · [LMX adapter: archive.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10632)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ee4ddda6c61f487b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:192 (miniz: tdefl_compressor_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-192) · [LMX adapter: archive.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10632)

- [`archive\tdefl_init`](../../docs/core_catalog/bindings/archive.lm2#L10016)

  **Call shape [`tdefl_init`](../../docs/core_catalog/bindings/archive.lm2#L10016):**

  ```lm2
  archive\miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **C implementation:** [miniz_tdef.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1340)

  Source: [miniz_tdef.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-168) · [LMX adapter: archive.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10003) · [miniz_tdef.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-169) · [LMX adapter: archive.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10003)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_50d50212ecf3a801).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:169 (miniz: tdefl_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-169) · [LMX adapter: archive.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10003)

- [`archive\zlib\deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13689)

  Sets the destination stream as a complete copy of the source stream.

  **Call shape [`deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13689):**

  ```lm2
  archive\zlib\deflateReset(input_strm)
  ```

  <a id="worked-capi_0199d8daa46d846b"></a>
  **LMX example · `deflateReset`**

  Compare the result of `deflateReset` with a reference value `expected` of the same type.

  ```lm2
  int: observed := archive\zlib\deflateReset(strm), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  This function can be useful when several compression strategies will be
  tried, for example when there are several ways of pre-processing the input
  data with a filter.  The streams that will be discarded should then be freed
  by calling deflateEnd.  Note that deflateCopy duplicates the internal
  compression state which can be quite large, so this strategy is slow and can
  consume lots of memory.

  deflateCopy returns Z_OK if success, Z_MEM_ERROR if there was not
  enough memory, Z_STREAM_ERROR if the source stream state was inconsistent
  (such as zalloc being Z_NULL).  msg is left unchanged in both source and
  destination.  If deflateCopy fails and dest is not Z_NULL, then dest->state
  is set to Z_NULL with dest otherwise unchanged, so that deflateEnd(dest) can
  be called safely, though dest is not a usable stream.

  </details>

  **C implementation:** [deflate.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-718)

  Source: [zlib.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-686) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675) · [zlib.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-704) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0199d8daa46d846b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

### Dictionaries and prepared states

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dstCapacity`, `dst`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `cctx`, `cdict`, `strm` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictBuffer`, `dictSize`, `dictionary`, `dictLength` | Input dictionary and its byte count. `deflateSetDictionary`/`inflateSetDictionary` read `dictionary` and `dictLength`; in `*GetDictionary`, both parameters receive output: current dictionary bytes and their count. |
| `compressionLevel`, `prefsPtr`, `preferencesPtr` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `sequenceProducer`, `sequenceProducerState` | The Zstandard callback produces literal/match sequences; the accompanying parameter supplies its user state. |
| `cdict`, `fParams`, `pledgedSrcSize` | `cdict` is a prepared compression dictionary. `fParams` configures the Zstandard frame; `pledgedSrcSize` supplies the pledged total input byte count. |

- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1749)

  stable since v1.10 Inits streaming dictionary compression, and writes the frame header into dstBuffer. Success is guaranteed when @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (see LZ4F_compressBegin()). is optional : one may provide NULL as argument, note however that it's the only way to insert a @dictID in the frame header. must outlive the compression session.

  **Result:** : number of bytes written into dstBuffer for the header,
  or an error code, which can be tested using LZ4F_isError().

  **Call shape [`LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1749):**

  ```lm2
  archive\lz4\LZ4F_compressBegin_usingCDict(input_cctx input_dstBuffer input_dstCapacity input_cdict input_prefsPtr)
  ```

  **C implementation:** [lz4frame.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-1112)

  Source: [lz4frame.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-731) · [LMX adapter: archive.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1728) · [lz4frame.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-740) · [LMX adapter: archive.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1728)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6e734cddaa8451e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:740 (lz4: LZ4F_compressBegin_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-740) · [LMX adapter: archive.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1728)

- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1723)

  stable since v1.10 Inits dictionary compression streaming, and writes the frame header into dstBuffer. Success is guaranteed when @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (see LZ4F_compressBegin()). is optional : one may provide NULL as argument, however, it's the only way to provide dictID in the frame header. must outlive the compression session.

  **Result:** : number of bytes written into dstBuffer for the header,
  or an error code (which can be tested using LZ4F_isError())
  With independent blocks, each block uses the dictionary, as with a CDict (LZ4F_compressBegin_usingCDict()),
  also with linked blocks when nbWorkers >= 1 (multi-threaded compression).
  Linked blocks with nbWorkers == 0 employ the dictionary as history, preceding the first block.
  The dictionary is digested at each frame start, for its compression level : faster than LZ4F_createCDict(),
  but less thoroughly at fast levels (frames can be slightly larger than with a CDict, or smaller at level 2).
  To compress multiple frames, prefer a CDict.

  **Call shape [`LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1723):**

  ```lm2
  archive\lz4\LZ4F_compressBegin_usingDict(input_cctx input_dstBuffer input_dstCapacity input_dictBuffer input_dictSize input_prefsPtr)
  ```

  **C implementation:** [lz4frame.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-1102)

  Source: [lz4frame.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-656) · [LMX adapter: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1696) · [lz4frame.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-672) · [LMX adapter: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1696)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_bf973f07b73f3eb5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:672 (lz4: LZ4F_compressBegin_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-672) · [LMX adapter: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1696)

- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1661)

  stable since v1.10 Compress an entire srcBuffer into a valid LZ4 frame using a digested Dictionary. must point to a context created by LZ4F_createCompressionContext().

  **Result:** : number of bytes written into dstBuffer.
  or an error code if it fails (can be tested using LZ4F_isError())

  Note: for larger inputs generating multiple independent blocks,
  this entry point uses the dictionary for each block.

  : number of bytes written into dstBuffer,
  or an error code if it fails (can be tested using LZ4F_isError())

  **Call shape [`LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1661):**

  ```lm2
  archive\lz4\LZ4F_compressFrame_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict input_preferencesPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  stable since v1.10 Compress an entire srcBuffer into a valid LZ4 frame using a digested Dictionary. must point to a context created by LZ4F_createCompressionContext(). If @cdict==NULL, compress without a dictionary. Success is guaranteed when @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr). A smaller @dstCapacity is allowed : compression is attempted, and fails with LZ4F_ERROR_dstCapacity_tooSmall if the frame doesn't fit. The LZ4F_preferences_t structure is optional : one may provide NULL as argument, but it's not recommended, as it's the only way to provide @dictID in the frame header.

  LZ4F_compressFrame_usingCDict() :
  Compress srcBuffer using a dictionary, in a single step.
  cdict can be NULL, in which case, no dictionary is used.
  Success is guaranteed when dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
  Otherwise, compression fails with dstCapacity_tooSmall if the frame doesn't fit.
  The LZ4F_preferences_t structure is optional : you may provide NULL as argument,
  however, it's the only way to provide a dictID, so it's not recommended.

  </details>

  **C implementation:** [lz4frame.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-580)

  Source: [lz4frame.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-570) · [lz4frame.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-711) · [LMX adapter: archive.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1633)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_315fd6294166b280).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:725 (lz4: LZ4F_compressFrame_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-725) · [LMX adapter: archive.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1633)

- [`archive\compressBegin_usingCDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bbbbd21d58448763)

  < note: fails if cdict==NULL

  **Call form `ZSTD_compressBegin_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29471](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29471)

  Source: [zstd.h:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3104) · [LMX description: archives_zstd.lmx:120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-120)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bbbbd21d58448763).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3104 (zstd: ZSTD_compressBegin_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3104) · [LMX description: archives_zstd.lmx:120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-120)

- [`archive\compressBegin_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c233b9717fb39d2c)

  compression parameters are already set within cdict. pledgedSrcSize must be correct. If srcSize is not known, use macro ZSTD_CONTENTSIZE_UNKNOWN

  **Call form `ZSTD_compressBegin_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29456](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29456)

  Source: [zstd.h:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3117) · [LMX description: archives_zstd.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c233b9717fb39d2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3117 (zstd: ZSTD_compressBegin_usingCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3117) · [LMX description: archives_zstd.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-121)

- [`archive\compressBegin_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0186d65c5b0142f6)

  **Call form `ZSTD_compressBegin_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28882](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28882)

  Source: [zstd.h:3102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3102) · [LMX description: archives_zstd.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-122)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0186d65c5b0142f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3102 (zstd: ZSTD_compressBegin_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3102) · [LMX description: archives_zstd.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-122)

- [`archive\compress_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L15134)

  Compression using a digested Dictionary. Recommended when same dictionary is used multiple times. Note : compression level is _decided at dictionary creation time_, and frame parameters are hardcoded (dictID=yes, contentSize=yes, checksum=no)

  **Upstream usage excerpt:**

  ```c
   * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
   * and ZSTD_compress2().
   */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
  size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
  CHECK_ZSTD(cSize);

  saveFile_orDie(oname, cBuff, cSize);

  /* success */
  printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_compress_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L15134):**

  ```lm2
  archive\zstd\compress_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict)
  ```

  **C implementation:** [zstd.c:29504](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29504)

  Source: [zstd.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1042) · [LMX adapter: archive.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15116) · [zstd.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1047) · [LMX adapter: archive.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15116)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6769cf30a5489526).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1047 (zstd: ZSTD_compress_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1047) · [LMX adapter: archive.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15116)

- [`archive\compress_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_21ea11cd55880e80)

  **Call form `ZSTD_compress_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29491](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29491)

  Source: [zstd.h:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2079) · [LMX description: archives_zstd.lmx:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-135)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_21ea11cd55880e80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2079 (zstd: ZSTD_compress_usingCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2079) · [LMX description: archives_zstd.lmx:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-135)

- [`archive\compress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15088)

  Compression at an explicit compression level using a Dictionary. A dictionary can be any arbitrary data segment (also called a prefix), or a buffer with specified information (see zdict.h). Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note 2 : When `dict == NULL || dictSize < 8` no dictionary is used.

  **Call shape [`ZSTD_compress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15088):**

  ```lm2
  archive\zstd\compress_usingDict(input_ctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize input_compressionLevel)
  ```

  **C implementation:** [zstd.c:29024](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29024)

  Source: [zstd.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-990) · [LMX adapter: archive.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15065) · [zstd.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-997) · [LMX adapter: archive.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15065)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7a8d2bfc173590cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:997 (zstd: ZSTD_compress_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-997) · [LMX adapter: archive.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15065)

- [`archive\registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L15037)

  Instruct zstd to use a block-level external sequence producer function.

  **Call shape [`ZSTD_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L15037):**

  ```lm2
  archive\zstd\registerSequenceProducer(input_cctx input_sequenceProducerState input_sequenceProducer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequenceProducerState must be initialized by the caller, and the caller is
  responsible for managing its lifetime. This parameter is sticky across
  compressions. It will remain set until the user explicitly resets compression
  parameters.

  Sequence producer registration is considered to be an "advanced parameter",
  part of the "advanced API". This means it will only have an effect on compression
  APIs which respect advanced parameters, such as compress2() and compressStream2().
  Older compression APIs such as compressCCtx(), which predate the introduction of
  "advanced parameters", will ignore any external sequence producer setting.

  The sequence producer can be "cleared" by registering a NULL function pointer. This
  removes all limitations described above in the "LIMITATIONS" section of the API docs.

  The user is strongly encouraged to read the full API documentation (above) before
  calling this function.

  </details>

  **C implementation:** [zstd.c:32077](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32077)

  Source: [zstd.h:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3012) · [LMX adapter: archive.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15027) · [zstd.h:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3032) · [LMX adapter: archive.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15027)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0204a01127fc15e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3032 (zstd: ZSTD_registerSequenceProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3032) · [LMX adapter: archive.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15027)

- [`archive\deflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13284)

  Initializes the compression dictionary from the given byte sequence without producing any compressed output.

  **Call shape [`deflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13284):**

  ```lm2
  archive\zlib\deflateGetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initializes the compression dictionary from the given byte sequence without producing any compressed output. When using the zlib format, this function must be called immediately after deflateInit, deflateInit2 or deflateReset, and before any call of deflate. When doing raw deflate, this function must be called either before any call of deflate, or immediately after the completion of a deflate block, i.e. after all input has been consumed and all output has been delivered when using any of the flush options Z_BLOCK, Z_PARTIAL_FLUSH, Z_SYNC_FLUSH, or Z_FULL_FLUSH. The compressor and decompressor must use exactly the same dictionary (see inflateSetDictionary).

  The dictionary should consist of strings (byte sequences) that are likely
  to be encountered later in the data to be compressed, with the most commonly
  used strings preferably put towards the end of the dictionary.  Using a
  dictionary is most useful when the data to be compressed is short and can be
  predicted with good accuracy; the data can then be compressed better than
  with the default empty dictionary.

  Depending on the size of the compression data structures selected by
  deflateInit or deflateInit2, a part of the dictionary may in effect be
  discarded, for example if the dictionary is larger than the window size
  provided in deflateInit or deflateInit2.  Thus the strings most likely to be
  useful should be put at the end of the dictionary, not at the front.  In
  addition, the current implementation of deflate will use at most the window
  size minus 262 bytes of the provided dictionary.

  Upon return of this function, strm->adler is set to the Adler-32 value
  of the dictionary; the decompressor may later use this value to determine
  which dictionary has been used by the compressor.  (The Adler-32 value
  applies to the whole dictionary even if only a subset of the dictionary is
  actually used by the compressor.) If a raw deflate was requested, then the
  Adler-32 value is not computed and strm->adler is not set.

  deflateSetDictionary returns Z_OK if success, or Z_STREAM_ERROR if a
  parameter is invalid (e.g.  dictionary being Z_NULL) or the stream state is
  inconsistent (for example if deflate has already been called for this stream
  or if not at a block boundary for raw deflate).  deflateSetDictionary does
  not perform any compression: this will be done by deflate().

  </details>

  **C implementation:** [deflate.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-625)

  Source: [zlib.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-621) · [LMX adapter: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13271) · [zlib.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-662) · [LMX adapter: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d8ae9843d9ba0e0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13311)

  ZEXTERN int ZEXPORT deflateInit2(z_streamp strm, int level, int method, int windowBits, int memLevel, int strategy);

  **Call shape [`deflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13311):**

  ```lm2
  archive\zlib\deflateSetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <a id="worked-capi_0c48af9d462f9377"></a>
  **LMX example · `deflateSetDictionary`**

  Compare the result of `deflateSetDictionary` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := archive\zlib\deflateSetDictionary(strm dictionary dictLength)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  This is another version of deflateInit with more compression options.  The
  fields zalloc, zfree and opaque must be initialized before by the caller.

  The method parameter is the compression method.  It must be Z_DEFLATED in
  this version of the library.

  The windowBits parameter is the base two logarithm of the window size
  (the size of the history buffer).  It should be in the range 8..15 for this
  version of the library.  Larger values of this parameter result in better
  compression at the expense of memory usage.  The default value is 15 if
  deflateInit is used instead.

  For the current implementation of deflate(), a windowBits value of 8 (a
  window size of 256 bytes) is not supported.  As a result, a request for 8
  will result in 9 (a 512-byte window).  In that case, providing 8 to
  inflateInit2() will result in an error when the zlib header with 9 is
  checked against the initialization of inflate().  The remedy is to not use 8
  with deflateInit2() with this initialization, or at least in that case use 9
  with inflateInit2().

  windowBits can also be -8..-15 for raw deflate.  In this case, -windowBits
  determines the window size.  deflate() will then generate raw deflate data
  with no zlib header or trailer, and will not compute a check value.

  windowBits can also be greater than 15 for optional gzip encoding.  Add
  16 to windowBits to write a simple gzip header and trailer around the
  compressed data instead of a zlib wrapper.  The gzip header will have no
  file name, no extra data, no comment, no modification time (set to zero), no
  header crc, and the operating system will be set to the appropriate value,
  if the operating system was determined at compile time.  If a gzip stream is
  being written, strm->adler is a CRC-32 instead of an Adler-32.

  For raw deflate or gzip encoding, a request for a 256-byte window is
  rejected as invalid, since only the zlib header provides a means of
  transmitting the window size to the decompressor.

  The memLevel parameter specifies how much memory should be allocated
  for the internal compression state.  memLevel=1 uses minimum memory but is
  slow and reduces compression ratio; memLevel=9 uses maximum memory for
  optimal speed.  The default value is 8.  See zconf.h for total memory usage
  as a function of windowBits and memLevel.

  The strategy parameter is used to tune the compression algorithm. Use the
  value Z_DEFAULT_STRATEGY for normal data, Z_FILTERED for data produced by a
  filter (or predictor), Z_RLE to limit match distances to one (run-length
  encoding), or Z_HUFFMAN_ONLY to force Huffman encoding only (no string
  matching). Filtered data consists mostly of small values with a somewhat
  random distribution, as produced by the PNG filters.

  In this case, the
  compression algorithm is tuned to compress them better. The effect of
  Z_FILTERED is to force more Huffman coding and less string matching than the
  default; it is intermediate between Z_DEFAULT_STRATEGY and Z_HUFFMAN_ONLY. Z_RLE is almost as fast as Z_HUFFMAN_ONLY, but should give better
  compression for PNG image data than Huffman only.

  The degree of string
  matching from most to none is: Z_DEFAULT_STRATEGY, Z_FILTERED, Z_RLE, then
  Z_HUFFMAN_ONLY. The strategy parameter affects the compression ratio but
  never the correctness of the compressed output, even if it is not set
  optimally for the given data. Z_FIXED uses the default string matching, but
  prevents the use of dynamic Huffman codes, allowing for a simpler decoder
  for special applications.

  deflateInit2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_STREAM_ERROR if any parameter is invalid (such as an invalid
  method), or Z_VERSION_ERROR if the zlib library version (zlib_version) is
  incompatible with the version assumed by the caller (ZLIB_VERSION).  msg is
  set to null if there is no error message.  deflateInit2 does not perform any
  compression: this will be done by deflate().

  </details>

  **C implementation:** [deflate.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-558)

  Source: [zlib.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-542) · [LMX adapter: archive.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13299) · [zlib.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-618) · [LMX adapter: archive.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0c48af9d462f9377).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

### Processing successive chunks

| Arguments | Purpose and use |
| --- | --- |
| `srcSize`, `src`, `srcBuffer`, `input`, `in_buf` | Input data and available bytes. Zstandard `input` holds the buffer, size and current `pos`, which the call updates. |
| `dstCapacity`, `dst`, `dstBuffer`, `output`, `out_buf`, `maxDstSize` | Output buffer and its byte capacity. Zstandard updates `output.pos`. In `inflateCopy`/`deflateCopy`, `source` and `dest` instead mean the source stream and the destination for its state copy. |
| `cctx`, `strm`, `hse`, `pStream`, `streamPtr`, `streamHCPtr`, `zcs` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `compressionLevel`, `acceleration`, `prefsPtr`, `params` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `endOp`, `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` and `dstPos` are byte read/write positions, updated by Zstandard. `endOp` selects continuation, flush or completion. In Heatshrink, `input_size` and `output_size` receive consumed and produced byte counts. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` reads up to `size` bytes from `in_buf`; `poll` writes up to `out_buf_size` bytes to `out_buf`. |
| `bits`, `value` | In `*Prime`, `bits` is the number of low bits of `value` to insert into the stream’s bit buffer. |
| `pending`, `head` | `deflatePending` writes pending bytes to `pending` and remaining bits to `bits`. `deflateUsed` writes the number of used bits in the last byte. `head` supplies the gzip header to write. |
| `cOptPtr`, `pledgedSrcSize` | `cOptPtr` configures the LZ4F chunk; `pledgedSrcSize` is the pledged total Zstandard stream size in bytes. |

- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/bindings/archive.lm2#L1815)

  will write the frame header into dstBuffer. Success is guaranteed when dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes. Actual header size is between LZ4F_HEADER_SIZE_MIN and LZ4F_HEADER_SIZE_MAX, depending on preferences, and only this size is required. Arguments are validated first : rejecting them (ex: dstCapacity too small) doesn't modify `cctx`, so that a frame in progress continues. Other failures (ex: allocation) invalidate it (see LZ4F_compressUpdate()). `prefsPtr` is optional : NULL can be provided to set all preferences to default.

  **Result:** : number of bytes written into dstBuffer for the header
  or an error code (which can be tested using LZ4F_isError())

  **Call shape [`LZ4F_compressBegin`](../../docs/core_catalog/bindings/archive.lm2#L1815):**

  ```lm2
  archive\lz4\LZ4F_compressBegin(input_cctx input_dstBuffer input_dstCapacity input_prefsPtr)
  ```

  **C implementation:** [lz4frame.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-1093)

  Source: [lz4frame.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-375) · [LMX adapter: archive.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1796) · [lz4frame.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-386) · [LMX adapter: archive.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2e464b35b2defd0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:386 (lz4: LZ4F_compressBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-386) · [LMX adapter: archive.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1796)

- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/bindings/archive.lm2#L1773)

  To properly finish an LZ4 frame, invoke LZ4F_compressEnd().

  **Result:** : nb of bytes written into dstBuffer,
  or an error code if it fails (which can be tested using LZ4F_isError())
  dstCapacity == 0 is rejected (LZ4F_ERROR_dstCapacity_tooSmall), without modifying the frame.
  Once completed, or after an error, `cctx` is available again for another compression task.

  **Call shape [`LZ4F_compressEnd`](../../docs/core_catalog/bindings/archive.lm2#L1773):**

  ```lm2
  archive\lz4\LZ4F_compressEnd(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To properly finish an LZ4 frame, invoke LZ4F_compressEnd(). It will flush whatever data remained within `cctx` (like LZ4_flush()) and properly finalize the frame, with an endMark and a checksum. Each invocation fills dstBuffer, or completes the frame (v1.11.0+) : while it returns dstCapacity, output may remain : invoke LZ4F_compressEnd() again, with any dstCapacity. In single-threaded mode, a single invocation completes the frame when dstCapacity >= LZ4F_compressBound(0, prefsPtr). Until completion, only LZ4F_compressEnd() can continue the frame (LZ4F_compressBegin() abandons it). `cOptPtr` is optional : NULL can be provided, in which case all options will be set to default.

  LZ4F_compressEnd() :
  When you want to properly finish the compressed frame, just call LZ4F_compressEnd().
  It will flush whatever data remained within compressionContext (like LZ4_flush())
  but also properly finalize the frame, with an endMark and an (optional) checksum.
  The invocation fills @dstBuffer, or completes the frame :
  as long as it returns @dstCapacity, output may remain : invoke LZ4F_compressEnd() again.
  LZ4F_compressOptions_t structure is optional : you can provide NULL as argument.

  </details>

  **C implementation:** [lz4frame.c:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2656)

  Source: [lz4frame.c:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2645) · [lz4frame.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-452) · [LMX adapter: archive.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1754)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_956619cc8a84e6e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:466 (lz4: LZ4F_compressEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-466) · [LMX adapter: archive.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1754)

- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/bindings/archive.lm2#L1691)

  LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary. Success is guaranteed when dstCapacity >= LZ4F_compressBound(srcSize, prefsPtr). A smaller dstCapacity is allowed : compression is attempted, and fails with LZ4F_ERROR_dstCapacity_tooSmall if the output doesn't fit.

  **Result:** : number of bytes written into `dstBuffer` (it can be zero, meaning input data was just buffered).
  or an error code if it fails (which can be tested using LZ4F_isError())

  : the number of bytes written into dstBuffer. It can be zero, meaning input data was just buffered.
  or an error code if it fails (which can be tested using LZ4F_isError())
  After an error, the frame is invalidated, and must be restarted with LZ4F_compressBegin().

  **Call shape [`LZ4F_compressUpdate`](../../docs/core_catalog/bindings/archive.lm2#L1691):**

  ```lm2
  archive\lz4\LZ4F_compressUpdate(input_cctx input_dstBuffer input_dstCapacity input_srcBuffer input_srcSize input_cOptPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary. Success is guaranteed when dstCapacity >= LZ4F_compressBound(srcSize, prefsPtr). A smaller dstCapacity is allowed : compression is attempted, and fails with LZ4F_ERROR_dstCapacity_tooSmall if the output doesn't fit.

  After an error, the frame is invalidated : it can't be continued, and subsequent operations fail, until a new frame is started with LZ4F_compressBegin(). With cOptPtr->uncompressed == 1 (v1.11.0+), src is stored as uncompressed blocks instead. A switch between compressed and uncompressed input first flushes buffered data, as a separate block.

  With linked blocks, in single-threaded mode, blocks compressed after uncompressed input don't reference anything before them (compression ratio can be slightly lower). `cOptPtr` is optional : NULL can be provided, in which case all options are set to default.

  LZ4F_compressUpdate() :
  LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary. When successful, the function always entirely consumes @srcBuffer.
  src data is either buffered or compressed into @dstBuffer. With @compressOptionsPtr->uncompressed == 1, src data is stored as uncompressed blocks instead.

  With linked blocks, blocks compressed next don't reference data preceding them (single-threaded mode),
  or reference the uncompressed data (multi-threaded mode, see LZ4F_compressJob()). A switch between compressed and uncompressed input first flushes buffered data. Success is guaranteed when @dstCapacity >= LZ4F_compressBound(srcSize, preferencesPtr).

  Otherwise, the operation fails with dstCapacity_tooSmall if its output doesn't fit.
  is optional : provide NULL to mean "default".

  </details>

  **C implementation:** [lz4frame.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2538)

  Source: [lz4frame.c:2523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2523) · [lz4frame.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-414) · [LMX adapter: archive.lm2:1666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1666)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_5b4eef8c2c74fc46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:429 (lz4: LZ4F_compressUpdate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-429) · [LMX adapter: archive.lm2:1666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1666)

- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_cdd2c47964ea3cd7)

  deprecated LZ4F_compressUpdate() with option uncompressed.

  **Call form `LZ4F_uncompressedUpdate`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4frame.c:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2554)

  Source: [lz4frame.c:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2551) · [lz4frame.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-841) · [LMX description: systems_lz4.lmx:105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-105)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_cdd2c47964ea3cd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:841 (lz4: LZ4F_uncompressedUpdate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-841) · [LMX description: systems_lz4.lmx:105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-105)

- [`archive\compress_HC_continue`](../../docs/core_catalog/bindings/archive.lm2#L2061)

  **Call shape [`LZ4_compress_HC_continue`](../../docs/core_catalog/bindings/archive.lm2#L2061):**

  ```lm2
  archive\lz4\compress_HC_continue(input_streamHCPtr input_src input_dst input_srcSize input_maxDstSize)
  ```

  **C implementation:** [lz4hc.c:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1836)

  Source: [lz4hc.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-163) · [LMX adapter: archive.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2048)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a4504e2aa87b25fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\compress_fast_continue`](../../docs/core_catalog/bindings/archive.lm2#L2223)

  Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated. If dstCapacity >= LZ4_compressBound(srcSize), compression is guaranteed to succeed, and runs faster.

  **Result:** : size of compressed block
  or 0 if there is an error (typically, cannot fit into 'dst').

  Note 1 : Each invocation to LZ4_compress_fast_continue() generates a new block.
  Each block has precise boundaries.
  Each block must be decompressed separately, calling LZ4_decompress_*() with relevant metadata.
  It's not possible to append blocks together and expect a single invocation of LZ4_decompress_*() to decompress them together.

  Note 2 : The previous 64KB of source data is __assumed__ to remain present, unmodified, at same address in memory !

  Note 3 : When input is structured as a double-buffer, each buffer can have any size, including < 64 KB.
  Make sure that buffers are separated, by at least one byte.
  This construction ensures that each block only depends on previous block.

  Note 4 : If input buffer is a ring-buffer, it can have any size, including < 64 KB.

  Note 5 : After an error, the stream status is undefined (invalid), it can only be reset or freed.

  **Call shape [`LZ4_compress_fast_continue`](../../docs/core_catalog/bindings/archive.lm2#L2223):**

  ```lm2
  archive\lz4\compress_fast_continue(input_streamPtr input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  from this input size (2 KB by default, at most 4 KB),
  copying the tables of an attached dictionary is faster than looking into both tables.
  The copy cost follows the table size.

  </details>

  **C implementation:** [lz4.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1854)

  Source: [lz4.c:1848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1848) · [lz4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-427) · [LMX adapter: archive.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2198)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_cc10d850e9ac99a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:450 (lz4: LZ4_compress_fast_continue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-450) · [LMX adapter: archive.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2198)

- [`archive\compressBegin`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e7c80db3af5ed6a9)

  **Call form `ZSTD_compressBegin`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28887](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28887)

  Source: [zstd.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3100) · [LMX description: archives_zstd.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e7c80db3af5ed6a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3100 (zstd: ZSTD_compressBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3100) · [LMX description: archives_zstd.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-118)

- [`archive\compressBegin_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ed54e9830079d9da)

  < pledgedSrcSize : If srcSize is not known at init time, use ZSTD_CONTENTSIZE_UNKNOWN

  **Call form `ZSTD_compressBegin_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28857](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28857)

  Source: [zstd.h:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3114) · [LMX description: archives_zstd.lmx:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-119)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ed54e9830079d9da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3114 (zstd: ZSTD_compressBegin_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3114) · [LMX description: archives_zstd.lmx:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-119)

- [`archive\compressContinue`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5ce93dc50fcf0be6)

  **Call form `ZSTD_compressContinue`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28395](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28395)

  Source: [zstd.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3107) · [LMX description: archives_zstd.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-126)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5ce93dc50fcf0be6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3107 (zstd: ZSTD_compressContinue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3107) · [LMX description: archives_zstd.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-126)

- [`archive\compressEnd`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f1da51615ff14a8d)

  **Call form `ZSTD_compressEnd`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28986](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28986)

  Source: [zstd.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3109) · [LMX description: archives_zstd.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f1da51615ff14a8d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3109 (zstd: ZSTD_compressEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3109) · [LMX description: archives_zstd.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-127)

- [`archive\compressStream`](../../docs/core_catalog/bindings/archive.lm2#L15325)

  Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue). NOTE: The return value is different. ZSTD_compressStream() returns a hint for the next read size (if non-zero and not an error). ZSTD_compressStream2() returns the minimum nb of bytes left to flush (if non-zero and not an error).

  **Call shape [`ZSTD_compressStream`](../../docs/core_catalog/bindings/archive.lm2#L15325):**

  ```lm2
  archive\zstd\compressStream(input_zcs input_output input_input)
  ```

  **C implementation:** [zstd.c:29893](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29893)

  Source: [zstd.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-893) · [LMX adapter: archive.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15313) · [zstd.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-899) · [LMX adapter: archive.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15313)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3f70e5f5fba5fa85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:899 (zstd: ZSTD_compressStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-899) · [LMX adapter: archive.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15313)

- [`archive\compressStream2`](../../docs/core_catalog/bindings/archive.lm2#L15010)

  Requires v1.4.0+ Behaves about the same as ZSTD_compressStream, with additional control on end directive. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - Compression parameters cannot be changed once compression is started (save a list of exceptions in multi-threading mode) - output->pos must be <= dstCapacity, input->pos must be <= srcSize - output->pos and input->pos will be updated.

  **Upstream usage excerpt:**

  ```c
  do {
      /* Compress into the output buffer and write all of the output to
       * the file so we can reuse the buffer next iteration.
       */
      ZSTD_outBuffer output = { buffOut, buffOutSize, 0 };
      size_t const remaining = ZSTD_compressStream2(cctx, &output , &input, mode);
      CHECK_ZSTD(remaining);
      fwrite_orDie(buffOut, output.pos, fout);
      /* If we're on the last chunk we're finished when zstd returns 0,
       * which means its consumed all the input AND finished the frame.
       * Otherwise, we're finished when we've consumed all the input.
       */
      finished = lastChunk ? (remaining == 0) : (input.pos == input.size);
  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_compressStream2`](../../docs/core_catalog/bindings/archive.lm2#L15010):**

  ```lm2
  archive\zstd\compressStream2(input_cctx input_output input_input input_endOp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Requires v1.4.0+ Behaves about the same as ZSTD_compressStream, with additional control on end directive. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - Compression parameters cannot be changed once compression is started (save a list of exceptions in multi-threading mode) - output->pos must be <= dstCapacity, input->pos must be <= srcSize - output->pos and input->pos will be updated.

  They are guaranteed to remain below their respective limit. - endOp must be a valid directive - When nbWorkers==0 (default), function is blocking : it completes its job before returning to caller. - When nbWorkers>=1, function is non-blocking : it copies a portion of input, distributes jobs to internal worker threads, flush to output whatever is available, and then immediately returns, just indicating that there is some data remaining to be flushed.

  The function nonetheless guarantees forward progress : it will return only after it reads or write at least 1+ byte. - Exception : if the first call requests a ZSTD_e_end directive and provides enough dstCapacity, the function delegates to ZSTD_compress2() which is always blocking. - @return provides a minimum amount of data remaining to be flushed from internal buffers or an error code, which can be tested using ZSTD_isError(). if @return != 0, flush is not fully completed, there is still some data left within internal buffers.

  This is useful for ZSTD_e_flush, since in this case more flushes are necessary to empty all buffers. For ZSTD_e_end, @return == 0 when internal buffers are fully flushed and frame is completed. - after a ZSTD_e_end directive, if internal buffer is not fully flushed (@return != 0), only ZSTD_e_end or ZSTD_e_flush operations are allowed. Before starting a new compression job, or changing compression parameters, it is required to fully flush internal buffers. - note: if an operation ends with an error, it may leave @cctx in an undefined state.

  Therefore, it's UB to invoke ZSTD_compressStream2() of ZSTD_compressStream() on such a state. In order to be re-employed after an error, a state must be reset, which can be done explicitly (ZSTD_CCtx_reset()), or is sometimes implied by methods starting a new compression job (ZSTD_initCStream(), ZSTD_compressCCtx())

  </details>

  **C implementation:** [zstd.c:30039](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30039)

  Source: [zstd.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-826) · [LMX adapter: archive.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14995) · [zstd.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-853) · [LMX adapter: archive.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14995)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9f378ce5eb81d8eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:853 (zstd: ZSTD_compressStream2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-853) · [LMX adapter: archive.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14995)

- [`archive\compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15218)

  Same as ZSTD_compressStream2(), but using only integral types as arguments. This variant might be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

  **Call shape [`ZSTD_compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15218):**

  ```lm2
  archive\zstd\compressStream2_simpleArgs(input_cctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos input_endOp)
  ```

  **C implementation:** [zstd.c:30157](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30157)

  Source: [zstd.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2501) · [LMX adapter: archive.lm2:15197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15197) · [zstd.h:2507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2507) · [LMX adapter: archive.lm2:15197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1324394bcea9a01a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2507 (zstd: ZSTD_compressStream2_simpleArgs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2507) · [LMX adapter: archive.lm2:15197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15197)

- [`archive\deflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13663)

  Returns the sliding dictionary being maintained by deflate. dictLength is set to the number of bytes in the dictionary, and that many bytes are copied to dictionary. dictionary must have enough space, where 32768 bytes is always enough. If deflateGetDictionary() is called with dictionary equal to Z_NULL, then only the dictionary length is returned, and nothing is copied. Similarly, if dictLength is Z_NULL, then it is not set.

  **Call shape [`deflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13663):**

  ```lm2
  archive\zlib\deflateCopy(input_dest input_source)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflateGetDictionary() may return a length less than the window size, even
  when more than the window size in input has been provided. It may return up
  to 258 bytes less in that case, due to how zlib's implementation of deflate
  manages the sliding window and lookahead for matches, where matches can be
  up to 258 bytes long. If the application needs the last window-size bytes of
  input, then that would need to be saved by the application outside of zlib.

  deflateGetDictionary returns Z_OK on success, or Z_STREAM_ERROR if the
  stream state is inconsistent.

  =========================================================================
  Copy the source state to the destination state.
  To simplify the source, this is not supported for 16-bit MSDOS (which
  doesn't have enough memory anyway to duplicate compression states).

  </details>

  **C implementation:** [deflate.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1336)

  Source: [deflate.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1331) · [zlib.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-665) · [LMX adapter: archive.lm2:13653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_e82eb228d2f5d3e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflatePending`](../../docs/core_catalog/bindings/archive.lm2#L13354)

  deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes. It must be called after deflateInit() or deflateInit2(), and after deflateSetHeader() or deflateSetDictionary(), if used. This would be used to allocate an output buffer for deflation in a single pass, and so would be called before deflate().

  **Call shape [`deflatePending`](../../docs/core_catalog/bindings/archive.lm2#L13354):**

  ```lm2
  archive\zlib\deflatePending(input_strm input_pending input_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes. It must be called after deflateInit() or deflateInit2(), and after deflateSetHeader() or deflateSetDictionary(), if used. This would be used to allocate an output buffer for deflation in a single pass, and so would be called before deflate().

  If that first deflate() call is provided the sourceLen input bytes, an output buffer allocated to the size returned by deflateBound(), and the flush value Z_FINISH, then deflate() is guaranteed to return Z_STREAM_END. Note that it is possible for the compressed size to be larger than the value returned by deflateBound() if flush options other than Z_FINISH or Z_NO_FLUSH are used.

  deflateBound_z() is the same, but takes and returns a size_t length.  Note
  that a long is 32 bits on Windows.

  </details>

  **C implementation:** [deflate.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-736)

  Source: [zlib.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-772) · [LMX adapter: archive.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13342) · [zlib.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-788) · [LMX adapter: archive.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_c9b9bfdb872fe6a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L13178)

  deflateUsed() returns in *bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary. The result is in 1..8, or 0 if there has not yet been a flush. This helps determine the location of the last bit of a deflate stream.

  **Call shape [`deflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L13178):**

  ```lm2
  archive\zlib\deflatePrime(input_strm input_bits input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflateUsed returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent.

  </details>

  **C implementation:** [deflate.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-759)

  Source: [zlib.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-808) · [LMX adapter: archive.lm2:13167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13167) · [zlib.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-818) · [LMX adapter: archive.lm2:13167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_5b4cc48e2fc4e58c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateSetHeader`](../../docs/core_catalog/bindings/archive.lm2#L13029)

  deflatePrime() inserts bits in the deflate output stream. The intent is that this function is used to start off the deflate output with the bits leftover from a previous deflate stream when appending to it. As such, this function can only be used for raw deflate, and must be used before the first deflate() call after a deflateInit2() or deflateReset(). bits must be less than or equal to 16, and that many of the least significant bits of value will be inserted in the output.

  **Call shape [`deflateSetHeader`](../../docs/core_catalog/bindings/archive.lm2#L13029):**

  ```lm2
  archive\zlib\deflateSetHeader(input_strm input_head)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflatePrime returns Z_OK if success, Z_BUF_ERROR if there was not enough
  room in the internal buffer to insert the bits, or Z_STREAM_ERROR if the
  source stream state was inconsistent.

  </details>

  **C implementation:** [deflate.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-728)

  Source: [zlib.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-821) · [LMX adapter: archive.lm2:13018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13018) · [zlib.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-835) · [LMX adapter: archive.lm2:13018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13018)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b5680217daa75adf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\deflateUsed`](../../docs/core_catalog/bindings/archive.lm2#L13337)

  deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output. The bytes not provided would be due to the available output space having been consumed. The number of bits of output not provided are between 0 and 7, where they await more bits to join them in order to fill out a full byte. If pending or bits are Z_NULL, then those values are not set.

  **Call shape [`deflateUsed`](../../docs/core_catalog/bindings/archive.lm2#L13337):**

  ```lm2
  archive\zlib\deflateUsed(input_strm input_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deflatePending returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent.  If an int is 16 bits and memLevel is 9, then
  it is possible for the number of pending bytes to not fit in an unsigned. In
  that case Z_BUF_ERROR is returned and *pending is set to the maximum value
  of an unsigned.

  </details>

  **C implementation:** [deflate.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-751)

  Source: [zlib.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-791) · [LMX adapter: archive.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13325) · [zlib.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-806) · [LMX adapter: archive.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_892497a51e2ef979).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L239)

  Notify the encoder that the input stream is finished. If the return value is HSER_FINISH_MORE, there is still more output, so call heatshrink_encoder_poll and repeat.

  **Call shape [`heatshrink_encoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L239):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_finish(input_hse)
  ```

  **C implementation:** [heatshrink_encoder.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-252)

  Source: [heatshrink_encoder.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-104) · [LMX adapter: archive.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-231) · [heatshrink_encoder.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-107) · [LMX adapter: archive.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_b8588be1a24e967b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:107 (heatshrink: heatshrink_encoder_finish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-107) · [LMX adapter: archive.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-231)

- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L180)

  Poll for output from the encoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

  **Call shape [`heatshrink_encoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L180):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_poll(input_hse input_out_buf input_out_buf_size input_output_size)
  ```

  **C implementation:** [heatshrink_encoder.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-190)

  Source: [heatshrink_encoder.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-99) · [LMX adapter: archive.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-166) · [heatshrink_encoder.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-101) · [LMX adapter: archive.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_856c4373ec4ffde1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:101 (heatshrink: heatshrink_encoder_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-101) · [LMX adapter: archive.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-166)

- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L162)

  Sink up to SIZE bytes from IN_BUF into the encoder. INPUT_SIZE is set to the number of bytes actually sunk (in case a buffer was filled.).

  **Call shape [`heatshrink_encoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L162):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_sink(input_hse input_in_buf input_size input_input_size)
  ```

  **C implementation:** [heatshrink_encoder.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-137)

  Source: [heatshrink_encoder.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-93) · [LMX adapter: archive.lm2:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-148) · [heatshrink_encoder.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-96) · [LMX adapter: archive.lm2:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_658a875594e807c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:96 (heatshrink: heatshrink_encoder_sink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-96) · [LMX adapter: archive.lm2:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-148)

  <a id="scenario-more_data_heatshrink_roundtrip"></a>
  **Compress repeated data with heatshrink streams**

  Feed 32 bytes of repeated text to an encoder with a 256-byte window. Finishing input and polling output are separate operations; keep polling until all output is collected.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_heatshrink.lm2"

  HeatshrinkRoundtrip:
      return: int
      run:
          []char: input := "abababababababababababababababab\0"
          [64]uint8_t: compressed restored
          @archive\heatshrink\heatshrink_encoder: encoder := archive\heatshrink_encoder_alloc(8, 4)
          @archive\heatshrink\heatshrink_decoder: decoder := archive\heatshrink_decoder_alloc(64, 8, 4)
          size_t:
              accepted
              produced
              encoded := 0
              decoded := 0
          int: finished := 0
          Standard\assert(encoder != 0 && decoder != 0)
          Standard\assert(archive\heatshrink_encoder_sink(encoder, (cast: (@uint8_t) @input[0]), 32, @accepted) = HeatshrinkNative\HSER_SINK_OK() && accepted = 32)
          while: !finished
              archive\heatshrink\HSE_finish_res: finish := archive\heatshrink_encoder_finish(encoder)
              Standard\assert(finish >= 0)
              archive\heatshrink\HSE_poll_res: poll := HeatshrinkNative\HSER_POLL_MORE()
              while: poll = HeatshrinkNative\HSER_POLL_MORE()
                  Standard\assert(encoded < 64)
                  poll := archive\heatshrink_encoder_poll(encoder, @compressed[encoded], 64 - encoded, @produced)
                  Standard\assert(poll >= 0)
                  encoded := encoded + produced
              finished := finish = HeatshrinkNative\HSER_FINISH_DONE()
          Standard\assert(encoded < 32)
          Standard\assert(archive\heatshrink_decoder_sink(decoder, @compressed[0], encoded, @accepted) = HeatshrinkNative\HSDR_SINK_OK() && accepted = encoded)
          archive\heatshrink\HSD_poll_res: decodePoll := HeatshrinkNative\HSDR_POLL_MORE()
          while: decodePoll = HeatshrinkNative\HSDR_POLL_MORE()
              Standard\assert(decoded < 64)
              decodePoll := archive\heatshrink_decoder_poll(decoder, @restored[decoded], 64 - decoded, @produced)
              Standard\assert(decodePoll >= 0)
              decoded := decoded + produced
          Standard\assert(archive\heatshrink_decoder_finish(decoder) = HeatshrinkNative\HSDR_FINISH_DONE())
          Standard\assert(decoded = 32 && Standard\memcmp(@input[0], @restored[0], 32) = 0)
          archive\heatshrink_decoder_free(decoder)
          archive\heatshrink_encoder_free(encoder)
          Standard\puts("heatshrink: compressed and restored 32 bytes")
          return: 0
  ```

  The compressed representation is shorter than the input and a decoder with matching parameters restores all 32 bytes. Each call checks accepted or produced byte counts and remaining buffer space.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.lm3&lang=en&ref=main#line-1)

- [`archive\deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10195)

  **Call shape [`deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10195):**

  ```lm2
  archive\miniz\deflateEnd(input_pStream)
  ```

  **Implementation in header:** [miniz.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  Source: [miniz.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_39dd0fd99208c9a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:518 (miniz: deflateEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-518) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\mz_deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10222)

  MZ_STREAM_ERROR if the stream is bogus.

  **Call shape [`mz_deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10222):**

  ```lm2
  archive\miniz\mz_deflateEnd(input_pStream)
  ```

  <a id="worked-capi_fd55cfad963f3f8e"></a>
  **LMX example · `mz_deflateEnd`**

  Compare the result of `mz_deflateEnd` with a reference value `expected` of the same type.

  ```lm2
  int: observed := archive\miniz\mz_deflateEnd(pStream), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [miniz.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-299)

  Source: [miniz.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-394) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-395) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fd55cfad963f3f8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:395 (miniz: mz_deflateEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-395) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\zlib\deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13683)

  deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. It may introduce some output latency (reading input without producing any output) except when forced to flush.

  **Call shape [`deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13683):**

  ```lm2
  archive\zlib\deflateEnd(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The detailed semantics are as follows.  deflate performs one or both of the
  following actions:

  - Compress more input starting at next_in and update next_in and avail_in
  accordingly.  If not all input can be processed (because there is not
  enough room in the output buffer), next_in and avail_in are updated and
  processing will resume at this point for the next call of deflate().

  - Generate more output starting at next_out and update next_out and avail_out
  accordingly.  This action is forced if the parameter flush is non zero.
  Forcing flush frequently degrades the compression ratio, so this parameter
  should be set only when necessary.  Some output may be provided even if
  flush is zero.

  Before the call of deflate(), the application should ensure that at least
  one of the actions is possible, by providing more input and/or consuming more
  output, and updating avail_in or avail_out accordingly; avail_out should
  never be zero before the call.  The application can consume the compressed
  output when it wants, for example when the output buffer is full (avail_out
  == 0), or after each call of deflate().  If deflate returns Z_OK and with
  zero avail_out, it must be called again after making room in the output
  buffer because there might be more output pending. See deflatePending(),
  which can be used if desired to determine whether or not there is more output
  in that case.

  Normally the parameter flush is set to Z_NO_FLUSH, which allows deflate to
  decide how much data to accumulate before producing output, in order to
  maximize compression.

  If the parameter flush is set to Z_SYNC_FLUSH, all pending output is
  flushed to the output buffer and the output is aligned on a byte boundary, so
  that the decompressor can get all input data available so far.  (In
  particular avail_in is zero after the call if enough output space has been
  provided before the call.) Flushing may degrade compression for some
  compression algorithms and so it should be used only when necessary.  This
  completes the current deflate block and follows it with an empty stored block
  that is three bits plus filler bits to the next byte, followed by four bytes
  (00 00 ff ff).

  If flush is set to Z_PARTIAL_FLUSH, all pending output is flushed to the
  output buffer, but the output is not aligned to a byte boundary.  All of the
  input data so far will be available to the decompressor, as for Z_SYNC_FLUSH.
  This completes the current deflate block and follows it with an empty fixed
  codes block that is 10 bits long.  This assures that enough bytes are output
  in order for the decompressor to finish the block before the empty fixed
  codes block.

  If flush is set to Z_BLOCK, a deflate block is completed and emitted, as
  for Z_SYNC_FLUSH, but the output is not aligned on a byte boundary, and up to
  seven bits of the current block are held to be written as the next byte after
  the next deflate block is completed.  In this case, the decompressor may not
  be provided enough bits at this point in order to complete decompression of
  the data provided so far to the compressor.  It may need to wait for the next
  block to be emitted.  This is for advanced applications that need to control
  the emission of deflate blocks.

  If flush is set to Z_FULL_FLUSH, all output is flushed as with
  Z_SYNC_FLUSH, and the compression state is reset so that decompression can
  restart from this point if previous compressed data has been damaged or if
  random access is desired.  Using Z_FULL_FLUSH too often can seriously degrade
  compression.

  If deflate returns with avail_out == 0, this function must be called again
  with the same value of the flush parameter and more output space (updated
  avail_out), until the flush is complete (deflate returns with non-zero
  avail_out).  In the case of a Z_FULL_FLUSH or Z_SYNC_FLUSH, make sure that
  avail_out is greater than six when the flush marker begins, in order to avoid
  repeated flush markers upon calling deflate() again when avail_out == 0.

  If the parameter flush is set to Z_FINISH, pending input is processed,
  pending output is flushed and deflate returns with Z_STREAM_END if there was
  enough output space.  If deflate returns with Z_OK or Z_BUF_ERROR, this
  function must be called again with Z_FINISH and more output space (updated
  avail_out) but no more input data, until it returns with Z_STREAM_END or an
  error.  After deflate has returned Z_STREAM_END, the only possible operations
  on the stream are deflateReset or deflateEnd.

  Z_FINISH can be used in the first deflate call after deflateInit if all the
  compression is to be done in a single step.  In order to complete in one
  call, avail_out must be at least the value returned by deflateBound (see
  below).  Then deflate is guaranteed to return Z_STREAM_END.  If not enough
  output space is provided, deflate will not return Z_STREAM_END, and it must
  be called again as described above.

  deflate() sets strm->adler to the Adler-32 checksum of all input read
  so far (that is, total_in bytes).  If a gzip stream is being generated, then
  strm->adler will be the CRC-32 checksum of the input read so far.  (See
  deflateInit2 below.)

  deflate() may update strm->data_type if it can make a good guess about
  the input data type (Z_BINARY or Z_TEXT).  If in doubt, the data is
  considered binary.  This field is only for information purposes and does not
  affect the compression algorithm in any manner.

  deflate() returns Z_OK if some progress has been made (more input
  processed or more output produced), Z_STREAM_END if all input has been
  consumed and all output has been produced (only when flush is set to
  Z_FINISH), Z_STREAM_ERROR if the stream state was inconsistent (for example
  if next_in or next_out was Z_NULL or the state was inadvertently written over
  by the application), or Z_BUF_ERROR if no progress is possible (for example
  avail_in or avail_out was zero).  Note that Z_BUF_ERROR is not fatal, and
  deflate() can be called again with more input and more output space to
  continue compressing.

  </details>

  **C implementation:** [deflate.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1312)

  Source: [zlib.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-255) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675) · [zlib.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-367) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1ffcad38347ab4e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

### Processing a complete block

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `source`, `pSource`, `sourceLen`, `inStream`, `srcLen`, `pSrc_buf` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dest`, `dstCapacity`, `destLen`, `pDest`, `outStream`, `dstBuffer`, `maxDstSize` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `cctx`, `p`, `pStream`, `strm` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictSize`, `dict` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `level`, `compressionLevel`, `acceleration`, `props`, `propsSize`, `preferencesPtr`, `params` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `destLen`, `pDest_len`, `pSource_len`, `pIn_buf_size`, `pOut_buf_size`, `flush` | A destination-length pointer supplies capacity and then receives bytes written. In `uncompress2`, the source-length pointer also receives consumed bytes. `tdefl_compress` updates both buffer counts; `flush` controls output flushing and stream completion. |
| `progress`, `alloc`, `allocBig`, `pPut_buf_func`, `pPut_buf_user` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `inSeqs`, `inSeqsSize`, `nbSequences`, `outSeqs`, `outSeqsCapacity` | Zstandard sequences: `inSeqs` is input, `outSeqs` is output when generating sequences; their sizes count `ZSTD_Sequence` elements. |
| `literals`, `litSize`, `litBufCapacity`, `decompressedSize` | `compressSequencesAndLiterals` reads prepared literals: `litSize` is their length, `litBufCapacity` includes at least 8 spare bytes, and `decompressedSize` is the total original size. |
| `outProps`, `outPropsSize`, `propsEncoded`, `propsSize` | LZMA property bytes are written to `outProps` or `propsEncoded`; the corresponding size pointer supplies capacity and receives the written length. |
| `data`, `size`, `pc`, `state` | `z7_BranchConv*` filters transform instructions in `data` in place: `size` is bytes and `pc` the starting address. The X86 variant carries state between chunks in `state`. |
| `writeEndMark`, `filterMode`, `lc`, `lp`, `pb`, `fb`, `numThreads` | LZMA settings: end marker, x86 filter, literal/position context bits, fast-match search length and thread count. |

- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/bindings/archive.lm2#L2537)

  Compress srcBuffer content into an LZ4-compressed frame. It's a one shot operation, all input content is consumed, and all output is generated.

  **Result:** : number of bytes written into dstBuffer.
  or an error code if it fails (can be tested using LZ4F_isError())

  **Call shape [`LZ4F_compressFrame`](../../docs/core_catalog/bindings/archive.lm2#L2537):**

  ```lm2
  archive\lz4\LZ4F_compressFrame(input_dstBuffer input_dstCapacity input_srcBuffer input_srcSize input_preferencesPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note : it's a stateless operation (no LZ4F_cctx state needed).
  In order to reduce load on the allocator, LZ4F_compressFrame(), by default,
  uses the stack to allocate space for the compression state and some table.
  If this usage of the stack is too much for your application,
  consider compiling `lz4frame.c` with compile-time macro LZ4F_HEAPMODE set to 1 instead.
  All state allocations will use the Heap.
  It also means each invocation of LZ4F_compressFrame() will trigger several internal alloc/free invocations.
  Multi-threaded compression (preferencesPtr->nbWorkers >= 1) also allocates worker threads, states and job buffers.

  Success is guaranteed when @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
  A smaller @dstCapacity is allowed : compression is attempted,
  and fails with LZ4F_ERROR_dstCapacity_tooSmall if the frame doesn't fit.
  is optional : one can provide NULL, in which case all preferences are set to default.

  LZ4F_compressFrame() :
  Compress an entire srcBuffer into a valid LZ4 frame, in a single step.
  Success is guaranteed when dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
  Otherwise, compression fails with dstCapacity_tooSmall if the frame doesn't fit.
  The LZ4F_preferences_t structure is optional : you can provide NULL as argument. All preferences will be set to default.

  </details>

  **C implementation:** [lz4frame.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-649)

  Source: [lz4frame.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-641) · [lz4frame.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-264) · [LMX adapter: archive.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2519)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4c9e983d4377eba2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:284 (lz4: LZ4F_compressFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-284) · [LMX adapter: archive.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2519)

- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/archive.lm2#L2702)

  **Result:** maximum allowed compression level (currently: 12)

  **Call shape [`LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/archive.lm2#L2702):**

  ```lm2
  archive\lz4\LZ4F_compressionLevel_max()
  ```

  <a id="worked-capi_519ff7bfd8138dc3"></a>
  **LMX example · `LZ4F_compressionLevel_max`**

  Compare the result of `LZ4F_compressionLevel_max` with a reference value `expected` of the same type.

  ```lm2
  int: observed := archive\lz4\LZ4F_compressionLevel_max(), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [lz4frame.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-409)

  Source: [lz4frame.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-297) · [LMX adapter: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2696) · [lz4frame.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-300) · [LMX adapter: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2696)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_519ff7bfd8138dc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:300 (lz4: LZ4F_compressionLevel_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-300) · [LMX adapter: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2696)

- [`archive\compress_HC`](../../docs/core_catalog/bindings/archive.lm2#L1481)

  Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated.

  **Result:** : the number of bytes written into 'dst'
  or 0 if compression fails.

  **Call shape [`LZ4_compress_HC`](../../docs/core_catalog/bindings/archive.lm2#L1481):**

  ```lm2
  archive\lz4\compress_HC(input_src input_dst input_srcSize input_dstCapacity input_compressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated. Compression is guaranteed to succeed if `dstCapacity >= LZ4_compressBound(srcSize)` (see "lz4.h") Max supported `srcSize` value is LZ4_MAX_INPUT_SIZE (see "lz4.h") `compressionLevel` : any value between 1 and LZ4HC_CLEVEL_MAX will work. Levels 1 and 2 are identical : the fastest HC mode (since v1.10.0). Levels 3 to 9 trade speed for ratio (LZ4HC_CLEVEL_DEFAULT is 9). Levels from LZ4HC_CLEVEL_OPT_MIN (10) use the optimal parser, the slowest. Values < 1 select LZ4HC_CLEVEL_DEFAULT. Values > LZ4HC_CLEVEL_MAX behave the same as LZ4HC_CLEVEL_MAX.

  </details>

  **C implementation:** [lz4hc.c:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1619)

  Source: [lz4hc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-55) · [LMX adapter: archive.lm2:1466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1466) · [lz4hc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-69) · [LMX adapter: archive.lm2:1466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1466)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_5cf766a8517df0ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

  <a id="scenario-lz4-high-compression"></a>
  **Choose a deeper LZ4 match search**

  Create 4096 bytes with period 37 and compress them with ordinary LZ4 and the HC mode, which spends more time looking for matches.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  Lz4HighCompression:
      return: int
      run:
          [4096]char: input
          [4200]char: fast dense
          [4096]char: restored
          int: i := 0
          while: i < 4096
              input[i] := i % 37
              i += 1
          int:
              fastSize := archive\compress_default(@input[0] @fast[0] 4096 4200)
              denseSize := archive\compress_HC(@input[0] @dense[0] 4096 4200 12)
          if: fastSize <= 0 || denseSize <= 0 || denseSize > fastSize
              return: 1
          if: archive\decompress_safe(@dense[0] @restored[0] denseSize 4096) != 4096
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] 4096) != 0
              return: 1
          if: archive\decompress_safe(@fast[0] @restored[0] fastSize 4096) != 4096
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] 4096) != 0
              return: 1
          Standard\puts("lz4-high-compression: ok")
          return: 0
  ```

  Both representations use the ordinary LZ4 decoder and recover the same bytes. For this input, HC is no larger than the ordinary result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-high-compression.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-high-compression.lm3&lang=en&ref=main#line-1)

- [`archive\compress_HC_extStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2391)

  **Call shape [`LZ4_compress_HC_extStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2391):**

  ```lm2
  archive\lz4\compress_HC_extStateHC(input_stateHC input_src input_dst input_srcSize input_maxDstSize input_compressionLevel)
  ```

  **C implementation:** [lz4hc.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1612)

  Source: [lz4hc.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-83) · [LMX adapter: archive.lm2:2377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2377)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c15dbbceb7724a9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\compress_default`](../../docs/core_catalog/bindings/archive.lm2#L1419)

  Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'. Compression is guaranteed to succeed if 'dstCapacity' >= LZ4_compressBound(srcSize). It also runs faster, so it's a recommended setting. If the function cannot compress 'src' into a more limited 'dst' budget, compression stops *immediately*, and the function result is zero. In which case, 'dst' content is undefined (invalid).

  **Result:** : the number of bytes written into buffer 'dst' (necessarily <= dstCapacity)
  or 0 if compression fails
  Note : This function is protected against buffer overflow scenarios (never writes outside 'dst' buffer, nor read outside 'source' buffer).

  **Call shape [`LZ4_compress_default`](../../docs/core_catalog/bindings/archive.lm2#L1419):**

  ```lm2
  archive\lz4\compress_default(input_src input_dst input_srcSize input_dstCapacity)
  ```

  **C implementation:** [lz4.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1602)

  Source: [lz4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-181) · [LMX adapter: archive.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1402) · [lz4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-195) · [LMX adapter: archive.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1402)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_0ca034a42c30754a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:195 (lz4: LZ4_compress_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-195) · [LMX adapter: archive.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1402)

  <a id="scenario-lz4-block-roundtrip"></a>
  **Transfer an LZ4 block with its length**

  Compress 48 repetitive bytes. Give the receiver both the compressed block length and the capacity of a separate output buffer.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  Lz4BlockRoundtrip:
      return: int
      run:
          []char: input := "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
          [80]char: compressed
          [48]char: restored
          [8]char: tooSmall
          if: archive\compressBound(48) > 80
              return: 1
          int: count := archive\compress_default(@input[0] @compressed[0] 48 80)
          if: count <= 0
              return: 1
          int: decoded := archive\decompress_safe(@compressed[0] @restored[0] count 48)
          if: decoded != 48 || Standard\memcmp(@input[0] @restored[0] 48) != 0
              return: 1
          if: archive\decompress_safe(@compressed[0] @tooSmall[0] count 8) >= 0
              return: 1
          Standard\puts("lz4-block-roundtrip: ok")
          return: 0
  ```

  Decompression returns 48 and restores every input byte. A second attempt with insufficient output capacity is rejected.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-block-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-block-roundtrip.lm3&lang=en&ref=main#line-1)

- [`archive\compress_fast`](../../docs/core_catalog/bindings/archive.lm2#L1462)

  Same as LZ4_compress_default(), but allows selection of "acceleration" factor. The larger the acceleration value, the faster the algorithm, but also the lesser the compression. It's a trade-off. It can be fine tuned, with each successive value providing roughly +~3% to speed. An acceleration value of "1" is the same as regular LZ4_compress_default() Values <= 0 will be replaced by LZ4_ACCELERATION_DEFAULT (currently == 1, see LZ4_STATIC_LINKING_ONLY section). Values > LZ4_ACCELERATION_MAX will be replaced by LZ4_ACCELERATION_MAX (currently == 65537, see LZ4_STATIC_LINKING_ONLY section).

  **Call shape [`LZ4_compress_fast`](../../docs/core_catalog/bindings/archive.lm2#L1462):**

  ```lm2
  archive\lz4\compress_fast(input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  **C implementation:** [lz4.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1583)

  Source: [lz4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-235) · [LMX adapter: archive.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1447) · [lz4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-243) · [LMX adapter: archive.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1447)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b1e0a8d65957c079).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:243 (lz4: LZ4_compress_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-243) · [LMX adapter: archive.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1447)

- [`archive\compress_fast_extState`](../../docs/core_catalog/bindings/archive.lm2#L2409)

  **Call shape [`LZ4_compress_fast_extState`](../../docs/core_catalog/bindings/archive.lm2#L2409):**

  ```lm2
  archive\lz4\compress_fast_extState(input_state input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  **C implementation:** [lz4.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1552)

  Source: [lz4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-253) · [LMX adapter: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2395)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_88d9eb840c3b84e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:253 (lz4: LZ4_compress_fast_extState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-253) · [LMX adapter: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2395)

- [`archive\setCompressionLevel`](../../docs/core_catalog/bindings/archive.lm2#L2100)

  v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4_compress_HC_continue*() for dynamic adaptation.

  **Call shape [`LZ4_setCompressionLevel`](../../docs/core_catalog/bindings/archive.lm2#L2100):**

  ```lm2
  archive\lz4\setCompressionLevel(input_LZ4_streamHCPtr input_compressionLevel)
  ```

  **C implementation:** [lz4hc.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1717)

  Source: [lz4hc.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-333) · [LMX adapter: archive.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2091) · [lz4hc.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-338) · [LMX adapter: archive.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2091)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b22312df03c82294).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archive.lm2#L4608)

  **Call shape [`Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archive.lm2#L4608):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_Encode2(input_p input_outStream input_outBuf input_outBufSize input_inStream input_inData input_inDataSize input_progress)
  ```

  Source: [Lzma2Enc.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=en#line-49) · [LMX adapter: archive.lm2:4589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4589)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbff482c048867b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5364)

  **Call shape [`Lzma86_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5364):**

  ```lm2
  archive\lzma_sdk\Lzma86_Encode(input_dest input_destLen input_src input_srcLen input_level input_dictSize input_filterMode)
  ```

  Source: [Lzma86.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-71) · [LMX adapter: archive.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5347)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_85de16af4b40dca2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaCompress`](../../docs/core_catalog/bindings/archive.lm2#L6767)

  LzmaCompress ------------

  **Result:** SZ_OK               - OK
  SZ_ERROR_MEM        - Memory allocation error
  SZ_ERROR_PARAM      - Incorrect paramater
  SZ_ERROR_OUTPUT_EOF - output buffer overflow
  SZ_ERROR_THREAD     - errors in multithreading functions (only for Mt version)

  **Call shape [`LzmaCompress`](../../docs/core_catalog/bindings/archive.lm2#L6767):**

  ```lm2
  archive\lzma_sdk\LzmaCompress(input_dest input_destLen input_src input_srcLen input_outProps input_outPropsSize input_level input_dictSize input_lc input_lp input_pb input_fb input_numThreads)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  outPropsSize -
  In:  the pointer to the size of outProps buffer; *outPropsSize = LZMA_PROPS_SIZE = 5.
  Out: the pointer to the size of written properties in outProps buffer; *outPropsSize = LZMA_PROPS_SIZE = 5.

  LZMA Encoder will use defult values for any parameter, if it is
  -1  for any from: level, loc, lp, pb, fb, numThreads
  0  for dictSize

  level - compression level: 0 <= level <= 9;

  level dictSize algo  fb
  0:    64 KB   0    32
  1:   256 KB   0    32
  2:     1 MB   0    32
  3:     4 MB   0    32
  4:    16 MB   0    32
  5:    16 MB   1    32
  6:    32 MB   1    32
  7:    32 MB   1    64
  8:    64 MB   1    64
  9:    64 MB   1    64

  The default value for "level" is 5.

  algo = 0 means fast method
  algo = 1 means normal method

  dictSize - The dictionary size in bytes. The maximum value is
  128 MB = (1 << 27) bytes for 32-bit version
  1 GB = (1 << 30) bytes for 64-bit version
  The default value is 16 MB = (1 << 24) bytes.
  It's recommended to use the dictionary that is larger than 4 KB and
  that can be calculated as (1 << N) or (3 << N) sizes.

  lc - The number of literal context bits (high bits of previous literal).
  It can be in the range from 0 to 8. The default value is 3.
  Sometimes lc=4 gives the gain for big files.

  lp - The number of literal pos bits (low bits of current position for literals).
  It can be in the range from 0 to 4. The default value is 0.
  The lp switch is intended for periodical data when the period is equal to 2^lp.
  For example, for 32-bit (4 bytes) periodical data you can use lp=2. Often it's
  better to set lc=0, if you change lp switch.

  pb - The number of pos bits (low bits of current position).
  It can be in the range from 0 to 4. The default value is 2.
  The pb switch is intended for periodical data when the period is equal 2^pb.

  fb - Word size (the number of fast bytes).
  It can be in the range from 5 to 273. The default value is 32.
  Usually, a big number gives a little bit better compression ratio and
  slower compression process.

  numThreads - The number of thereads. 1 or 2. The default value is 2.
  Fast mode (algo = 0) can use only 1 thread.

  In:
  dest     - output data buffer
  destLen  - output data buffer size
  src      - input data
  srcLen   - input data size
  Out:
  destLen  - processed output size

  </details>

  Source: [LzmaLib.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-28) · [LMX adapter: archive.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6728) · [LzmaLib.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-103) · [LMX adapter: archive.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6728)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_dbb5fe3d0f1a2708).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4651)

  **Call shape [`LzmaEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4651):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_Encode(input_p input_outStream input_inStream input_progress input_alloc input_allocBig)
  ```

  Source: [LzmaEnc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-71) · [LMX adapter: archive.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4637)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3c868520d8d317e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archive.lm2#L4713)

  **Call shape [`LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archive.lm2#L4713):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_MemEncode(input_p input_dest input_destLen input_src input_srcLen input_writeEndMark input_progress input_alloc input_allocBig)
  ```

  Source: [LzmaEnc.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-73) · [LMX adapter: archive.lm2:4693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4693)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_20ac83f2ab6dd867).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncode`](../../docs/core_catalog/bindings/archive.lm2#L5260)

  **Call shape [`LzmaEncode`](../../docs/core_catalog/bindings/archive.lm2#L5260):**

  ```lm2
  archive\lzma_sdk\LzmaEncode(input_dest input_destLen input_src input_srcLen input_props input_propsEncoded input_propsSize input_writeEndMark input_progress input_alloc input_allocBig)
  ```

  Source: [LzmaEnc.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-79) · [LMX adapter: archive.lm2:5235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5235) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=en#line-39) · [LMX adapter: archive.lm2:5235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5235)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_93b2bea978caf310).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4771)

  **Call shape [`XzEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4771):**

  ```lm2
  archive\lzma_sdk\XzEnc_Encode(input_p input_outStream input_inStream input_progress)
  ```

  Source: [XzEnc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-53) · [LMX adapter: archive.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4760)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_180a177dbb38e2f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4900)

  **Call shape [`Xz_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4900):**

  ```lm2
  archive\lzma_sdk\Xz_Encode(input_outStream input_inStream input_props input_progress)
  ```

  Source: [XzEnc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-55) · [LMX adapter: archive.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4888) · [XzEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-41) · [LMX adapter: archive.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4888)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_31b9667a45821fde).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archive.lm2#L4220)

  **Call shape [`Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archive.lm2#L4220):**

  ```lm2
  archive\lzma_sdk\Xz_EncodeEmpty(input_outStream)
  ```

  Source: [XzEnc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=en#line-58) · [LMX adapter: archive.lm2:4215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4215)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c69014159b831da0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zstd\compress`](../../docs/core_catalog/bindings/archive.lm2#L16037)

  Compresses `src` content as a single zstd compressed frame into already allocated `dst`. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data.

  **Result:** : compressed size written into `dst` (<= `dstCapacity),
  or an error code if it fails (which can be tested using ZSTD_isError()).

  **Upstream usage excerpt:**

  ```c

  /* Compress.
   * If you are doing many compressions, you may want to reuse the context.
   * See the multiple_simple_compression.c example.
   */
  size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
  CHECK_ZSTD(cSize);

  saveFile_orDie(oname, cBuff, cSize);

  /* success */
  printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_compress`](../../docs/core_catalog/bindings/archive.lm2#L16037):**

  ```lm2
  archive\zstd\compress(input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
  ```

  **C implementation:** [zstd.c:29049](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29049)

  Source: [zstd.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-154) · [LMX adapter: archive.lm2:16019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16019) · [zstd.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-160) · [LMX adapter: archive.lm2:16019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16019)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_401975d9a2ff1e21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:160 (zstd: ZSTD_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-160) · [LMX adapter: archive.lm2:16019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16019)

- [`archive\zstd\compress2`](../../docs/core_catalog/bindings/archive.lm2#L15060)

  Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter).

  **Result:** : compressed size written into `dst` (<= `dstCapacity),
  or an error code if it fails (which can be tested using ZSTD_isError()).

  **Call shape [`ZSTD_compress2`](../../docs/core_catalog/bindings/archive.lm2#L15060):**

  ```lm2
  archive\zstd\compress2(input_cctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter). ZSTD_compress2() always starts a new frame. Should cctx hold data from a previously unfinished frame, everything about it is forgotten. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - The function is always blocking, returns when compression is completed. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data, though it is possible it fails for other reasons.

  </details>

  **C implementation:** [zstd.c:30179](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30179)

  Source: [zstd.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-637) · [LMX adapter: archive.lm2:15042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15042) · [zstd.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-649) · [LMX adapter: archive.lm2:15042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3168cdfe9fad46f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:649 (zstd: ZSTD_compress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-649) · [LMX adapter: archive.lm2:15042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15042)

- [`archive\compressBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fa9b04f6f2324929)

  **Call form `ZSTD_compressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28426](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28426)

  Source: [zstd.h:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3285) · [LMX description: archives_zstd.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-123)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fa9b04f6f2324929).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3285 (zstd: ZSTD_compressBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3285) · [LMX description: archives_zstd.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-123)

- [`archive\compressCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15111)

  Same as ZSTD_compress(), using an explicit ZSTD_CCtx. Important : in order to mirror `ZSTD_compress()` behavior, this function compresses at the requested compression level, __ignoring any other advanced parameter__ . If any advanced parameter was set using the advanced API, they will all be reset. Only @compressionLevel remains.

  **Call shape [`ZSTD_compressCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15111):**

  ```lm2
  archive\zstd\compressCCtx(input_cctx input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
  ```

  **C implementation:** [zstd.c:29039](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29039)

  Source: [zstd.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-306) · [LMX adapter: archive.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15093) · [zstd.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-314) · [LMX adapter: archive.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15093)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4d2b4f8b1c29abc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:314 (zstd: ZSTD_compressCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-314) · [LMX adapter: archive.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15093)

  <a id="scenario-zstd-reuse-context"></a>
  **Reuse one context for different messages**

  Create one compression context and process two messages of different lengths, changing the compression level for the second.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  ZstdReuseContext:
      return: int
      run:
          []char:
              first := "first packet"
              second := "second packet: longer and independent"
          @archive\zstd\ZSTD_CCtx: context := archive\createCCtx()
          if: context = 0
              return: 1
          [128]uchar: packed
          [64]uchar: restored
          int:
              failed := 0
              i := 0
          while: i < 2
              @char: message := @first[0]
              size_t: messageSize := length(first)
              if: i = 1
                  message := @second[0]
                  messageSize := length(second)
              size_t: count := archive\compressCCtx(context @packed[0] 128 message messageSize (1 + i * 4))
              if: archive\isError(count) != 0
                  failed := 1
                  break
              size_t: decoded := archive\decompress(@restored[0] 64 @packed[0] count)
              if: archive\isError(decoded) != 0 || decoded != messageSize
                  failed := 1
                  break
              if: Standard\memcmp(@restored[0] message messageSize) != 0
                  failed := 1
                  break
              i += 1
          if: archive\isError(archive\freeCCtx(context)) != 0 || failed != 0
              return: 1
          Standard\puts("zstd-reuse-context: ok")
          return: 0
  ```

  Each resulting frame can be decoded independently. The context is released after both operations; the output buffers remain caller-owned.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.lm3&lang=en&ref=main#line-1)

- [`archive\compressSequences`](../../docs/core_catalog/bindings/archive.lm2#L15192)

  Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. contains the entire input (not just the literals). If @srcSize > sum(sequence.length), the remaining bytes are considered all literals If a dictionary is included, then the cctx should reference the dict (see: ZSTD_CCtx_refCDict(), ZSTD_CCtx_loadDictionary(), etc.). The entire source is compressed into a single frame.

  **Result:** : final compressed size, or a ZSTD error code.

  **Call shape [`ZSTD_compressSequences`](../../docs/core_catalog/bindings/archive.lm2#L15192):**

  ```lm2
  archive\zstd\compressSequences(input_cctx input_dst input_dstCapacity input_inSeqs input_inSeqsSize input_src input_srcSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The compression behavior changes based on cctx params. In particular:
  If ZSTD_c_blockDelimiters == ZSTD_sf_noBlockDelimiters, the array of ZSTD_Sequence is expected to contain
  no block delimiters (defined in ZSTD_Sequence). Block boundaries are roughly determined based on
  the block size derived from the cctx, and sequences may be split. This is the default setting.

  If ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, the array of ZSTD_Sequence is expected to contain
  valid block delimiters (defined in ZSTD_Sequence). Behavior is undefined if no block delimiters are provided.

  When ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, it's possible to decide generating repcodes
  using the advanced parameter ZSTD_c_repcodeResolution. Repcodes will improve compression ratio, though the benefit
  can vary greatly depending on Sequences. On the other hand, repcode resolution is an expensive operation.
  By default, it's disabled at low (<10) compression levels, and enabled above the threshold (>=10).
  ZSTD_c_repcodeResolution makes it possible to directly manage this processing in either direction.

  If ZSTD_c_validateSequences == 0, this function blindly accepts the Sequences provided. Invalid Sequences cause undefined
  behavior. If ZSTD_c_validateSequences == 1, then the function will detect invalid Sequences (see doc/zstd_compression_format.md for
  specifics regarding offset/matchlength requirements) and then bail out and return an error.

  In addition to the two adjustable experimental params, there are other important cctx params.
  - ZSTD_c_minMatch MUST be set as less than or equal to the smallest match generated by the match finder. It has a minimum value of ZSTD_MINMATCH_MIN.
  - ZSTD_c_compressionLevel accordingly adjusts the strength of the entropy coder, as it would in typical compression.
  - ZSTD_c_windowLog affects offset validation: this function will return an error at higher debug levels if a provided offset
  is larger than what the spec allows for a given window log and dictionary (if present). See: doc/zstd_compression_format.md

  Note: Repcodes are, as of now, always re-calculated within this function, ZSTD_Sequence.rep is effectively unused.
  Dev

  Note: Once ability to ingest repcodes become available, the explicit block delims mode must respect those repcodes exactly,
  and cannot emit an RLE block that disagrees with the repcode history.

  </details>

  **C implementation:** [zstd.c:30679](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30679)

  Source: [zstd.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1712) · [LMX adapter: archive.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15169) · [zstd.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1749) · [LMX adapter: archive.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15169)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6f432648a70fbf44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1749 (zstd: ZSTD_compressSequences)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1749) · [LMX adapter: archive.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15169)

- [`archive\compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archive.lm2#L15164)

  This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer. This can be useful if the process generating the sequences also happens to generate the buffer of literals, thus skipping an extraction + caching stage.

  **Result:** : final compressed size, or a ZSTD error code.

  **Call shape [`ZSTD_compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archive.lm2#L15164):**

  ```lm2
  archive\zstd\compressSequencesAndLiterals(input_cctx input_dst input_dstCapacity input_inSeqs input_nbSequences input_literals input_litSize input_litBufCapacity input_decompressedSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer. This can be useful if the process generating the sequences also happens to generate the buffer of literals, thus skipping an extraction + caching stage.

  It's a speed optimization, useful when the right conditions are met, but it also features the following limitations: - Only supports explicit delimiter mode - Currently does not support Sequences validation (so input Sequences are trusted) - Not compatible with frame checksum, which must be disabled - If any block is incompressible, will fail and return an error - @litSize must be == sum of all @.litLength fields in @inSeqs.

  Any discrepancy will generate an error. - @litBufCapacity is the size of the underlying buffer into which literals are written, starting at address @literals. must be at least 8 bytes larger than @litSize. - @decompressedSize must be correct, and correspond to the sum of all Sequences. Any discrepancy will generate an error. - Each block must regenerate at most ZSTD_BLOCKSIZE_MAX bytes, or less with a smaller window or ZSTD_c_maxBlockSize. A larger block will generate an error.

  </details>

  **C implementation:** [zstd.c:31706](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31706)

  Source: [zstd.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1755) · [LMX adapter: archive.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15139) · [zstd.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1776) · [LMX adapter: archive.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15139)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_35a5ef2b5d261329).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1776 (zstd: ZSTD_compressSequencesAndLiterals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1776) · [LMX adapter: archive.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15139)

- [`archive\compress_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c95e85baefd4e85b)

  **Call form `ZSTD_compress_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28993](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28993)

  Source: [zstd.h:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2067) · [LMX description: archives_zstd.lmx:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c95e85baefd4e85b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2067 (zstd: ZSTD_compress_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2067) · [LMX description: archives_zstd.lmx:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-133)

- [`archive\generateSequences`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_90803b6c8419d2ee)

  **Call form `ZSTD_generateSequences`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:27050](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27050)

  Source: [zstd.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1695) · [LMX description: archives_zstd.lmx:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-196) · [zstd.c:6089](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-6089)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_90803b6c8419d2ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1695 (zstd: ZSTD_generateSequences)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1695) · [LMX description: archives_zstd.lmx:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-196)

- [`archive\compress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12856)

  =========================================================================== Compresses the source buffer into the destination buffer. The level parameter has the same meaning as in deflateInit. sourceLen is the byte length of the source buffer. Upon entry, destLen is the total size of the destination buffer, which must be at least 0.1% larger than sourceLen plus 12 bytes. Upon exit, destLen is the actual size of the compressed buffer.

  **Call shape [`compress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12856):**

  ```lm2
  archive\zlib\compress2_z(input_dest input_destLen input_source input_sourceLen input_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compress2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_BUF_ERROR if there was not enough room in the output buffer,
  Z_STREAM_ERROR if the level parameter is invalid.

  The _z versions of the functions take size_t length arguments.

  </details>

  **C implementation:** [compress.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-24)

  Source: [compress.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-11) · [zlib.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1295) · [LMX adapter: archive.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8efb72d423249d2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\compress_z`](../../docs/core_catalog/bindings/archive.lm2#L12826)

  **Call shape [`compress_z`](../../docs/core_catalog/bindings/archive.lm2#L12826):**

  ```lm2
  archive\zlib\compress_z(input_dest input_destLen input_source input_sourceLen)
  ```

  **C implementation:** [compress.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-77)

  Source: [zlib.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1277) · [LMX adapter: archive.lm2:12815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a9a44b5bf4e2afda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\compress`](../../docs/core_catalog/bindings/archive.lm2#L10058)

  **Call shape [`compress`](../../docs/core_catalog/bindings/archive.lm2#L10058):**

  ```lm2
  archive\miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **Implementation in header:** [miniz.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

  Source: [miniz.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_bc952607fe3b0677).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:526 (miniz: compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-526) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

- [`archive\compress2`](../../docs/core_catalog/bindings/archive.lm2#L10103)

  **Call shape [`compress2`](../../docs/core_catalog/bindings/archive.lm2#L10103):**

  ```lm2
  archive\miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
  ```

  **Implementation in header:** [miniz.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530) · [LMX adapter: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

  Source: [miniz.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530) · [LMX adapter: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_a4ba37a309eadc2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:530 (miniz: compress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-530) · [LMX adapter: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

- [`archive\deflate`](../../docs/core_catalog/bindings/archive.lm2#L8856)

  **Call shape [`deflate`](../../docs/core_catalog/bindings/archive.lm2#L8856):**

  ```lm2
  archive\miniz\deflate(input_pStream input_flush)
  ```

  **Implementation in header:** [miniz.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

  Source: [miniz.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c49669106104b040).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:514 (miniz: deflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-514) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

- [`archive\uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10084)

  **Call shape [`uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10084):**

  ```lm2
  archive\miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **Implementation in header:** [miniz.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

  Source: [miniz.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_604230d50754f693).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:567 (miniz: uncompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-567) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

- [`archive\uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10137)

  **Call shape [`uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10137):**

  ```lm2
  archive\miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
  ```

  **Implementation in header:** [miniz.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572) · [LMX adapter: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

  Source: [miniz.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572) · [LMX adapter: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_33dafdf976016d37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:572 (miniz: uncompress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-572) · [LMX adapter: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

- [`archive\mz_compress`](../../docs/core_catalog/bindings/archive.lm2#L10067)

  Returns MZ_OK on success, or one of the error codes from mz_deflate() on failure.

  **Call shape [`mz_compress`](../../docs/core_catalog/bindings/archive.lm2#L10067):**

  ```lm2
  archive\miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **C implementation:** [miniz.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-348)

  Source: [miniz.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-401) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047) · [miniz.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-402) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_72023918e9f80a10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:402 (miniz: mz_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-402) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

- [`archive\mz_compress2`](../../docs/core_catalog/bindings/archive.lm2#L10113)

  **Call shape [`mz_compress2`](../../docs/core_catalog/bindings/archive.lm2#L10113):**

  ```lm2
  archive\miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
  ```

  **C implementation:** [miniz.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-318)

  Source: [miniz.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-403) · [LMX adapter: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_555c2ee30d704c4f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:403 (miniz: mz_compress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-403) · [LMX adapter: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10089)

- [`archive\mz_deflate`](../../docs/core_catalog/bindings/archive.lm2#L8878)

  MZ_BUF_ERROR if no forward progress is possible because the input and/or output buffers are empty. (Fill up the input buffer or free up some output space and try again.)

  **Call shape [`mz_deflate`](../../docs/core_catalog/bindings/archive.lm2#L8878):**

  ```lm2
  archive\miniz\mz_deflate(input_pStream input_flush)
  ```

  **C implementation:** [miniz.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-241)

  Source: [miniz.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-388) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-389) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_40d79121165e2875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:389 (miniz: mz_deflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-389) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

- [`archive\mz_uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10076)

  Returns MZ_OK on success, or one of the error codes from mz_inflate() on failure.

  **Call shape [`mz_uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10076):**

  ```lm2
  archive\miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **C implementation:** [miniz.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-592)

  Source: [miniz.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-442) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047) · [miniz.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-443) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_a6632eacde0ce3b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:443 (miniz: mz_uncompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-443) · [LMX adapter: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10047)

- [`archive\mz_uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10129)

  **Call shape [`mz_uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10129):**

  ```lm2
  archive\miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
  ```

  **C implementation:** [miniz.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-561)

  Source: [miniz.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-444) · [LMX adapter: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_7b92bb30ed781088).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:444 (miniz: mz_uncompress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-444) · [LMX adapter: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10118)

- [`archive\tdefl_compress`](../../docs/core_catalog/bindings/archive.lm2#L9979)

  Compresses a block of data, consuming as much of the specified input buffer as possible, and writing as much compressed data to the specified output buffer as possible.

  **Call shape [`tdefl_compress`](../../docs/core_catalog/bindings/archive.lm2#L9979):**

  ```lm2
  archive\miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
  ```

  **C implementation:** [miniz_tdef.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1266)

  Source: [miniz_tdef.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-171) · [LMX adapter: archive.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9960) · [miniz_tdef.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-172) · [LMX adapter: archive.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9960)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0b5571d1266fa001).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:172 (miniz: tdefl_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-172) · [LMX adapter: archive.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9960)

- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/bindings/archive.lm2#L9998)

  tdefl_compress_buffer() always consumes the entire input buffer.

  **Call shape [`tdefl_compress_buffer`](../../docs/core_catalog/bindings/archive.lm2#L9998):**

  ```lm2
  archive\miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
  ```

  **C implementation:** [miniz_tdef.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1334)

  Source: [miniz_tdef.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-175) · [LMX adapter: archive.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9984) · [miniz_tdef.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-176) · [LMX adapter: archive.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9984)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0fc3ca227724ffa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:176 (miniz: tdefl_compress_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-176) · [LMX adapter: archive.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9984)

- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8808)

  The caller must free() the returned block when it's no longer needed.

  **Call shape [`tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8808):**

  ```lm2
  archive\miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
  ```

  **C implementation:** [miniz_tdef.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1433)

  Source: [miniz_tdef.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-55) · [LMX adapter: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793) · [miniz_tdef.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-56) · [LMX adapter: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_62a1477e58e0e8d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:56 (miniz: tdefl_compress_mem_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-56) · [LMX adapter: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793)

  <a id="scenario-miniz-raw-deflate"></a>
  **Compress a raw DEFLATE stream**

  Compress a 256-byte alternating pattern as raw DEFLATE, without a zlib header or ZIP directory.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  MinizRawDeflate:
      return: int
      run:
          [256]uchar: input restored
          size_t: i := 0
          while: i < 256
              input[i] := 0xaa
              if: i % 2 != 0
                  input[i] := 0x55
              i += 1
          size_t: packedSize := 0
          @: packed := archive\tdefl_compress_mem_to_heap(@input[0] 256 @packedSize 128)
          if: packed = 0
              return: 1
          size_t: decoded := archive\tinfl_decompress_mem_to_mem(@restored[0] 256 packed packedSize 0)
          archive\mz_free(packed)
          if: decoded != 256 || Standard\memcmp(@input[0] @restored[0] 256) != 0
              return: 1
          Standard\puts("miniz-raw-deflate: ok")
          return: 0
  ```

  The low-level decoder restores exactly the original 256 bytes. Release the encoder-allocated buffer with mz_free.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.lm3&lang=en&ref=main#line-1)

- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9068)

  Returns 0 on failure.

  **Call shape [`tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9068):**

  ```lm2
  archive\miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
  ```

  **C implementation:** [miniz_tdef.c:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1448)

  Source: [miniz_tdef.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-59) · [LMX adapter: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053) · [miniz_tdef.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-60) · [LMX adapter: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_ac070b74ea31a6c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:60 (miniz: tdefl_compress_mem_to_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-60) · [LMX adapter: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053)

- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/archive.lm2#L8842)

  tdefl_compress_mem_to_output() compresses a block to an output stream. The above helpers use this function internally.

  **Call shape [`tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/archive.lm2#L8842):**

  ```lm2
  archive\miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **C implementation:** [miniz_tdef.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1386)

  Source: [miniz_tdef.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-78) · [LMX adapter: archive.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8825) · [miniz_tdef.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-79) · [LMX adapter: archive.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8825)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f3be2dd189ecc18e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:79 (miniz: tdefl_compress_mem_to_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-79) · [LMX adapter: archive.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8825)

- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/archive.lm2#L10628)

  **Call shape [`tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/archive.lm2#L10628):**

  ```lm2
  archive\miniz\tdefl_get_prev_return_status(input_d)
  ```

  **C implementation:** [miniz_tdef.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=en#line-1376)

  Source: [miniz_tdef.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-178) · [LMX adapter: archive.lm2:10622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10622)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cb94c40d311a2973).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz_tdef.h:178 (miniz: tdefl_get_prev_return_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=en#line-178) · [LMX adapter: archive.lm2:10622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10622)

- [`archive\uncompress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12810)

  =========================================================================== Decompresses the source buffer into the destination buffer. *sourceLen is the byte length of the source buffer.

  **Call shape [`uncompress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12810):**

  ```lm2
  archive\zlib\uncompress2_z(input_dest input_destLen input_source input_sourceLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  =========================================================================== Decompresses the source buffer into the destination buffer. *sourceLen is the byte length of the source buffer. Upon entry, *destLen is the total size of the destination buffer, which must be large enough to hold the entire uncompressed data. (The size of the uncompressed data must have been saved previously by the compressor and transmitted to the decompressor by some mechanism outside the scope of this compression library.) Upon exit, destLen is the size of the decompressed data and *sourceLen is the number of source bytes consumed. Upon return, source + *sourceLen points to the first unused input byte.

  uncompress returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_BUF_ERROR if there was not enough room in the output buffer, or
  Z_DATA_ERROR if the input data was corrupted, including if the input data is
  an incomplete zlib stream.

  The _z versions of the functions take size_t length arguments.

  </details>

  **C implementation:** [uncompr.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-29)

  Source: [uncompr.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-11) · [zlib.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1341) · [LMX adapter: archive.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_20877c6265cc66a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\uncompress_z`](../../docs/core_catalog/bindings/archive.lm2#L12834)

  **Call shape [`uncompress_z`](../../docs/core_catalog/bindings/archive.lm2#L12834):**

  ```lm2
  archive\zlib\uncompress_z(input_dest input_destLen input_source input_sourceLen)
  ```

  **C implementation:** [uncompr.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-92)

  Source: [zlib.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1321) · [LMX adapter: archive.lm2:12815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_dbaa616433522d1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5218)

  **Call shape [`z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5218):**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Enc(input_data input_size input_pc input_state)
  ```

  Source: [Bra.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-28) · [LMX adapter: archive.lm2:5197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b3f194cd65c394fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5096)

  **Call shape [`z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5096):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-34) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a2cf273a70493174).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5112)

  **Call shape [`z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5112):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-36) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1e5db40db9c4326a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5128)

  **Call shape [`z7_BranchConv_ARM_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5128):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-35) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6af1ada2d827e494).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_IA64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5144)

  **Call shape [`z7_BranchConv_IA64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5144):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-39) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c5f45196498a6485).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_PPC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5160)

  **Call shape [`z7_BranchConv_PPC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5160):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-37) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_28c433a141d7c620).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5176)

  **Call shape [`z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5176):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-40) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_10658db91cc58661).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5192)

  **Call shape [`z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5192):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Enc(input_data input_size input_pc)
  ```

  Source: [Bra.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=en#line-38) · [LMX adapter: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_eaa9173fe6d60cde).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zlib\compress`](../../docs/core_catalog/bindings/archive.lm2#L12757)

  The following utility functions are implemented on top of the basic stream-oriented functions. To simplify the interface, some default options are assumed (compression level and memory usage, standard memory allocation functions). The source code of these utility functions can be modified if you need special options. The _z versions of the functions use the size_t type for lengths. Note that a long is 32 bits on Windows.

  **Call shape [`compress`](../../docs/core_catalog/bindings/archive.lm2#L12757):**

  ```lm2
  archive\zlib\compress(input_dest input_destLen input_source input_sourceLen)
  ```

  **C implementation:** [compress.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-82)

  Source: [zlib.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1266) · [LMX adapter: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12742) · [zlib.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1275) · [LMX adapter: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_f8a226c7916c7675).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlib\compress2`](../../docs/core_catalog/bindings/archive.lm2#L12790)

  Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer. Upon entry, destLen is the total size of the destination buffer, which must be at least the value returned by compressBound(sourceLen). Upon exit, destLen is the actual size of the compressed data. compress() is equivalent to compress2() with a level parameter of Z_DEFAULT_COMPRESSION.

  **Call shape [`compress2`](../../docs/core_catalog/bindings/archive.lm2#L12790):**

  ```lm2
  archive\zlib\compress2(input_dest input_destLen input_source input_sourceLen input_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compress returns Z_OK if success, Z_MEM_ERROR if there was not
  enough memory, Z_BUF_ERROR if there was not enough room in the output
  buffer.

  </details>

  **C implementation:** [compress.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=en#line-67)

  Source: [zlib.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1279) · [LMX adapter: archive.lm2:12772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12772) · [zlib.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1292) · [LMX adapter: archive.lm2:12772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0732eecb50673d02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

  <a id="scenario-zlib-message-roundtrip"></a>
  **Compress a message and restore every byte**

  Compress “red green blue red green blue” into a buffer sized with compressBound, then restore it into separate storage.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  # Adapter: ../bindings/archive.lm2; reference: ../bindings/help/base_zlib.md.
  ZlibMessageRoundtrip:
      return: int
      run:
          []uchar: input := [114 101 100 32 103 114 101 101 110 32 98 108 117 101 32 114 101 100 32 103 114 101 101 110 32 98 108 117 101]
          archive\zlib\uLong: inputSize := 29
          archive\zlib\uLongf: packedSize := archive\zlib\compressBound(inputSize)
          @archive\zlib\Bytef: packed := Standard\malloc(packedSize)
          if: packed = 0
              return: 1
          int: result := archive\zlib\compress2(packed @packedSize @input[0] inputSize 9)
          if: result != 0
              Standard\free(packed)
              return: 1
          [29]uchar: restored
          archive\zlib\uLongf: restoredSize := 29
          result := archive\zlib\uncompress(@restored[0] @restoredSize packed packedSize)
          Standard\free(packed)
          if: result != 0 || restoredSize != inputSize
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] inputSize) != 0
              return: 1
          Standard\puts("zlib-message-roundtrip: ok")
          return: 0
  ```

  The restored length and every byte match the original. Allocated capacity is kept separate from the actual compressed length.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-message-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-message-roundtrip.lm3&lang=en&ref=main#line-1)

- [`archive\zlib\deflate`](../../docs/core_catalog/bindings/archive.lm2#L13092)

  ZEXTERN int ZEXPORT deflateInit(z_streamp strm, int level);

  **Call shape [`deflate`](../../docs/core_catalog/bindings/archive.lm2#L13092):**

  ```lm2
  archive\zlib\deflate(input_strm input_flush)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initializes the internal stream state for compression.  The fields
  zalloc, zfree and opaque must be initialized before by the caller.  If
  zalloc and zfree are set to Z_NULL, deflateInit updates them to use default
  allocation functions.  total_in, total_out, adler, and msg are initialized.

  The compression level must be Z_DEFAULT_COMPRESSION, or between 0 and 9:
  1 gives best speed, 9 gives best compression, 0 gives no compression at all
  (the input data is simply copied a block at a time).  Z_DEFAULT_COMPRESSION
  requests a default compromise between speed and compression (currently
  equivalent to level 6).

  deflateInit returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_STREAM_ERROR if level is not a valid compression level, or
  Z_VERSION_ERROR if the zlib library version (zlib_version) is incompatible
  with the version assumed by the caller (ZLIB_VERSION).  msg is set to null
  if there is no error message.  deflateInit does not perform any compression:
  this will be done by deflate().

  </details>

  **C implementation:** [deflate.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=en#line-1000)

  Source: [zlib.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-231) · [LMX adapter: archive.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13083) · [zlib.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-254) · [LMX adapter: archive.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7ab0247d4e073e7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlib\uncompress`](../../docs/core_catalog/bindings/archive.lm2#L12767)

  compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes. It would be used before a compress() or compress2() call to allocate the destination buffer.

  **Call shape [`uncompress`](../../docs/core_catalog/bindings/archive.lm2#L12767):**

  ```lm2
  archive\zlib\uncompress(input_dest input_destLen input_source input_sourceLen)
  ```

  **C implementation:** [uncompr.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-97)

  Source: [zlib.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1313) · [LMX adapter: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12742) · [zlib.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1319) · [LMX adapter: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1b2367fd3fbb099e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\zlib\uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L12737)

  Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer. On entry, *destLen is the total size of the destination buffer, which must be large enough to hold the entire uncompressed data. (The size of the uncompressed data must have been saved previously by the compressor and transmitted to the decompressor by some mechanism outside the scope of this compression library.) On exit, *destLen is the actual size of the uncompressed data.

  **Call shape [`uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L12737):**

  ```lm2
  archive\zlib\uncompress2(input_dest input_destLen input_source input_sourceLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uncompress returns Z_OK if success, Z_MEM_ERROR if there was not
  enough memory, Z_BUF_ERROR if there was not enough room in the output
  buffer, or Z_DATA_ERROR if the input data was corrupted or incomplete.  In
  the case where there is not enough room, uncompress() will fill the output
  buffer with the uncompressed data up to that point.

  </details>

  **C implementation:** [uncompr.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=en#line-83)

  Source: [zlib.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1323) · [LMX adapter: archive.lm2:12723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12723) · [zlib.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1339) · [LMX adapter: archive.lm2:12723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12723)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_fd975ff62d3200b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
