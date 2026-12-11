# Decompression

Decompression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3208) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_zstd.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13589) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_zlib.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12007) | DEFLATE/zlib compression with checksums and streaming state. |
| heatshrink | [Help](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12) | Streaming compression for constrained systems uses sink, poll and finish states rather than assuming one input call produces all output. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_lz4.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L958) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_miniz.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-decompression"></a>
## Decompression

A decoder receives compressed bytes and available output space. Streaming keeps a context between chunks, tracks consumed and produced bytes, and checks stream completion separately.

### Block transforms and encryption

AES, BCJ2 and Delta transform blocks using their own algorithms; their state is separate from compression-codec state.

| Arguments | Purpose and use |
| --- | --- |
| `ivAes` | `ivAes` is prepared CBC state with a key and initialization vector; decoding updates it between blocks. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. Delta also transforms `data` in place: `size` is the byte count, `delta` is the backward distance and `state` retains history between chunks. |
| `p` | BCJ2 state holds its input and output stream positions. `Init` prepares the state; `Encode` or `Decode` processes available data. |

- [`archive\AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6337)

  **Call shape [`AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6337):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2ad73c6d2b3f9ad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6344)

  **Call shape [`AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6344):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_942b95dff400e6b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6351)

  **Call shape [`AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6351):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7a269f099b0dce42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6879)

  **Result:** SZ_OK
  SZ_ERROR_DATA : if data in 5 starting bytes of BCJ2_STREAM_RC stream are not correct

  **Call shape [`Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6879):**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Decode(input_p)
  ```

  <a id="worked-capi_a7fbb0305abbd0f6"></a>
  **LMX example · `Bcj2Dec_Decode`**

  Collect the inputs of `Bcj2Dec_Decode` in one method description.

  ```lm2
  ReadBcj2DecDecode:
      @archive\lzma_sdk\CBcj2Dec: p
      return: archive\lzma_sdk\SRes
      run:
          return: archive\lzma_sdk\Bcj2Dec_Decode(p)
  ```

  Calling `run` yields a `SRes` value that another method of the same input type can receive.

  **C implementation:** [Bcj2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-28)

  Source: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7fbb0305abbd0f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L6889)

  Note: Bcj2Dec_Init() sets (CBcj2Dec::ip = 0) if (ip != 0) property is required, the caller must set CBcj2Dec::ip after Bcj2Dec_Init()

  **Call shape [`Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L6889):**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Init(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UInt32 bcj2_stats[256 + 2][2];

  </details>

  **C implementation:** [Bcj2.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-16)

  Source: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3e211903061412d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5270)

  **Call shape [`Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5270):**

  ```lm2
  archive\lzma_sdk\Delta_Decode(input_state input_delta input_data input_size)
  ```

  **C implementation:** [Delta.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-89)

  Source: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_144eadfc0744a1b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Size bounds and parameters

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `data`, `size` | Input compressed data or encoded LZMA properties and their byte count. `LzmaProps_Decode` fills the properties structure `p`. |
| `p`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `unpackSize`, `folderIndex` | `Lzma86_GetUnpackSize` writes the decompressed byte size to `unpackSize`. `folderIndex` selects the 7z archive folder whose size is requested. |
| `maxBlockSize`, `windowSize`, `frameContentSize` | Maximum LZ4 block size, Zstandard window size and decompressed frame size, in bytes. They determine the required decoding-buffer capacity. |

- [`archive\decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L1358)

  v1.8.2+ Note : in a ring buffer scenario (optional), blocks are presumed decompressed next to each other up to the moment there is not enough remaining space for next block (remainingSize < maxBlockSize), at which stage it resumes from beginning of ring buffer. When setting such a ring buffer for streaming decompression, provides the minimum size of this ring buffer to be compatible with any source respecting maxBlockSize condition.

  **Result:** : minimum ring buffer size,
  or 0 if there is an error (invalid maxBlockSize).

  **Call shape [`LZ4_decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L1358):**

  ```lm2
  archive\lz4\decoderRingBufferSize(input_maxBlockSize)
  ```

  <a id="worked-capi_f34b805dd3ae6eeb"></a>
  **LMX example · `LZ4_decoderRingBufferSize`**

  Size a ring buffer for blocks up to 64 KiB.

  ```lm2
  int: blockBytes 65536
  int: bufferBytes archive\lz4\decoderRingBufferSize(blockBytes)
  int: usable bufferBytes > 0
  ```

  Zero signals an error. A positive result gives the minimum buffer size in bytes.

  <details>
  <summary>Details from the library documentation</summary>

  LZ4_decoderRingBufferSize() :
  when setting a ring buffer for streaming decompression (optional scenario),
  provides the minimum size of this ring buffer
  to be compatible with any source respecting maxBlockSize condition.
  Note : in a ring buffer scenario,
  blocks are presumed decompressed next to each other.
  When not enough space remains for next block (remainingSize < maxBlockSize),
  decoding resumes from beginning of ring buffer.

  </details>

  **C implementation:** [lz4.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2734)

  Source: [lz4.c:2723](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2723) · [lz4.h:488](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f34b805dd3ae6eeb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decoderRingBufferSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L499)

- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7030)

  init to single-thread mode

  **Call shape [`Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7030):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMtProps_Init(input_p)
  ```

  Source: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2564707aa1fc50d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6470)

  Lzma86_GetUnpackSize: In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers

  **Call shape [`Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6470):**

  ```lm2
  archive\lzma_sdk\Lzma86_GetUnpackSize(input_src input_srcLen input_unpackSize)
  ```

  Source: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_41feba63899392cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5552)

  LzmaProps_Decode - decodes properties

  **Result:** SZ_OK
  SZ_ERROR_UNSUPPORTED - Unsupported properties

  **Call shape [`LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5552):**

  ```lm2
  archive\lzma_sdk\LzmaProps_Decode(input_p input_data input_size)
  ```

  **C implementation:** [LzmaDec.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1262)

  Source: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cba760168e78c782).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6543)

  **Call shape [`SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6543):**

  ```lm2
  archive\lzma_sdk\SzAr_GetFolderUnpackSize(input_p input_folderIndex)
  ```

  **C implementation:** [7zArcIn.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-816)

  Source: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_67e42cf1bc4e0005).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7432)

  **Call shape [`XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7432):**

  ```lm2
  archive\lzma_sdk\XzDecMtProps_Init(input_p)
  ```

  Source: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457) · [Xz.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_71aa1a68b1dac5df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L7578)

  XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state. These bytes can be some data after xz archive, or it can be start of new xz stream.

  **Call shape [`XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L7578):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_GetExtraSize(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call XzUnpacker_GetExtraSize() after XzUnpacker_Code() function to detect real size of
  xz stream in two cases, if XzUnpacker_Code() returns:
  res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT
  res == SZ_ERROR_NO_ARCHIVE

  </details>

  Source: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cb841abc19aaeba2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7549)

  **Call shape [`Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7549):**

  ```lm2
  archive\lzma_sdk\Xz_GetUnpackSize(input_p)
  ```

  Source: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9c9a3171f7884100).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7593)

  **Call shape [`Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7593):**

  ```lm2
  archive\lzma_sdk\Xzs_GetUnpackSize(input_p)
  ```

  Source: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a4f6d97e7e1ed5b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L16321)

  < when frame content size is not known, pass in frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

  **Call shape [`ZSTD_decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L16321):**

  ```lm2
  archive\zstd\decodingBufferSize_min(input_windowSize input_frameContentSize)
  ```

  **C implementation:** [zstd.c:45195](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45195)

  Source: [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2cf106090bb714d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decodingBufferSize_min](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)

- [`archive\decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14316)

  `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

  **Result:** : - upper-bound for the decompressed size of all data in all successive frames
  - if an error occurred: ZSTD_CONTENTSIZE_ERROR

  note 1  : an error can occur if `src` contains an invalid or incorrectly formatted frame,
  or the bound exceeds the largest returnable value, ZSTD_CONTENTSIZE_ERROR - 1.
  note 2  : the upper-bound is exact when the decompressed size field is available in every ZSTD encoded frame of `src`.
  When this exact size is representable, `ZSTD_findDecompressedSize` and `ZSTD_decompressBound` return the same value.
  note 3  : when the decompressed size field isn't available, the upper-bound for that frame is calculated by:
  upper-bound = # blocks * min(128 KB, Window_Size)

  **Call shape [`ZSTD_decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14316):**

  ```lm2
  archive\zstd\decompressBound(input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:43957](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43957)

  Source: [zstd.h:1578](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1578) · [zstd.h:1592](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1f25ccb11bc703ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBound](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)

- [`archive\findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14336)

  `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

  **Result:** : - decompressed size of all data in all successive frames
  - if the decompressed size cannot be determined: ZSTD_CONTENTSIZE_UNKNOWN
  - if an error occurred: ZSTD_CONTENTSIZE_ERROR

  note 1 : decompressed size is an optional field, that may not be present, especially in streaming mode. When `return==ZSTD_CONTENTSIZE_UNKNOWN`, data to decompress could be any size. In which case, it's necessary to use streaming mode to decompress data.
  note 2 : decompressed size is always present when compression is done with ZSTD_compress()
  note 3 : decompressed size can be very large (64-bits value),
  potentially larger than what local system can handle as a single memory segment.

  In which case, it's necessary to use streaming mode to decompress data.
  note 4 : If source is untrusted, decompressed size could be wrong or intentionally modified. Always ensure result fits within application's authorized limits. Each application can set its own limits.
  note 5 : ZSTD_findDecompressedSize handles multiple frames, and so it must traverse the input to
  read each contained frame header.

  This is fast as most of the data is skipped,
  however it does mean that all frame data must be present and valid.

  **Call shape [`ZSTD_findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14336):**

  ```lm2
  archive\zstd\findDecompressedSize(input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:43786](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43786)

  Source: [zstd.h:1555](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1555) · [zstd.h:1576](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b20cfa599edf96bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_findDecompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)

- [`archive\getDecompressedSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be)

  **Call form `ZSTD_getDecompressedSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:43833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43833)

  Source: [zstd.h:214](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDecompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

- [`archive\nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L16070)

  **Call shape [`ZSTD_nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L16070):**

  ```lm2
  archive\zstd\nextSrcSizeToDecompress(input_dctx)
  ```

  **C implementation:** [zstd.c:44394](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44394)

  Source: [zstd.h:3210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4704d1af4174d333).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_nextSrcSizeToDecompress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

### Creating, resetting and releasing contexts

| Arguments | Purpose and use |
| --- | --- |
| `inStream` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `p`, `pStream`, `strm`, `dctx`, `hsd` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `prop`, `props`, `propsSize`, `windowBits`, `window_bits` | `prop`, or `props` with `propsSize`, supplies LZMA properties. In `Lzma2DecMt_Init`, the `props` structure configures the multithreaded decoder. In zlib/miniz, `windowBits`/`window_bits` selects window size and stream format. |
| `finishMode`, `outDataSize` | For LZMA2 MT, `outDataSize` points to the expected decompressed size or is NULL. `finishMode = 0` permits partial decoding; `1` requires completion of the LZMA2 stream. |
| `alloc`, `allocMid`, `customMem` | `alloc` and additional allocators manage LZMA/XZ memory; `customMem` supplies LZ4F allocation and release functions. |
| `input_buffer_size`, `expansion_buffer_sz2`, `lookahead_sz2` | In Heatshrink, `input_buffer_size` is a byte count; the two `*_sz2` parameters specify powers of two for the history window and match lookahead. |
| `dctxPtr`, `version`, `stream_size`, `window` | `dctxPtr` receives a new LZ4F context; `version` supplies `LZ4F_VERSION`. For zlib, `version` is `ZLIB_VERSION`, `stream_size` is the size of `z_stream`, and `inflateBackInit_` takes supplied window storage in `window`. |
| `pp`, `t`, `LZ4_stream`, `pDecomp` | LZMA2 state, an LZMA worker, an LZ4 stream and miniz state, respectively; pass an object created for that method family. |

- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2572)

  Create an LZ4F_dctx object, to track all decompression operations. provided MUST be LZ4F_VERSION. MUST be valid. The function fills @dctxPtr with the value of a pointer to an allocated and initialized LZ4F_dctx object. The @return is an errorCode, which can be tested using LZ4F_isError(). dctx memory can be released using LZ4F_freeDecompressionContext(); Result of LZ4F_freeDecompressionContext() indicates current state of decompressionContext when being released. That is, it should be == 0 if decompression has been completed fully and correctly.

  **Result:** : if != 0, there was an error during context creation.

  **Call shape [`LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2572):**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext(input_dctxPtr input_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4F_createDecompressionContext() :
  Create a decompressionContext object, which will track all decompression operations.
  Provides a pointer to a fully allocated and initialized LZ4F_decompressionContext object.
  Object can later be released using LZ4F_freeDecompressionContext().

  </details>

  **C implementation:** [lz4frame.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2771)

  Source: [lz4frame.c:2764](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2764) · [lz4frame.h:490](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_8b2d0118f6b5ca8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_createDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L500)

- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1398)

  **Call shape [`LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1398):**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext_advanced(input_customMem input_version)
  ```

  **C implementation:** [lz4frame.c:2754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2754)

  Source: [lz4frame.h:899](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_1576e5d628e1ea65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_createDecompressionContext_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2820)

  **Call shape [`LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2820):**

  ```lm2
  archive\lz4\LZ4F_freeDecompressionContext(input_dctx)
  ```

  **C implementation:** [lz4frame.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2783)

  Source: [lz4frame.h:501](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_350600653c9f475d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_freeDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2831)

  added in v1.8.0 In case of an error, the context is left in "undefined" state. In which case, it's necessary to reset it, before re-using it. This method can also be used to abruptly stop any unfinished decompression, and start a new one using same context resources.

  **Call shape [`LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2831):**

  ```lm2
  archive\lz4\LZ4F_resetDecompressionContext(input_dctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ==---   Streaming Decompression operations   ---==

  </details>

  **C implementation:** [lz4frame.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2804)

  Source: [lz4frame.c:2803](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2803) · [lz4frame.h:631](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_832e0ca9a0a112cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_resetDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L636)

- [`archive\createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2730)

  ===== streaming decompression functions =====

  **Call shape [`LZ4_createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2730):**

  ```lm2
  archive\lz4\createStreamDecode()
  ```

  <a id="worked-capi_439c57dd8c21b6ec"></a>
  **LMX example · `LZ4_createStreamDecode`**

  Save the address returned by `createStreamDecode` and check it before accessing the data.

  ```lm2
  @archive\lz4\LZ4_streamDecode_t: address archive\lz4\createStreamDecode()
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [lz4.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2687)

  Source: [lz4.c:2684](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2684) · [lz4.h:474](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_439c57dd8c21b6ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_createStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)

- [`archive\freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2852)

  **Call shape [`LZ4_freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2852):**

  ```lm2
  archive\lz4\freeStreamDecode(input_LZ4_stream)
  ```

  **C implementation:** [lz4.c:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2693)

  Source: [lz4.h:475](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6d91a69eb6b9cacf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_freeStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4088)

  Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

  **Call shape [`Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4088):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Create(input_alloc input_allocMid)
  ```

  Source: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_74f1966981851baf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3395)

  **Call shape [`Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3395):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Destroy(input_p)
  ```

  Source: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c6cceee999a5a539).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L4477)

  **Call shape [`Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L4477):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Init(input_pp input_prop input_props input_outDataSize input_finishMode input_inStream)
  ```

  Source: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c7421b40f79c0dbc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5367)

  **Call shape [`Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5367):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Allocate(input_p input_prop input_alloc)
  ```

  **C implementation:** [Lzma2Dec.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-78)

  Source: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4215bfaa6c8fa089).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5374)

  **Call shape [`Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5374):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_AllocateProbs(input_p input_prop input_alloc)
  ```

  **C implementation:** [Lzma2Dec.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-71)

  Source: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8e732bab9cfc1b56).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7020)

  **Call shape [`Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7020):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Init(input_p)
  ```

  **C implementation:** [Lzma2Dec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-85)

  Source: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4454b1bca4fa2361).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5525)

  **Call shape [`LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5525):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Allocate(input_p input_props input_propsSize input_alloc)
  ```

  **C implementation:** [LzmaDec.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1312)

  Source: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_38050a1c80788e0f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5536)

  There are two variants to allocate state for Dictionary Interface: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs You can use variant 2, if you set dictionary buffer manually. For Buffer Interface you must always use variant 1.

  **Call shape [`LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5536):**

  ```lm2
  archive\lzma_sdk\LzmaDec_AllocateProbs(input_p input_props input_propsSize input_alloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LzmaDec_Allocate* can return:
  SZ_OK
  SZ_ERROR_MEM         - Memory allocation error
  SZ_ERROR_UNSUPPORTED - Unsupported properties

  </details>

  **C implementation:** [LzmaDec.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1303)

  Source: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bfa5133ef6dbb568).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L5451)

  **Call shape [`LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L5451):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Free(input_p input_alloc)
  ```

  **C implementation:** [LzmaDec.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1256)

  Source: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5a1efea6cb596ca7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L5457)

  **Call shape [`LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L5457):**

  ```lm2
  archive\lzma_sdk\LzmaDec_FreeProbs(input_p input_alloc)
  ```

  **C implementation:** [LzmaDec.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1244)

  Source: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0d7cab883232dacf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7053)

  **Call shape [`LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7053):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Init(input_p)
  ```

  **C implementation:** [LzmaDec.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-926)

  Source: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f0a58eb6bf2125ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L7223)

  **Call shape [`MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L7223):**

  ```lm2
  archive\lzma_sdk\MtDecThread_FreeInBufs(input_t)
  ```

  Source: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56) · [MtDec.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a1105c1c6b05ecb5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7309)

  Ppmd7a_* : original PPMdH

  **Call shape [`Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7309):**

  ```lm2
  archive\lzma_sdk\Ppmd7a_RangeDec_Init(input_p)
  ```

  Source: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8db2325d20765e99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7315)

  Ppmd7z_* : modified PPMdH with 7z Range Coder

  **Call shape [`Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7315):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_RangeDec_Init(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Ppmd7Dec.c -- Ppmd7z (PPMdH with 7z Range Coder) Decoder
  2023-09-07 : Igor Pavlov : Public domain
  This code is based on:
  PPMd var.H (2001): Dmitry Shkarin : Public domain

  </details>

  **C implementation:** [Ppmd7Dec.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-16)

  Source: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95482de3e29f1f83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4099)

  **Call shape [`XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4099):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Create(input_alloc input_allocMid)
  ```

  Source: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7670cfae59085ab3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3742)

  **Call shape [`XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3742):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Destroy(input_p)
  ```

  Source: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a231f06416bea8dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L7477)

  **Call shape [`XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L7477):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Free(input_p)
  ```

  Source: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_98d916c80bdb3d6b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L7482)

  **Call shape [`XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L7482):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Init(input_p)
  ```

  Source: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6571961d03f23f20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L177)

  Allocate a decoder with an input buffer of INPUT_BUFFER_SIZE bytes, an expansion buffer size of 2^WINDOW_SZ2, and a lookahead size of 2^lookahead_sz2. (The window buffer and lookahead sizes must match the settings used when the data was compressed.) Returns NULL on error.

  **Call shape [`heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L177):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_alloc(input_input_buffer_size input_expansion_buffer_sz2 input_lookahead_sz2)
  ```

  **C implementation:** [heatshrink_decoder.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-49)

  Source: [heatshrink_decoder.h:70](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L70) · [heatshrink_decoder.h:75](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_480f41f89effe56e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_alloc](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)

- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L198)

  Free a decoder.

  **Call shape [`heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L198):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_free(input_hsd)
  ```

  **C implementation:** [heatshrink_decoder.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-72)

  Source: [heatshrink_decoder.h:78](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L78) · [heatshrink_decoder.h:79](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_2da6e039ce6421d0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_free](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)

- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L204)

  Reset a decoder.

  **Call shape [`heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L204):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_reset(input_hsd)
  ```

  **C implementation:** [heatshrink_decoder.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-80)

  Source: [heatshrink_decoder.h:82](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L82) · [heatshrink_decoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_b285215ebad18dbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_reset](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)

- [`archive\inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L12980)

  strm provides memory allocation functions in zalloc and zfree, or Z_NULL to use the library memory allocation functions.

  **Call shape [`inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L12980):**

  ```lm2
  archive\zlib\inflateBackInit_(input_strm input_windowBits input_window input_version input_stream_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  windowBits is in the range 8..15, and window is a user-supplied
  window and output buffer that is 2**windowBits bytes.

  </details>

  **C implementation:** [infback.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-25)

  Source: [infback.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L18) · [zlib.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1923)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9953739ba03a2b26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L9987)

  Compatiblity with zlib API. See called functions for documentation

  **Call shape [`inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L9987):**

  ```lm2
  archive\miniz\inflateInit(input_pStream)
  ```

  **Implementation in header:** [miniz.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542)

  Source: [miniz.h:541](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L541) · [miniz.h:542](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3cf9c1a34b51209b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

- [`archive\inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8760)

  **Call shape [`inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8760):**

  ```lm2
  archive\miniz\inflateInit2(input_pStream input_window_bits)
  ```

  **Implementation in header:** [miniz.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547)

  Source: [miniz.h:547](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5b4ec32cbf080efb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

- [`archive\inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L12871)

  **Call shape [`inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L12871):**

  ```lm2
  archive\zlib\inflateInit2_(input_strm input_windowBits input_version input_stream_size)
  ```

  **C implementation:** [inflate.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-181)

  Source: [zlib.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1921)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_16a6e3d99ab36f24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L12727)

  **Call shape [`inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L12727):**

  ```lm2
  archive\zlib\inflateInit_(input_strm input_version input_stream_size)
  ```

  **C implementation:** [inflate.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-222)

  Source: [zlib.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1915)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_621ee93a0b2addcd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L12839)

  This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state. The stream will keep attributes that may have been set by inflateInit2. total_in, total_out, adler, and msg are initialized.

  **Call shape [`inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L12839):**

  ```lm2
  archive\zlib\inflateReset2(input_strm input_windowBits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateReset returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent (such as zalloc or state being Z_NULL).

  </details>

  **C implementation:** [inflate.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-144)

  Source: [zlib.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L990) · [zlib.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b46cc13a6d16ac72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13320)

  **Call shape [`inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13320):**

  ```lm2
  archive\zlib\inflateResetKeep(input_arg1)
  ```

  **C implementation:** [inflate.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-100)

  Source: [zlib.h:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2050) · [inflate.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8e2859bd4f74975b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L9992)

  **Call shape [`inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L9992):**

  ```lm2
  archive\miniz\inflateReset(input_pStream)
  ```

  **Implementation in header:** [miniz.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552)

  Source: [miniz.h:552](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59fc88027dc901d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

- [`archive\mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10017)

  Initializes a decompressor.

  **Call shape [`mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10017):**

  ```lm2
  archive\miniz\mz_inflateInit(input_pStream)
  ```

  **C implementation:** [miniz.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-407)

  Source: [miniz.h:412](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L412) · [miniz.h:413](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_213613305d65ad73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

- [`archive\mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8768)

  window_bits must be MZ_DEFAULT_WINDOW_BITS (to parse zlib header/footer) or -MZ_DEFAULT_WINDOW_BITS (raw deflate).

  **Call shape [`mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8768):**

  ```lm2
  archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
  ```

  **C implementation:** [miniz.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-371)

  Source: [miniz.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L416) · [miniz.h:417](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fbbab96256893106).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

- [`archive\mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10024)

  Quickly resets a compressor without having to reallocate anything. Same as calling mz_inflateEnd() followed by mz_inflateInit()/mz_inflateInit2().

  **Call shape [`mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10024):**

  ```lm2
  archive\miniz\mz_inflateReset(input_pStream)
  ```

  **C implementation:** [miniz.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-412)

  Source: [miniz.h:419](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L419) · [miniz.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6fd6c34ea861706f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10199)

  structure size and allocation mechanism.

  **Call shape [`tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10199):**

  ```lm2
  archive\miniz\tinfl_decompressor_alloc()
  ```

  **C implementation:** [miniz_tinfl.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-760)

  Source: [miniz_tinfl.h:50](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L50) · [miniz_tinfl.h:51](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1e8a58f36d12c21b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10394)

  **Call shape [`tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10394):**

  ```lm2
  archive\miniz\tinfl_decompressor_free(input_pDecomp)
  ```

  **C implementation:** [miniz_tinfl.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-768)

  Source: [miniz_tinfl.h:52](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c8dfb5b4d6412cfc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\zlib\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13402)

  Sets the destination stream as a complete copy of the source stream.

  **Call shape [`inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13402):**

  ```lm2
  archive\zlib\inflateReset(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can be useful when randomly accessing a large stream.  The
  first pass through the stream can periodically record the inflate state,
  allowing restarting inflate at those points when randomly accessing the
  stream.

  inflateCopy returns Z_OK if success, Z_MEM_ERROR if there was not
  enough memory, Z_STREAM_ERROR if the source stream state was inconsistent
  (such as zalloc being Z_NULL).  msg is left unchanged in both source and
  destination.  If inflateCopy fails and dest is not Z_NULL, then dest->state
  is set to Z_NULL with dest otherwise unchanged, so that inflateEnd(dest) can
  be called safely, though dest is not a usable stream.

  </details>

  **C implementation:** [inflate.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-125)

  Source: [zlib.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L973) · [zlib.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b378aa4274160a42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

### Dictionaries and prepared states

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcBuffer` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dstCapacity`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `dctx`, `strm`, `ddict` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictStart`, `dictSize`, `dictionary`, `dictLength` | Input dictionary and its byte count. `deflateSetDictionary`/`inflateSetDictionary` read `dictionary` and `dictLength`; in `*GetDictionary`, both parameters receive output: current dictionary bytes and their count. |
| `srcSizePtr`, `dstSizePtr` | In LZ4F, supply available input bytes and output capacity before the call; afterward they report bytes consumed and written. |
| `originalSize`, `targetOutputSize`, `maxOutputSize`, `compressedSize` | In LZ4, `originalSize` is the exact decompressed size and `compressedSize` the compressed input size. Partial forms separately take desired output `targetOutputSize` and its limit `maxOutputSize`. All sizes are in bytes. |
| `decompressOptionsPtr` | Options for this LZ4F call, including the promise to keep output storage stable between calls when `stableDst` is set. |

- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1888)

  stable since v1.10 Same as LZ4F_decompress(), using a predefined dictionary. Dictionary is used "in place", without any preprocessing. * It must remain accessible throughout the entire frame decoding.

  **Call shape [`LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1888):**

  ```lm2
  archive\lz4\LZ4F_decompress_usingDict(input_dctxPtr input_dstBuffer input_dstSizePtr input_srcBuffer input_srcSizePtr input_dict input_dictSize input_decompressOptionsPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4F_decompress_usingDict() :
  Same as LZ4F_decompress(), using a predefined dictionary.
  Dictionary is used "in place", without any preprocessing.
  It must remain accessible throughout the entire frame decoding.

  </details>

  **C implementation:** [lz4frame.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3583)

  Source: [lz4frame.c:3578](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3578) · [lz4frame.h:677](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L677)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06a5c94488ccffbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_decompress_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L682)

- [`archive\decompress_fast_usingDict`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1)

  **Call form `LZ4_decompress_fast_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4.c:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2874)

  Source: [lz4.h:857](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_fast_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

- [`archive\decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1572)

  Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

  **Call shape [`LZ4_decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1572):**

  ```lm2
  archive\lz4\decompress_safe_partial_usingDict(input_src input_dst input_compressedSize input_targetOutputSize input_maxOutputSize input_dictStart input_dictSize)
  ```

  **C implementation:** [lz4.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2858)

  Source: [lz4.h:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L559) · [lz4.h:566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_fdb66a6865f2b666).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_safe_partial_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)

- [`archive\decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1473)

  Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state. Dictionary is presumed stable : it must remain accessible and unmodified during decompression. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

  **Call shape [`LZ4_decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1473):**

  ```lm2
  archive\lz4\decompress_safe_usingDict(input_src input_dst input_srcSize input_dstCapacity input_dictStart input_dictSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Advanced decoding functions :
  _usingDict() :
  These decoding functions work the same as "_continue" ones,
  the dictionary must be explicitly provided within parameters

  </details>

  **C implementation:** [lz4.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2842)

  Source: [lz4.c:2835](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2835) · [lz4.h:546](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_be7ef5ae67e767e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_safe_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L555)

- [`archive\decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15325)

  **Call shape [`ZSTD_decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15325):**

  ```lm2
  archive\zstd\decompressBegin_usingDDict(input_dctx input_ddict)
  ```

  **C implementation:** [zstd.c:44792](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44792)

  Source: [zstd.h:3208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3820e06f91e5ef2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBegin_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

- [`archive\decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15133)

  **Call shape [`ZSTD_decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15133):**

  ```lm2
  archive\zstd\decompressBegin_usingDict(input_dctx input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44776](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44776)

  Source: [zstd.h:3207](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a3ef8128b5314c9a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBegin_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

- [`archive\decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15278)

  Decompression using a digested Dictionary. Recommended when same dictionary is used multiple times. Uses the supplied DDict, regardless of dictionaries referenced in dctx. The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

  **Upstream usage excerpt:**

  ```c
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
  printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15278):**

  ```lm2
  archive\zstd\decompress_usingDDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_ddict)
  ```

  **C implementation:** [zstd.c:44851](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44851)

  Source: [zstd.h:1072](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1072) · [zstd.h:1078](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9300c14320bcd1df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompress_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078)

- [`archive\decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15255)

  Decompression using a known Dictionary. Dictionary must be identical to the one used during compression. Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note : When `dict == NULL || dictSize < 8` no dictionary is used. Note : The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

  **Call shape [`ZSTD_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15255):**

  ```lm2
  archive\zstd\decompress_usingDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44330](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44330)

  Source: [zstd.h:1003](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1003) · [zstd.h:1011](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b3552a02896e9e53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompress_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)

- [`archive\inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13008)

  Initializes the decompression dictionary from the given uncompressed byte sequence. This function must be called immediately after a call of inflate, if that call returned Z_NEED_DICT. The dictionary chosen by the compressor can be determined from the Adler-32 value returned by that call of inflate.

  **Call shape [`inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13008):**

  ```lm2
  archive\zlib\inflateGetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initializes the decompression dictionary from the given uncompressed byte sequence. This function must be called immediately after a call of inflate, if that call returned Z_NEED_DICT. The dictionary chosen by the compressor can be determined from the Adler-32 value returned by that call of inflate.

  The compressor and decompressor must use exactly the same dictionary (see deflateSetDictionary). For raw inflate, this function can be called at any time to set the dictionary. If the provided dictionary is smaller than the window and there is already data in the window, then the provided dictionary will amend what's there.

  The application must insure that the dictionary that was used for compression is provided.

  inflateSetDictionary returns Z_OK if success, Z_STREAM_ERROR if a
  parameter is invalid (e.g.  dictionary being Z_NULL) or the stream state is
  inconsistent, Z_DATA_ERROR if the given dictionary doesn't match the
  expected one (incorrect Adler-32 value).  inflateSetDictionary does not
  perform any decompression: this will be done by subsequent calls of
  inflate().

  </details>

  **C implementation:** [inflate.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1176)

  Source: [zlib.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L917) · [zlib.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0d3f0be93261f3f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13032)

  ZEXTERN int ZEXPORT inflateInit2(z_streamp strm, int windowBits);

  **Call shape [`inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13032):**

  ```lm2
  archive\zlib\inflateSetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <a id="worked-capi_145ab89df2254791"></a>
  **LMX example · `inflateSetDictionary`**

  Compare the result of `inflateSetDictionary` with a reference value `expected` of the same type.

  ```lm2
  int: observed archive\zlib\inflateSetDictionary(strm dictionary dictLength)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  This is another version of inflateInit with an extra parameter.  The
  fields next_in, avail_in, zalloc, zfree and opaque must be initialized
  before by the caller.

  The windowBits parameter is the base two logarithm of the maximum window
  size (the size of the history buffer).  It should be in the range 8..15 for
  this version of the library.  The default value is 15 if inflateInit is used
  instead.  windowBits must be greater than or equal to the windowBits value
  provided to deflateInit2() while compressing, or it must be equal to 15 if
  deflateInit2() was not used.  If a compressed stream with a larger window
  size is given as input, inflate() may return with a Z_DATA_ERROR.

  windowBits can also be zero to request that inflate use the window size in
  the zlib header of the compressed stream.

  windowBits can also be -8..-15 for raw inflate. In this case, -windowBits
  determines the window size.  inflate() will then process raw deflate data,
  not looking for a zlib or gzip header, not generating a check value, and not
  looking for any check values for comparison at the end of the stream. This
  is for use with other formats that use the deflate compressed data format
  such as zip.

  Those formats provide their own check values. If a custom
  format is developed using the raw deflate format for compressed data, it is
  recommended that a check value such as an Adler-32 or a CRC-32 be applied to
  the uncompressed data as is done in the zlib, gzip, and zip formats. For
  most applications, the zlib format should be used as is.

  Note that comments
  above on the use in deflateInit2() applies to the magnitude of windowBits.

  windowBits can also be greater than 15 for optional gzip decoding. Add
  32 to windowBits to enable zlib and gzip decoding with automatic header
  detection, or add 16 to decode only the gzip format (the zlib format will
  return a Z_DATA_ERROR). If a gzip stream is being decoded, strm->adler is a
  CRC-32 instead of an Adler-32.

  Unlike the gunzip utility and gzread() (see
  below), inflate() will *not* automatically decode concatenated gzip members.
  inflate() will return Z_STREAM_END at the end of the gzip member. The state
  would need to be reset to continue decoding a subsequent gzip member. This
  must* be done if there is more data after a gzip member, in order for the
  decompression to be compliant with the gzip standard (RFC 1952).

  inflateInit2 returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_VERSION_ERROR if the zlib library version is incompatible with the
  version assumed by the caller, or Z_STREAM_ERROR if the parameters are
  invalid, such as a null pointer to the structure.  msg is set to null if
  there is no error message.  inflateInit2 does not perform any decompression
  apart from possibly reading the zlib header if present: actual decompression
  will be done by inflate().  (So next_in and avail_in may be modified, but
  next_out and avail_out are unused and unchanged.) The current implementation
  of inflateInit2() does not process any header information -- that is
  deferred until inflate() is called.

  </details>

  **C implementation:** [inflate.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1196)

  Source: [zlib.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L860) · [zlib.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_145ab89df2254791).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

### Processing successive chunks

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `in_buf`, `input` | Input data and available bytes. Zstandard `input` holds the buffer, size and current `pos`, which the call updates. |
| `dst`, `dstCapacity`, `destLen`, `out_buf`, `output`, `dest` | Output buffer and its byte capacity. Zstandard updates `output.pos`. In `inflateCopy`/`deflateCopy`, `source` and `dest` instead mean the source stream and the destination for its state copy. |
| `p`, `dctx`, `strm`, `hsd`, `LZ4_streamDecode`, `pStream`, `zds` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictionary`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` and `dstPos` are byte read/write positions, updated by Zstandard. `endOp` selects continuation, flush or completion. In Heatshrink, `input_size` and `output_size` receive consumed and produced byte counts. |
| `alloc` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` reads up to `size` bytes from `in_buf`; `poll` writes up to `out_buf_size` bytes to `out_buf`. |
| `bits`, `value` | In `*Prime`, `bits` is the number of low bits of `value` to insert into the stream’s bit buffer. |
| `srcFinished`, `finishMode`, `status` | XZ: `srcFinished` marks exhausted input, `finishMode` selects the completion requirement, and `status` receives the decoder state after processing. |

- [`archive\decompress_fast_continue`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_03c649b8bd70e8f7)

  **Call form `LZ4_decompress_fast_continue`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2794)

  Source: [lz4.h:855](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_03c649b8bd70e8f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_fast_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

- [`archive\decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L2040)

  This decoding function allows decompression of consecutive blocks in "streaming" mode. The difference with the usual independent blocks is that new blocks are allowed to find references into former blocks. A block is an unsplittable entity, and must be presented entirely to the decompression function. LZ4_decompress_safe_continue() only accepts one block at a time. It's modeled after `LZ4_decompress_safe()` and behaves similarly.

  **Result:** : number of bytes decompressed into destination buffer (necessarily <= dstCapacity)
  or a negative error code (see LZ4_decompress_safe()).

  The last 64KB of previously decoded data *must* remain available and unmodified
  at the memory position where they were previously decoded.
  If less than 64KB of data has been decoded, all the data must be present.

  Special : if decompression side sets a ring buffer, it must respect one of the following conditions :
  - Decompression buffer size is _at least_ LZ4_decoderRingBufferSize(maxBlockSize).
  maxBlockSize is the maximum size of any single block. It can have any value > 16 bytes.
  In which case, encoding and decoding buffers do not need to be synchronized.
  Actually, data can be produced by any source compliant with LZ4 format specification, and respecting maxBlockSize.
  - Synchronized mode :
  Decompression buffer size is _exactly_ the same as compression buffer size,
  and follows exactly same update rule (block boundaries at same positions),
  and decoding function is provided with exact decompressed size of each block, including the last one
  (decoding may write up to dst + dstCapacity, over data still referenced),
  _then_ decoding & encoding ring buffer can have any size, including small ones ( < 64 KB).
  - Decompression buffer is larger than encoding buffer, by a minimum of maxBlockSize + 64 bytes.
  In which case, encoding and decoding buffers do not need to be synchronized,
  and encoding ring buffer can have any size, including small ones ( < 64 KB).

  Whenever these conditions are not possible,
  save the last 64KB of decoded data into a safe buffer where it can't be modified during decompression,
  then indicate where this data is saved using LZ4_setStreamDecode(), before decompressing next block.

  **Call shape [`LZ4_decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L2040):**

  ```lm2
  archive\lz4\decompress_safe_continue(input_LZ4_streamDecode input_src input_dst input_srcSize input_dstCapacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  @LZ4_streamDecode : decompression state, tracking the position in memory of past data
  : exact complete size of one compressed block.
  : size of destination buffer (which must be already allocated),
  must be an upper bound of decompressed size.

  _continue() :
  These decoding functions allow decompression of multiple blocks in "streaming" mode.
  Previously decoded blocks must still be available at the memory position where they were decoded.
  If it's not possible, save the relevant part of decoded data into a safe buffer,
  and indicate where it stands using LZ4_setStreamDecode()

  </details>

  **C implementation:** [lz4.c:2754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2754)

  Source: [lz4.c:2746](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2746) · [lz4.h:502](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b7771acf889e315b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_safe_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L541)

- [`archive\setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2002)

  An LZ4_streamDecode_t context can be allocated once and re-used multiple times. Use this function to start decompression of a new stream of blocks. A dictionary can optionally be set. Use NULL or size 0 for a reset order. Dictionary is presumed stable : it must remain accessible and unmodified during next decompression.

  **Result:** : 1 if OK, 0 if error

  **Call shape [`LZ4_setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2002):**

  ```lm2
  archive\lz4\setStreamDecode(input_LZ4_streamDecode input_dictionary input_dictSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4_setStreamDecode() :
  Use this function to instruct where to find the dictionary.
  This function is not necessary if previous data is still available where it was decoded.
  Loading a size of 0 is allowed (same effect as no dictionary).

  </details>

  **C implementation:** [lz4.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2707)

  Source: [lz4.c:2701](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2701) · [lz4.h:479](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_33fee554de88eff4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_setStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L486)

- [`archive\XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L6250)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen). CODER_FINISH_ANY - use smallest number of input bytes CODER_FINISH_END - read EndOfStream marker after decoding

  **Result:** SZ_OK
  status:
  CODER_STATUS_NOT_FINISHED,
  CODER_STATUS_NEEDS_MORE_INPUT - the decoder can return it in two cases:
  1) it needs more input data to finish current xz stream
  2) xz stream was finished successfully. But the decoder supports multiple
  concatented xz streams. So it expects more input data for new xz streams.
  Call XzUnpacker_IsStreamWasFinished() to check that latest xz stream was finished successfully.

  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_DATA - Data error
  SZ_ERROR_UNSUPPORTED - Unsupported method or method properties
  SZ_ERROR_CRC  - CRC error
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

  SZ_ERROR_NO_ARCHIVE - the error with xz Stream Header with one of the following reasons:
  - xz Stream Signature failure
  - CRC32 of xz Stream Header is failed
  - The size of Stream padding is not multiple of four bytes.
  It's possible to get that error, if xz stream was finished and the stream
  contains some another data. In that case you can call XzUnpacker_GetExtraSize()
  function to get real size of xz stream.

  **Call shape [`XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L6250):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Code(input_p input_dest input_destLen input_src input_srcLen input_srcFinished input_finishMode input_status)
  ```

  Source: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ac9a919122bc76ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L6209)

  **Call shape [`XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L6209):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_CodeFull(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  Source: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9ed6eba5267164cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6187)

  **Call shape [`XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6187):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Construct(input_p input_alloc)
  ```

  Source: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_adaa4ce9b72ea487).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L7559)

  **Call shape [`XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L7559):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsBlockFinished(input_p)
  ```

  Source: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8d2bb4d4b69f56ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L7566)

  If you decode full xz stream(s), then you can call XzUnpacker_IsStreamWasFinished() after successful XzUnpacker_CodeFull() or after last call of XzUnpacker_Code().

  **Call shape [`XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L7566):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(input_p)
  ```

  Source: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_623bf777b5095345).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L7489)

  for random block decoding: XzUnpacker_Init(); set CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

  **Call shape [`XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L7489):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(input_p)
  ```

  Source: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d97732b5346d8643).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L6263)

  **Call shape [`XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L6263):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_SetOutBuf(input_p input_outBuf input_outBufSize)
  ```

  Source: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_36030e45b47d0a6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L16059)

  Initialize the bufferless decoder to start a new frame without a dictionary. Decompression parameters must be configured before calling this function. Call this function, ZSTD_decompressBegin_usingDict(), or ZSTD_decompressBegin_usingDDict() before the first ZSTD_decompressContinue() call for each frame, including after ZSTD_DCtx_reset(). Use the dictionary-taking variants when the frame requires a dictionary.

  **Call shape [`ZSTD_decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L16059):**

  ```lm2
  archive\zstd\decompressBegin(input_dctx)
  ```

  **C implementation:** [zstd.c:44747](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44747)

  Source: [zstd.h:3199](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3199) · [zstd.h:3206](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5274d213365784b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBegin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)

- [`archive\decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L15218)

  Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants. This function does not initialize the decoder. After finishing a frame or resetting the session, initialize the decoder again before calling this function for a new frame.

  **Call shape [`ZSTD_decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L15218):**

  ```lm2
  archive\zstd\decompressContinue(input_dctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:44447](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44447)

  Source: [zstd.h:3212](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3212) · [zstd.h:3218](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9c211fad7df28e49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressContinue](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)

- [`archive\decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15367)

  Streaming decompression function.

  **Result:** : 0 when a frame is completely decoded and fully flushed,
  or an error code, which can be tested using ZSTD_isError(),
  or any other value > 0, which means there is some decoding or flushing to do to complete current frame.

  Note: when an operation returns with an error code, the @zds state may be left in undefined state.
  It's UB to invoke `ZSTD_decompressStream()` on such a state.
  In order to re-use such a state, it must be first reset,
  which can be done explicitly (`ZSTD_DCtx_reset(zds, ZSTD_reset_session_only)`),
  or is implied for operations starting some new decompression job
  (`ZSTD_initDStream()`, `ZSTD_decompressDCtx()`, `ZSTD_decompress_usingDict()`, `ZSTD_decompress_usingDDict()`).
  The single-shot functions also leave the session clean:
  streaming can start a new frame afterwards without an explicit reset.

  **Upstream usage excerpt:**

  ```c
           * reset the context when a frame is complete. Still, calling
           * ZSTD_DCtx_reset() can be useful to reset the context to a clean
           * state, for instance if the last decompression call returned an
           * error.
           */
          size_t const ret = ZSTD_decompressStream(dctx, &output , &input);
          CHECK_ZSTD(ret);
          fwrite_orDie(buffOut, output.pos, fout);
          lastRet = ret;
      }
  }

  if (isEmpty) {
  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15367):**

  ```lm2
  archive\zstd\decompressStream(input_zds input_output input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Streaming decompression function. Call repetitively to consume full input updating it as necessary. Function will update both input and output `pos` fields exposing current state via these fields: - `input.pos < input.size`, some input remaining and caller should provide remaining input on the next call. - `output.pos < output.size`, decoder flushed internal output buffer. - `output.pos == output.size`, unflushed data potentially present in the internal buffers, check ZSTD_decompressStream() @return value, if > 0, invoke it again to flush remaining data to output. Note : with no additional input, amount of data flushed <= ZSTD_BLOCKSIZE_MAX.

  </details>

  **C implementation:** [zstd.c:45293](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45293)

  Source: [zstd.h:956](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L956) · [zstd.h:981](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_679d14c1ce5224b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981)

- [`archive\decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15302)

  Same as ZSTD_decompressStream(), but using only integral types as arguments. This can be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

  **Call shape [`ZSTD_decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15302):**

  ```lm2
  archive\zstd\decompressStream_simpleArgs(input_dctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos)
  ```

  **C implementation:** [zstd.c:45621](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45621)

  Source: [zstd.h:2679](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2679) · [zstd.h:2685](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de82321fd284fd28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressStream_simpleArgs](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)

- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L189)

  Notify the dencoder that the input stream is finished. If the return value is HSDR_FINISH_MORE, there is still more output, so call heatshrink_decoder_poll and repeat.

  **Call shape [`heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L189):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_finish(input_hsd)
  ```

  **C implementation:** [heatshrink_decoder.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-337)

  Source: [heatshrink_decoder.h:95](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L95) · [heatshrink_decoder.h:98](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_0789c79a656d9661).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_finish](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)

- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L125)

  Poll for output from the decoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

  **Call shape [`heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L125):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_poll(input_hsd input_out_buf input_out_buf_size input_output_size)
  ```

  **C implementation:** [heatshrink_decoder.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-135)

  Source: [heatshrink_decoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L90) · [heatshrink_decoder.h:92](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_e0f2a470998dfc9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_poll](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)

- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L108)

  Sink at most SIZE bytes from IN_BUF into the decoder. *INPUT_SIZE is set to indicate how many bytes were actually sunk (in case a buffer was filled).

  **Call shape [`heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L108):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_sink(input_hsd input_in_buf input_size input_input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy SIZE bytes into the decoder's input buffer, if it will fit.

  </details>

  **C implementation:** [heatshrink_decoder.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-95)

  Source: [heatshrink_decoder.c:94](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_91ccb88d82ec9ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_sink](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L87)

- [`archive\inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L13388)

  inflateBack() does a raw inflate with a single call using a call-back interface for input and output. This is potentially more efficient than inflate() for file i/o applications, in that it avoids copying between the output and the sliding window by simply making the window itself the output buffer. inflate() can be faster on modern CPUs when used with large buffers. inflateBack() trusts the application to not change the output buffer passed by the output function, at least until inflateBack() returns.

  **Call shape [`inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L13388):**

  ```lm2
  archive\zlib\inflateBackEnd(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateBackInit() must be called first to allocate the internal state
  and to initialize the state with the user-provided window buffer.
  inflateBack() may then be used multiple times to inflate a complete, raw
  deflate stream with each call.  inflateBackEnd() is then called to free the
  allocated state.

  A raw deflate stream is one with no zlib or gzip header or trailer.
  This routine would normally be used in a utility that reads zip or gzip
  files and writes out uncompressed files.  The utility would decode the
  header and process the trailer on its own, hence this routine expects only
  the raw deflate stream to decompress.  This is different from the default
  behavior of inflate(), which expects a zlib header and trailer around the
  deflate stream.

  inflateBack() uses two subroutines supplied by the caller that are then
  called by inflateBack() for input and output.  inflateBack() calls those
  routines until it reads a complete deflate stream and writes out all of the
  uncompressed data, or until it encounters an error. The function's
  parameters and return types are defined above in the in_func and out_func
  typedefs.  inflateBack() will call in(in_desc, &buf) which should return the
  number of bytes of provided input, and a pointer to that input in buf.

  If
  there is no input available, in() must return zero -- buf is ignored in that
  case -- and inflateBack() will return a buffer error.  inflateBack() will
  call out(out_desc, buf, len) to write the uncompressed data buf[0..len-1].
  out() should return zero on success, or non-zero on failure. If out()
  returns non-zero, inflateBack() will return with an error. Neither in() nor
  out() are permitted to change the contents of the window provided to
  inflateBackInit(), which is also the buffer that out() uses to write from.

  The length written by out() will be at most the window size. Any non-zero
  amount of input may be provided by in().

  For convenience, inflateBack() can be provided input on the first call by
  setting strm->next_in and strm->avail_in.  If that input is exhausted, then
  in() will be called.  Therefore strm->next_in must be initialized before
  calling inflateBack().  If strm->next_in is Z_NULL, then in() will be called
  immediately for input.  If strm->next_in is not Z_NULL, then strm->avail_in
  must also be initialized, and then if strm->avail_in is not zero, input will
  initially be taken from strm->next_in[0 ..  strm->avail_in - 1].

  The in_desc and out_desc parameters of inflateBack() is passed as the
  first parameter of in() and out() respectively when they are called.  These
  descriptors can be optionally used to pass any information that the caller-
  supplied in() and out() functions need to do their job.

  On return, inflateBack() will set strm->next_in and strm->avail_in to
  pass back any unused input that was provided by the last in() call. The
  return values of inflateBack() can be Z_STREAM_END on success, Z_BUF_ERROR
  if in() or out() returned an error, Z_DATA_ERROR if there was a format error
  in the deflate stream (in which case strm->msg is set to indicate the nature
  of the error), or Z_STREAM_ERROR if the stream was not properly initialized. In the case of Z_BUF_ERROR, an input or output error can be distinguished
  using strm->next_in which will be Z_NULL only if in() returned an error.

  If
  strm->next_in is not Z_NULL, then the Z_BUF_ERROR was due to out() returning
  non-zero.  (in() will always be called before out(), so strm->next_in is
  assured to be defined if out() returns non-zero.)  Note that inflateBack()
  cannot return Z_OK.

  </details>

  **C implementation:** [infback.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-572)

  Source: [zlib.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1145) · [zlib.h:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_4a01498f10b76792).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L13338)

  **Call shape [`inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L13338):**

  ```lm2
  archive\zlib\inflateCodesUsed(input_arg1)
  ```

  **C implementation:** [inflate.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1438)

  Source: [zlib.h:2049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2049) · [inflate.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d23ff18223153a5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13361)

  Skips invalid compressed data until a possible full flush point (see above for the description of deflate with Z_FULL_FLUSH) can be found, or until all available input is skipped. No output is provided.

  **Call shape [`inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13361):**

  ```lm2
  archive\zlib\inflateCopy(input_dest input_source)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateSync searches for a 00 00 FF FF pattern in the compressed data.
  All full flush points have this pattern, but not all occurrences of this
  pattern are full flush points.

  inflateSync returns Z_OK if a possible full flush point has been found,
  Z_BUF_ERROR if no more input was provided, Z_DATA_ERROR if no flush point
  has been found, or Z_STREAM_ERROR if the stream structure was inconsistent.
  In the success case, the application may save the current value of total_in
  which indicates where valid compressed data was found.  In the error case,
  the application may repeatedly call inflateSync, providing more input each
  time, until success or end of the input data.

  </details>

  **C implementation:** [inflate.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1346)

  Source: [zlib.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L953) · [zlib.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L971)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_664606b37b67bffc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L12898)

  This function is the same as inflateReset, but it also permits changing the wrap and window size requests. The windowBits parameter is interpreted the same as it is for inflateInit2. If the window size is changed, then the memory allocated for the window is freed, and the window will be reallocated by inflate() if needed.

  **Call shape [`inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L12898):**

  ```lm2
  archive\zlib\inflatePrime(input_strm input_bits input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateReset2 returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent (such as zalloc or state being Z_NULL), or if
  the windowBits parameter is invalid.

  </details>

  **C implementation:** [inflate.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-227)

  Source: [zlib.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1002) · [zlib.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1014)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_cf96981af11e46b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L9981)

  **Call shape [`inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L9981):**

  ```lm2
  archive\miniz\inflateEnd(input_pStream)
  ```

  **Implementation in header:** [miniz.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562)

  Source: [miniz.h:562](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_623881289b95a8ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

- [`archive\mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10011)

  Deinitializes a decompressor.

  **Call shape [`mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10011):**

  ```lm2
  archive\miniz\mz_inflateEnd(input_pStream)
  ```

  <a id="worked-capi_9709811cc931661c"></a>
  **LMX example · `mz_inflateEnd`**

  Compare the result of `mz_inflateEnd` with a reference value `expected` of the same type.

  ```lm2
  int: observed archive\miniz\mz_inflateEnd(pStream)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [miniz.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-550)

  Source: [miniz.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L438) · [miniz.h:439](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9709811cc931661c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

- [`archive\zlib\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13396)

  inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. It may introduce some output latency (reading input without producing any output) except when forced to flush.

  **Call shape [`inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13396):**

  ```lm2
  archive\zlib\inflateEnd(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The detailed semantics are as follows.  inflate performs one or both of the
  following actions:

  - Decompress more input starting at next_in and update next_in and avail_in
  accordingly.  If not all input can be processed (because there is not
  enough room in the output buffer), then next_in and avail_in are updated
  accordingly, and processing will resume at this point for the next call of
  inflate().

  - Generate more output starting at next_out and update next_out and avail_out
  accordingly.  inflate() provides as much output as possible, until there is
  no more input data or no more space in the output buffer (see below about
  the flush parameter).

  Before the call of inflate(), the application should ensure that at least
  one of the actions is possible, by providing more input and/or consuming more
  output, and updating the next_* and avail_* values accordingly.  If the
  caller of inflate() does not provide both available input and available
  output space, it is possible that there will be no progress made.  The
  application can consume the uncompressed output when it wants, for example
  when the output buffer is full (avail_out == 0), or after each call of
  inflate().  If inflate returns Z_OK and with zero avail_out, it must be
  called again after making room in the output buffer because there might be
  more output pending.

  The flush parameter of inflate() can be Z_NO_FLUSH, Z_SYNC_FLUSH, Z_FINISH,
  Z_BLOCK, or Z_TREES.  Z_SYNC_FLUSH requests that inflate() flush as much
  output as possible to the output buffer.  Z_BLOCK requests that inflate()
  stop if and when it gets to the next deflate block boundary.  When decoding
  the zlib or gzip format, this will cause inflate() to return immediately
  after the header and before the first block.  When doing a raw inflate,
  inflate() will go ahead and process the first block, and will return when it
  gets to the end of that block, or when it runs out of data.

  The Z_BLOCK option assists in appending to or combining deflate streams. To assist in this, on return inflate() always sets strm->data_type to the
  number of unused bits in the input taken from strm->next_in, plus 64 if
  inflate() is currently decoding the last block in the deflate stream, plus
  128 if inflate() returned immediately after decoding an end-of-block code or
  decoding the complete header up to just before the first byte of the deflate
  stream. The end-of-block will not be indicated until all of the uncompressed
  data from that block has been written to strm->next_out.

  The number of
  unused bits may in general be greater than seven, except when bit 7 of
  data_type is set, in which case the number of unused bits will be less than
  eight.  data_type is set as noted here every time inflate() returns for all
  flush options, and so can be used to determine the amount of currently
  consumed input in bits.

  The Z_TREES option behaves as Z_BLOCK does, but it also returns when the
  end of each deflate block header is reached, before any actual data in that
  block is decoded.  This allows the caller to determine the length of the
  deflate block header for later use in random access within a deflate block.
  256 is added to the value of strm->data_type when inflate() returns
  immediately after reaching the end of the deflate block header.

  inflate() should normally be called until it returns Z_STREAM_END or an
  error. However if all decompression is to be performed in a single step (a
  single call of inflate), the parameter flush should be set to Z_FINISH. In
  this case all pending input is processed and all pending output is flushed;
  avail_out must be large enough to hold all of the uncompressed data for the
  operation to complete.  (The size of the uncompressed data may have been
  saved by the compressor for this purpose.)  The use of Z_FINISH is not
  required to perform an inflation in one step.

  However it may be used to
  inform inflate that a faster approach can be used for the single inflate()
  call. Z_FINISH also informs inflate to not maintain a sliding window if the
  stream completes, which reduces inflate's memory footprint. If the stream
  does not complete, either because not all of the stream is provided or not
  enough output space is provided, then a sliding window will be allocated and
  inflate() can be called again to continue the operation as if Z_NO_FLUSH had
  been used.

  In this implementation, inflate() always flushes as much output as
  possible to the output buffer, and always uses the faster approach on the
  first call.  So the effects of the flush parameter in this implementation are
  on the return value of inflate() as noted below, when inflate() returns early
  when Z_BLOCK or Z_TREES is used, and when inflate() avoids the allocation of
  memory for a sliding window when Z_FINISH is used.

  If a preset dictionary is needed after this call (see inflateSetDictionary
  below), inflate sets strm->adler to the Adler-32 checksum of the dictionary
  chosen by the compressor and returns Z_NEED_DICT; otherwise it sets
  strm->adler to the Adler-32 checksum of all output produced so far (that is,
  total_out bytes) and returns Z_OK, Z_STREAM_END or an error code as described
  below.  At the end of the stream, inflate() checks that its computed Adler-32
  checksum is equal to that saved by the compressor and returns Z_STREAM_END
  only if the checksum is correct.

  inflate() can decompress and check either zlib-wrapped or gzip-wrapped
  deflate data.  The header type is detected automatically, if requested when
  initializing with inflateInit2().  Any information contained in the gzip
  header is not retained unless inflateGetHeader() is used.  When processing
  gzip-wrapped deflate data, strm->adler32 is set to the CRC-32 of the output
  produced so far.  The CRC-32 is checked against the gzip trailer, as is the
  uncompressed length, modulo 2^32.

  inflate() returns Z_OK if some progress has been made (more input processed
  or more output produced), Z_STREAM_END if the end of the compressed data has
  been reached and all uncompressed output has been produced, Z_NEED_DICT if a
  preset dictionary is needed at this point, Z_DATA_ERROR if the input data was
  corrupted (input stream not conforming to the zlib format or incorrect check
  value, in which case strm->msg points to a string with a more specific
  error), Z_STREAM_ERROR if the stream structure was inconsistent (for example
  next_in or next_out was Z_NULL, or the state was inadvertently written over
  by the application), Z_MEM_ERROR if there was not enough memory, Z_BUF_ERROR
  if no progress was possible or if there was not enough room in the output
  buffer when Z_FINISH is used.

  Note that Z_BUF_ERROR is not fatal, and
  inflate() can be called again with more input and more output space to
  continue decompressing. If Z_DATA_ERROR is returned, the application may
  then call inflateSync() to look for a good compression block if a partial
  recovery of the data is to be attempted.

  </details>

  **C implementation:** [inflate.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1164)

  Source: [zlib.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L406) · [zlib.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_2607f21c261c4951).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

<a id="example-capi_0789c79a656d9661"></a>
#### LMX example · `heatshrink_decoder_finish`

A Heatshrink decoder with window and lookahead settings 8 and 4 has received hexadecimal bytes `A0 80` encoding A. Check for completion before collecting output.

```lm2
PendingOutput:
    @archive\heatshrink\heatshrink_decoder: decoder
    return: archive\heatshrink\HSD_finish_res
    run:
        return: archive\heatshrink\heatshrink_decoder_finish(decoder)
```

Code `MORE` (1) means data remains. Collect it with `heatshrink_decoder_poll` before checking again.

[`heatshrink_decoder_finish`](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_0789c79a656d9661) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L55) · [Call check](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L80)

**Practical examples**

- [Compress repeated data with heatshrink streams](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#scenario-more_data_heatshrink_roundtrip)

### Processing a complete block

| Arguments | Meaning and use |
| --- | --- |
| `src`, `srcLen`, `srcSize`, `pSrc_buf`, `inStream`, `src_buf_len`, `srcBuffer` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dest`, `destLen`, `dstCapacity`, `outStream`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `strm`, `dctx`, `pStream` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `props`, `propsSize` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `srcLen`, `finishMode`, `destLen`, `status`, `flush`, `srcSizePtr`, `dstSizePtr` | Size pointers initially supply available input and output capacity, then receive consumed and written bytes. `finishMode` selects the LZMA completion requirement; `status` receives decoder state, and `flush` selects the zlib/miniz processing mode. |
| `alloc`, `progress`, `pPut_buf_func`, `pPut_buf_user` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |

- [`archive\LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1922)

  Incrementally decompresses an LZ4 frame into user-provided buffers.

  **Result:** See @retval cases.
  >0  Hint (in bytes) for how many source bytes are ideal to provide on the next call. This also indicates the current frame is not yet complete: the decompressor
  expects more input, or may require additional output space to make progress. User can always pass any amount of input; this value is only a performance hint.

  The hint always extends up to the end of next block header (endMark included),
  or up to the end of frame once endMark is consumed. Hence, providing exactly the hinted
  amount of input stops decoding right after a block header, which locates block starts
  (see LZ4F_resumeFrame() in the static section).
  0   The current frame is fully decoded. If *srcSizePtr is less than the provided value,
  the unconsumed tail is the start of another frame (if any).
  error  An error code; test with LZ4F_isError(ret).

  The size pointers still report
  the bytes consumed and produced before the error, but produced bytes may be invalid. After an error, dctx is not resumable: call LZ4F_resetDecompressionContext() before reusing it.

  **Call shape [`LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1922):**

  ```lm2
  archive\lz4\LZ4F_decompress(input_dctx input_dstBuffer input_dstSizePtr input_srcBuffer input_srcSizePtr input_dOptPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call repeatedly until the return value is 0 (frame fully decoded) or an error is reported.
  On each call, the function consumes up to *srcSizePtr bytes from `srcBuffer` and
  produces up to *dstSizePtr bytes into `dstBuffer.` It updates both size pointers with
  the actual number of bytes consumed/produced. There is no separate flush step.

  Typical loop:
  - Provide whatever input you have and an available output buffer.
  - Read how much input was consumed and how much output was produced.
  - Use the returned value as a hint for how many source bytes are ideal next time.

  dstBuffer contents in [0, *dstSizePtr) are decompressed data.
  The content checksum, if present, is only verified at the end of the frame (return 0).

  LZ4F_decompress() :
  Call this function repetitively to regenerate compressed data in srcBuffer.
  The function will attempt to decode up to *srcSizePtr bytes from srcBuffer
  into dstBuffer of capacity *dstSizePtr.

  The number of bytes regenerated into dstBuffer will be provided within *dstSizePtr (necessarily <= original value).

  The number of bytes effectively read from srcBuffer will be provided within *srcSizePtr (necessarily <= original value).
  If number of bytes read is < number of bytes provided, then decompression operation is not complete.
  Remaining data will have to be presented again in a subsequent invocation.

  The function result is an hint of the better srcSize to use for next call to LZ4F_decompress.
  Schematically, it's the size of the current (or remaining) compressed block + header of next block.
  Respecting the hint provides a small boost to performance, since it allows less buffer shuffling.
  Note that this is just a hint, and it's always possible to any srcSize value.
  When a frame is fully decoded, @return will be 0.
  If decompression failed, @return is an error code which can be tested using LZ4F_isError().

  pre: `dctx` is a valid state created by LZ4F_createDecompressionContext().
  post: *srcSizePtr and *dstSizePtr are updated with the actual bytes consumed/produced.
  note: The function may not consume all provided input on each call. Always check *srcSizePtr.
  Present any unconsumed source bytes again on the next call.
  note: `dstBuffer` content is overwritten; it does not need to be stable across calls.
  note: After finishing a frame (return==0), you may immediately start feeding the next frame
  into the same `dctx` (optionally, one can use LZ4F_resetDecompressionContext()).

  warning: If you called LZ4F_getFrameInfo() beforehand, you must advance `srcBuffer` and
  decrease *srcSizePtr by the number of bytes it consumed (the frame header). Failing
  to do so can cause decompression failure or, worse, silent corruption.

  see: LZ4F_getFrameInfo(), LZ4F_isError(), LZ4F_resetDecompressionContext(),
  LZ4F_createDecompressionContext(), LZ4F_freeDecompressionContext()

  </details>

  **C implementation:** [lz4frame.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3170)

  Source: [lz4frame.c:3152](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3152) · [lz4frame.h:571](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_682724a25a80e59f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_decompress](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L625)

- [`archive\decompress_fast`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c)

  **Call form `LZ4_decompress_fast`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2586)

  Source: [lz4.h:852](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852) · [lz4.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852)

- [`archive\decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1427)

  : is the exact complete size of the compressed block. : is the size of destination buffer (which must be already allocated), presumed an upper bound of decompressed size.

  **Result:** : the number of bytes decompressed into destination buffer (necessarily <= dstCapacity),
  or a negative error code (v1.11.0+) :
  -1 : generic error : malformed or truncated input, or invalid parameters
  -2 : decoded data doesn't fit into dstCapacity : buffer too small, or corrupted input
  -3 : data references bytes before the start of output : missing or wrong dictionary, or corrupted input
  Any negative value is an error : more specific codes may be added in future versions.

  Note 1 : This function is protected against malicious data packets :
  it will never writes outside 'dst' buffer, nor read outside 'source' buffer,
  even if the compressed block is maliciously modified to order the decoder to do these actions. In such case, the decoder stops immediately, and considers the compressed block malformed. Note 2 : compressedSize and dstCapacity must be provided to the function, the compressed block does not contain them.

  The implementation is free to send / store / derive this information in whichever way is most beneficial. If there is a need for a different format which bundles together both compressed data and its metadata, consider looking at lz4frame.h instead.

  **Call shape [`LZ4_decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1427):**

  ```lm2
  archive\lz4\decompress_safe(input_src input_dst input_compressedSize input_dstCapacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ===== Instantiate the API decoding functions. =====

  </details>

  **C implementation:** [lz4.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2569)

  Source: [lz4.c:2566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2566) · [lz4.h:197](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2624c67b655554ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_safe](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L215)

- [`archive\decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1548)

  Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'. Up to 'targetOutputSize' bytes will be decoded. The function stops decoding on reaching this objective. This can be useful to boost performance whenever only the beginning of a block is required.

  **Result:** : the number of bytes decoded in `dst` (necessarily <= targetOutputSize)
  or a negative error code (see LZ4_decompress_safe()), never -2.

  Note 1 : @return can be < targetOutputSize, if compressed block contains less data.

  Note 2 : targetOutputSize must be <= dstCapacity

  Note 3 : this function effectively stops decoding on reaching targetOutputSize,
  so dstCapacity is kind of redundant.
  This is because in older versions of this function,
  decoding operation would still write complete sequences.
  Therefore, there was no guarantee that it would stop writing at exactly targetOutputSize,
  it could write more bytes, though only up to dstCapacity.
  Some "margin" used to be required for this operation to work properly.
  Thankfully, this is no longer necessary.
  The function nonetheless keeps the same signature, in an effort to preserve API compatibility.

  Note 4 : If srcSize is the exact size of the block,
  then targetOutputSize can be any value,
  including larger than the block's decompressed size.
  The function will, at most, generate block's decompressed size.

  Note 5 : If srcSize is _larger_ than block's compressed size,
  then targetOutputSize **MUST** be <= block's decompressed size.
  Otherwise, *silent corruption will occur*.

  **Call shape [`LZ4_decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1548):**

  ```lm2
  archive\lz4\decompress_safe_partial(input_src input_dst input_srcSize input_targetOutputSize input_dstCapacity)
  ```

  **C implementation:** [lz4.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2577)

  Source: [lz4.h:283](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L283) · [lz4.h:317](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_7805f144f9e885f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_decompress_safe_partial](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)

- [`archive\favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L2122)

  v1.8.2+ (experimental) Opt. Parser will favor decompression speed over compression ratio. Only applicable to levels >= LZ4HC_CLEVEL_OPT_MIN. The setting is preserved by LZ4_resetStreamHC_fast() and LZ4_loadDictHC(), it is reset by LZ4_initStreamHC().

  **Call shape [`LZ4_favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L2122):**

  ```lm2
  archive\lz4\favorDecompressionSpeed(input_LZ4_streamHCPtr input_favor)
  ```

  **C implementation:** [lz4hc.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1725)

  Source: [lz4hc.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L341) · [lz4hc.h:347](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_191e3f77f1311bfb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4457)

  **Call shape [`Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4457):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Decode(input_p input_prop input_props input_outStream input_outDataSize input_finishMode input_inStream input_inProcessed input_isMT input_progress)
  ```

  Source: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48) · [Lzma2DecMt.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_69d76e2ac2570be0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L4493)

  **Call shape [`Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L4493):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Read(input_pp input_data input_outSize input_inStreamProcessed)
  ```

  Source: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f776b3e127290b3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5440)

  **Call shape [`Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5440):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  **C implementation:** [Lzma2Dec.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-430)

  Source: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ad8be639ead7ed24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5399)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  SZ_ERROR_DATA - Data error

  **Call shape [`Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5399):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
  ```

  **C implementation:** [Lzma2Dec.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-178)

  Source: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_33284b84197f5bcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5418)

  **Call shape [`Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5418):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Parse(input_p input_outSize input_src input_srcLen input_checkFinishBlock)
  ```

  **C implementation:** [Lzma2Dec.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-309)

  Source: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79) · [Lzma2Dec.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_af80a79fc8a3bcc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L5200)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  SZ_ERROR_DATA - Data error
  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

  **Call shape [`Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L5200):**

  ```lm2
  archive\lzma_sdk\Lzma2Decode(input_dest input_destLen input_src input_srcLen input_prop input_finishMode input_status input_alloc)
  ```

  **C implementation:** [Lzma2Dec.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-471)

  Source: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b8abfc8ac2ef4898).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5170)

  Lzma86_Decode: In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer

  **Call shape [`Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5170):**

  ```lm2
  archive\lzma_sdk\Lzma86_Decode(input_dest input_destLen input_src input_srcLen)
  ```

  Source: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b1342c6a681d7eaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5509)

  It's zlib-like interface. See LzmaDec_DecodeToDic description for information about STEPS and return results, but you must use LzmaDec_DecodeToBuf instead of LzmaDec_DecodeToDic and you don't need to work with CLzmaDec variables manually.

  **Call shape [`LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5509):**

  ```lm2
  archive\lzma_sdk\LzmaDec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  finishMode:
  It has meaning only if the decoding reaches output limit (*destLen).
  LZMA_FINISH_ANY - Decode just destLen bytes.
  LZMA_FINISH_END - Stream must be finished after (*destLen).

  </details>

  **C implementation:** [LzmaDec.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1204)

  Source: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ee6c3eba5faf4fa7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5483)

  LzmaDec_DecodeToDic

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Data error
  SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

  **Call shape [`LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5483):**

  ```lm2
  archive\lzma_sdk\LzmaDec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The decoding to internal dictionary buffer (CLzmaDec::dic).
  You must manually update CLzmaDec::dicPos, if it reaches CLzmaDec::dicBufSize !!!

  finishMode:
  It has meaning only if the decoding reaches output limit (dicLimit).
  LZMA_FINISH_ANY - Decode just dicLimit bytes.
  LZMA_FINISH_END - Stream must be finished after dicLimit.

  </details>

  **C implementation:** [LzmaDec.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-956)

  Source: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab84a067825a1aa5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L5233)

  LzmaDecode

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Data error
  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).
  SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

  **Call shape [`LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L5233):**

  ```lm2
  archive\lzma_sdk\LzmaDecode(input_dest input_destLen input_src input_srcLen input_propData input_propSize input_finishMode input_status input_alloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  finishMode:
  It has meaning only if the decoding reaches output limit (*destLen).
  LZMA_FINISH_ANY - Decode just destLen bytes.
  LZMA_FINISH_END - Stream must be finished after (*destLen).

  </details>

  **C implementation:** [LzmaDec.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1344)

  Source: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_10053ab7084b6456).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L7183)

  MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function

  **Call shape [`MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L7183):**

  ```lm2
  archive\lzma_sdk\MtDec_Code(input_p)
  ```

  Source: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_53230e60128dc070).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7209)

  **Call shape [`MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7209):**

  ```lm2
  archive\lzma_sdk\MtDec_Construct(input_p)
  ```

  Source: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_721336b99185d769).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7214)

  **Call shape [`MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7214):**

  ```lm2
  archive\lzma_sdk\MtDec_Destruct(input_p)
  ```

  Source: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_75ecb90ac962c66b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L7201)

  **Call shape [`MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L7201):**

  ```lm2
  archive\lzma_sdk\MtDec_GetCrossBuff(input_p)
  ```

  Source: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_756fca6f956a5b3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L7192)

  **Call shape [`MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L7192):**

  ```lm2
  archive\lzma_sdk\MtDec_PrepareRead(input_p)
  ```

  Source: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bf4c6e3472bfa8b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5695)

  **Call shape [`MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5695):**

  ```lm2
  archive\lzma_sdk\MtDec_Read(input_p input_inLim)
  ```

  Source: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_288615ba6cf109fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7257)

  **Call shape [`Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7257):**

  ```lm2
  archive\lzma_sdk\Ppmd7a_DecodeSymbol(input_p)
  ```

  Source: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_245f2256db21757c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7263)

  Z7_FORCE_INLINE static

  **Call shape [`Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7263):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_DecodeSymbol(input_p)
  ```

  **C implementation:** [Ppmd7Dec.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-64)

  Source: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_85c270961063ece7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L6565)

  **Call shape [`SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L6565):**

  ```lm2
  archive\lzma_sdk\SzAr_DecodeFolder(input_p input_folderIndex input_stream input_startPos input_outBuffer input_outSize input_allocMain)
  ```

  **C implementation:** [7zDec.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zDec.c&lang=en#line-630)

  Source: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_370a7833effae010).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4664)

  XzDecMt_Decode() SRes: it's combined decoding result. It also is equal to stat->CombinedRes.

  **Call shape [`XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4664):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Decode(input_p input_props input_outDataSize input_finishMode input_outStream input_inStream input_stat input_isMT input_progress)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SZ_OK               - no error
  check also output value in (stat->DataAfterEnd)
  that can show additional possible error

  SZ_ERROR_MEM        - Memory allocation error
  SZ_ERROR_NO_ARCHIVE - is not xz archive
  SZ_ERROR_ARCHIVE    - Headers error
  SZ_ERROR_DATA       - Data Error
  SZ_ERROR_UNSUPPORTED - Unsupported method or method properties
  SZ_ERROR_CRC        - CRC Error
  SZ_ERROR_INPUT_EOF  - it needs more input data
  SZ_ERROR_WRITE      - ISeqOutStream error
  (SZ_ERROR_READ)     - ISeqInStream errors
  (SZ_ERROR_PROGRESS) - ICompressProgress errors
  SZ_ERROR_THREAD     - error in multi-threading functions
  MY_SRes_HRESULT_FROM_WRes(WRes_error) - error in multi-threading function

  </details>

  Source: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_299ee1d125f40022).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decompress`](../../docs/core_catalog/bindings/archive.lm2#L15636)

  `compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames. Multiple compressed frames can be decompressed at once with this method. The result will be the concatenation of all decompressed frames, back to back. `dstCapacity` is an upper bound of originalSize to regenerate. First frame's decompressed size can be extracted using ZSTD_getFrameContentSize(). If maximum upper bound isn't known, prefer using streaming mode to decompress data.

  **Result:** : the number of bytes decompressed into `dst` (<= `dstCapacity`),
  or an errorCode if it fails (which can be tested using ZSTD_isError()).

  **Upstream usage excerpt:**

  ```c
  /* Decompress.
   * If you are doing many decompressions, you may want to reuse the context
   * and use ZSTD_decompressDCtx(). If you want to set advanced parameters,
   * use ZSTD_DCtx_setParameter().
   */
  size_t const dSize = ZSTD_decompress(rBuff, rSize, cBuff, cSize);
  CHECK_ZSTD(dSize);
  /* When zstd knows the content size, it will error if it doesn't match. */
  CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

  /* success */
  printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

  ```

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_decompress`](../../docs/core_catalog/bindings/archive.lm2#L15636):**

  ```lm2
  archive\zstd\decompress(input_dst input_dstCapacity input_src input_compressedSize)
  ```

  **C implementation:** [zstd.c:44373](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44373)

  Source: [zstd.h:164](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L164) · [zstd.h:173](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ad16ae631e328c4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173)

- [`archive\decompressBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4)

  **Call form `ZSTD_decompressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:47985](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-47985)

  Source: [zstd.h:3287](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

- [`archive\decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15230)

  Same as ZSTD_decompress(), requires an allocated ZSTD_DCtx. Compatible with sticky parameters (see below). The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). See ZSTD_DCtx_refPrefix() for the effect on a referenced prefix.

  **Call shape [`ZSTD_decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15230):**

  ```lm2
  archive\zstd\decompressDCtx(input_dctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:44358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44358)

  Source: [zstd.h:329](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L329) · [zstd.h:337](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bfaccc708e5dbecf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)

- [`archive\decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14254)

  Zstd supports in-place decompression, where the input and output buffers overlap. In this case, the output buffer must be at least (Margin + Output_Size) bytes large, and the input buffer must be at the end of the output buffer.

  **Result:** The decompression margin or an error that can be checked with ZSTD_isError().

  **Call shape [`ZSTD_decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14254):**

  ```lm2
  archive\zstd\decompressionMargin(input_src input_srcSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  _______________________ Output Buffer ________________________
  |                                                              |
  |                                        ____ Input Buffer ____|
  |                                       |                      |
  v                                       v                      v
  |---------------------------------------|-----------|----------|
  ^                                                   ^          ^
  |___________________ Output_Size ___________________|_ Margin _|

  NOTE: See also ZSTD_DECOMPRESSION_MARGIN().
  NOTE: This applies only to single-pass decompression through ZSTD_decompress() or
  ZSTD_decompressDCtx().
  NOTE: This function supports multi-frame input.

  </details>

  Source: [zstd.h:1605](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1605) · [zstd.h:1628](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e6c5d428dab7e149).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressionMargin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)

- [`archive\inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L12773)

  strm provides the memory allocation functions and window buffer on input, and provides information on the unused input on return. For Z_DATA_ERROR returns, strm will also provide an error message.

  **Call shape [`inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L12773):**

  ```lm2
  archive\zlib\inflateBack(input_strm input_in input_in_desc input_out input_out_desc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  in() and out() are the call-back input and output functions.  When
  inflateBack() needs more input, it calls in().  When inflateBack() has
  filled the window with output, or when it completes with data in the
  window, it calls out() to write out the data.  The application must not
  change the provided input until in() is called again or inflateBack()
  returns.  The application must not change the window/output buffer until
  inflateBack() returns.

  in() and out() are called with a descriptor parameter provided in the
  inflateBack() call.  This parameter can be a structure that provides the
  information required to do the read or write, as well as accumulated
  information on the input and output such as totals and check values.

  in() should return zero on failure.  out() should return non-zero on
  failure.  If either in() or out() fails, than inflateBack() returns a
  Z_BUF_ERROR.  strm->next_in can be checked for Z_NULL to see whether it
  was in() or out() that caused in the error.  Otherwise,  inflateBack()
  returns Z_STREAM_END on success, Z_DATA_ERROR for an deflate format
  error, or Z_MEM_ERROR if it could not allocate memory for the state.
  inflateBack() can also return Z_STREAM_ERROR if the input parameters
  are not correct, i.e. strm is Z_NULL or the state was not initialized.

  </details>

  **C implementation:** [infback.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-191)

  Source: [infback.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L164) · [zlib.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_57021f75b7730042).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L12753)

  This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits. If the upper value is -1 and the lower value is zero, then inflate() is currently decoding information outside of a block. If the upper value is -1 and the lower value is non-zero, then inflate is in the middle of a stored block, with the lower value equaling the number of bytes from the input remaining to copy.

  **Call shape [`inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L12753):**

  ```lm2
  archive\zlib\inflateGetHeader(input_strm input_head)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits. If the upper value is -1 and the lower value is zero, then inflate() is currently decoding information outside of a block. If the upper value is -1 and the lower value is non-zero, then inflate is in the middle of a stored block, with the lower value equaling the number of bytes from the input remaining to copy.

  If the upper value is not -1, then it is the number of bits back from the current bit position in the input of the code (literal or length/distance pair) currently being processed. In that case the lower value is the number of bytes already emitted for that code.

  A code is being processed if inflate is waiting for more input to complete
  decoding of the code, or if it has completed decoding but is waiting for
  more output space to write the literal or match data.

  inflateMark() is used to mark locations in the input data for random
  access, which may be at bit positions, and to note those cases where the
  output of a code may span boundaries of random access blocks.  The current
  location in the input stream can be determined from avail_in and data_type
  as noted in the description for the Z_BLOCK flush parameter for inflate.

  inflateMark returns the value noted above, or -65536 if the provided
  source stream state was inconsistent.

  </details>

  **C implementation:** [inflate.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1229)

  Source: [zlib.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1046) · [zlib.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_05da648a2748092c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L13424)

  This function inserts bits in the inflate input stream.

  **Call shape [`inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L13424):**

  ```lm2
  archive\zlib\inflateMark(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function inserts bits in the inflate input stream. The intent is to use inflatePrime() to start inflating at a bit position in the middle of a byte. The provided bits will be used before any bytes are used from next_in. This function should be used with raw inflate, before the first inflate() call, after inflateInit2() or inflateReset(). It can also be used after an inflate() return indicates the end of a deflate block or header when using Z_BLOCK. bits must be less than or equal to 16, and that many of the least significant bits of value will be inserted in the input. The other bits in value can be non-zero, and will be ignored.

  If bits is negative, then the input stream bit buffer is emptied.  Then
  inflatePrime() can be called again to put bits in the buffer.  This is used
  to clear out bits leftover after feeding inflate a block description prior
  to feeding inflate codes.

  inflatePrime returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent, or if bits is out of range. If inflate was
  in the middle of processing a header, trailer, or stored block lengths, then
  it is possible for there to be only eight bits available in the bit buffer. In that case, bits > 8 is considered out of range.

  However, when used as
  outlined above, there will always be 16 bits available in the buffer for
  insertion. As noted in its documentation above, inflate records the number
  of bits in the bit buffer on return in data_type. 32 minus that is the
  number of bits available for insertion.  inflatePrime does not update
  data_type with the new number of bits in buffer.

  </details>

  **C implementation:** [inflate.c:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1427)

  Source: [zlib.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1017) · [zlib.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b68b4064ff145a96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L13411)

  Returns the sliding dictionary being maintained by inflate. dictLength is set to the number of bytes in the dictionary, and that many bytes are copied to dictionary. dictionary must have enough space, where 32768 bytes is always enough. If inflateGetDictionary() is called with dictionary equal to Z_NULL, then only the dictionary length is returned, and nothing is copied. Similarly, if dictLength is Z_NULL, then it is not set.

  **Call shape [`inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L13411):**

  ```lm2
  archive\zlib\inflateSync(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateGetDictionary returns Z_OK on success, or Z_STREAM_ERROR if the
  stream state is inconsistent.

  </details>

  **C implementation:** [inflate.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1274)

  Source: [zlib.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L940) · [zlib.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L952)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_ee375976dbb4d324).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L13329)

  Returns true if inflate is currently at the end of a block generated by Z_SYNC_FLUSH or Z_FULL_FLUSH. This function is used by one PPP implementation to provide an additional safety check. PPP uses Z_SYNC_FLUSH but removes the length bytes of the resulting empty stored block. When decompressing, PPP checks that at the end of input packet, inflate is waiting for these length bytes.

  **Call shape [`inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L13329):**

  ```lm2
  archive\zlib\inflateSyncPoint(input_arg1)
  ```

  **C implementation:** [inflate.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1338)

  Source: [inflate.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1330) · [zlib.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2045)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_3278cf11cf1a5cda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L12785)

  **Call shape [`inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L12785):**

  ```lm2
  archive\zlib\inflateUndermine(input_arg1 input_arg2)
  ```

  **C implementation:** [inflate.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1396)

  Source: [zlib.h:2047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2047) · [inflate.c:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9bb0967a4b8064e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L12791)

  **Call shape [`inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L12791):**

  ```lm2
  archive\zlib\inflateValidate(input_arg1 input_arg2)
  ```

  **C implementation:** [inflate.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1411)

  Source: [zlib.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2048) · [inflate.c:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1411)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_473ff69ba9e1e63f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflate`](../../docs/core_catalog/bindings/archive.lm2#L8703)

  **Call shape [`inflate`](../../docs/core_catalog/bindings/archive.lm2#L8703):**

  ```lm2
  archive\miniz\inflate(input_pStream input_flush)
  ```

  **Implementation in header:** [miniz.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557)

  Source: [miniz.h:557](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557) · [miniz.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cd94906b923cea9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557)

- [`archive\mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8726)

  with more input data, or with more room in the output buffer (except when using single call decompression, described above).

  **Call shape [`mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8726):**

  ```lm2
  archive\miniz\mz_inflate(input_pStream input_flush)
  ```

  **C implementation:** [miniz.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-438)

  Source: [miniz.h:435](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L435) · [miniz.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0a7f37cc739377f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz: mz_inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)

- [`archive\tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L9828)

  This is a universal API, i.e. it can be used as a building block to build any desired higher level decompression API. In the limit case, it can be called once per every byte input or output.

  **Call shape [`tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L9828):**

  ```lm2
  archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
  ```

  **C implementation:** [miniz_tinfl.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-187)

  Source: [miniz_tinfl.h:103](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L103) · [miniz_tinfl.h:104](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_226335b40e2a1184).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8610)

  **Call shape [`tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8610):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **C implementation:** [miniz_tinfl.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-729)

  Source: [miniz_tinfl.h:42](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b0f0f190f13e9c21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8658)

  The caller must call mz_free() on the returned block when it's no longer needed.

  **Call shape [`tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8658):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Higher level helper functions.

  </details>

  **C implementation:** [miniz_tinfl.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-682)

  Source: [miniz_tinfl.c:681](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.c#L681) · [miniz_tinfl.h:31](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_09ce39c7fe43d743).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L8907)

  Returns TINFL_DECOMPRESS_MEM_TO_MEM_FAILED on failure, or the number of bytes written on success.

  **Call shape [`tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L8907):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
  ```

  **C implementation:** [miniz_tinfl.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-720)

  Source: [miniz_tinfl.h:35](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L35) · [miniz_tinfl.h:37](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5dc36e2519671f9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\zlib\inflate`](../../docs/core_catalog/bindings/archive.lm2#L12825)

  ZEXTERN int ZEXPORT inflateInit(z_streamp strm);

  **Result:** case STATEw:
  while (want < need) {
  NEEDBITS(n);
  keep[want++] = BITS(n);
  DROPBITS(n);
  }
  state = STATEx;
  case STATEx:

  As shown above, if the next state is also the next case, then the break
  is omitted.

  A state may also return if there is not enough output space available to
  complete that state.  Those states are copying stored data, writing a
  literal byte, and copying a matching string.

  When returning, a "goto inf_leave" is used to update the total counters,
  update the check value, and determine whether any progress has been made
  during that inflate() call in order to return the proper return code.
  Progress is defined as a change in either strm->avail_in or strm->avail_out.
  When there is a window, goto inf_leave will update the window with the last
  output written.  If a goto inf_leave occurs in the middle of decompression
  and there is no window currently, goto inf_leave will create one and copy
  output to the window for the next call of inflate().

  In this implementation, the flush parameter of inflate() only affects the
  return code (per zlib.h).  inflate() always writes as much as possible to
  strm->next_out, given the space available and the provided input--the effect
  documented in zlib.h of Z_SYNC_FLUSH.  Furthermore, inflate() always defers
  the allocation of and copying into a sliding window until necessary, which
  provides the effect documented in zlib.h for Z_FINISH when the entire input
  stream available.  So the only thing the flush parameter actually does is:
  when flush is set to Z_FINISH, inflate() cannot return Z_OK.  Instead it
  will return Z_BUF_ERROR if it has not reached the end of the stream.

  **Call shape [`inflate`](../../docs/core_catalog/bindings/archive.lm2#L12825):**

  ```lm2
  archive\zlib\inflate(input_strm input_flush)
  ```

  <a id="worked-capi_a554bff72fc1c357"></a>
  **LMX example · `inflate`**

  Compare the result of `inflate` with a reference value `expected` of the same type.

  ```lm2
  int: observed archive\zlib\inflate(strm flush)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Initializes the internal stream state for decompression.  The fields
  next_in, avail_in, zalloc, zfree and opaque must be initialized before by
  the caller.  In the current version of inflate, the provided input is not
  read or consumed.  The allocation of a sliding window will be deferred to
  the first call of inflate (if the decompression does not complete on the
  first call).  If zalloc and zfree are set to Z_NULL, inflateInit updates
  them to use default allocation functions.  total_in, total_out, adler, and
  msg are initialized.

  inflateInit returns Z_OK if success, Z_MEM_ERROR if there was not enough
  memory, Z_VERSION_ERROR if the zlib library version is incompatible with the
  version assumed by the caller, or Z_STREAM_ERROR if the parameters are
  invalid, such as a null pointer to the structure.  msg is set to null if
  there is no error message.  inflateInit does not perform any decompression.
  Actual decompression will be done by inflate().  So next_in, and avail_in,
  next_out, and avail_out are unused and unchanged.  The current
  implementation of inflateInit() does not process any header information --
  that is deferred until inflate() is called.

  inflate() uses a state machine to process as much input data and generate as
  much output data as possible before returning.  The state machine is
  structured roughly as follows:

  for (;;) switch (state) {
  ...
  case STATEn:
  if (not enough input data or output space to make progress)
  return;
  ... make progress ...
  state = STATEm;
  break;
  ...
  }

  so when inflate() is called again, the same case is attempted again, and
  if the appropriate resources are provided, the machine proceeds to the
  next state.  The NEEDBITS() macro is usually the way the state evaluates
  whether it can proceed or should return.  NEEDBITS() does the return if
  the requested bits are not available.  The typical use of the BITS macros
  is:

  NEEDBITS(n);
  ... do something with BITS(n) ...
  DROPBITS(n);

  where NEEDBITS(n) either returns from inflate() if there isn't enough
  input left to load n bits into the accumulator, or it continues.  BITS(n)
  gives the low n bits in the accumulator.  When done, DROPBITS(n) drops
  the low n bits off the accumulator.  INITBITS() clears the accumulator
  and sets the number of available bits to zero.  BYTEBITS() discards just
  enough bits to put the accumulator on a byte boundary.  After BYTEBITS()
  and a NEEDBITS(8), then BITS(8) would return the next byte in the stream.

  NEEDBITS(n) uses PULLBYTE() to get an available byte of input, or to return
  if there is no input available.  The decoding of variable length codes uses
  PULLBYTE() directly in order to pull just enough bytes to decode the next
  code, and no more.

  Some states loop until they get enough input, making sure that enough
  state information is maintained to continue the loop where it left off
  if NEEDBITS() returns in the loop.  For example, want, need, and keep
  would all have to actually be part of the saved state in case NEEDBITS()

  </details>

  **C implementation:** [inflate.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-482)

  Source: [inflate.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L400) · [zlib.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a554bff72fc1c357).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L6589)

  LzmaUncompress -------------- In: dest - output data buffer destLen - output data buffer size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size

  **Result:** SZ_OK                - OK
  SZ_ERROR_DATA        - Data error
  SZ_ERROR_MEM         - Memory allocation arror
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF   - it needs more bytes in input buffer (src)

  **Call shape [`LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L6589):**

  ```lm2
  archive\lzma_sdk\LzmaUncompress(input_dest input_destLen input_src input_srcLen input_props input_propsSize)
  ```

  Source: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2c17b07ecf284df4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
