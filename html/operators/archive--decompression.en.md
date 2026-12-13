# Decompression

Decompression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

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

- [`archive\AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6464)

  **Call shape [`AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6464):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-48) · [LMX adapter: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2ad73c6d2b3f9ad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6472)

  **Call shape [`AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6472):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-52) · [LMX adapter: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_942b95dff400e6b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6480)

  **Call shape [`AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6480):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Source: [Aes.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=en#line-55) · [LMX adapter: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7a269f099b0dce42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L7012)

  **Result:** SZ_OK
  SZ_ERROR_DATA : if data in 5 starting bytes of BCJ2_STREAM_RC stream are not correct

  **Call shape [`Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L7012):**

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

  Source: [Bcj2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-117) · [LMX adapter: archive.lm2:7005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7005) · [Bcj2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-122) · [LMX adapter: archive.lm2:7005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7005)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7fbb0305abbd0f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7023)

  Note: Bcj2Dec_Init() sets (CBcj2Dec::ip = 0) if (ip != 0) property is required, the caller must set CBcj2Dec::ip after Bcj2Dec_Init()

  **Call shape [`Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7023):**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Init(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UInt32 bcj2_stats[256 + 2][2];

  </details>

  **C implementation:** [Bcj2.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-16)

  Source: [Bcj2.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=en#line-14) · [Bcj2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=en#line-110) · [LMX adapter: archive.lm2:7016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7016)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3e211903061412d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5380)

  **Call shape [`Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5380):**

  ```lm2
  archive\lzma_sdk\Delta_Decode(input_state input_delta input_data input_size)
  ```

  **C implementation:** [Delta.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=en#line-89)

  Source: [Delta.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=en#line-15) · [LMX adapter: archive.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5369)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_144eadfc0744a1b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

### Size bounds and parameters

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `data`, `size` | Input compressed data or encoded LZMA properties and their byte count. `LzmaProps_Decode` fills the properties structure `p`. |
| `p`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `unpackSize`, `folderIndex` | `Lzma86_GetUnpackSize` writes the decompressed byte size to `unpackSize`. `folderIndex` selects the 7z archive folder whose size is requested. |
| `maxBlockSize`, `windowSize`, `frameContentSize` | Maximum LZ4 block size, Zstandard window size and decompressed frame size, in bytes. They determine the required decoding-buffer capacity. |

- [`archive\decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L1327)

  v1.8.2+ Note : in a ring buffer scenario (optional), blocks are presumed decompressed next to each other up to the moment there is not enough remaining space for next block (remainingSize < maxBlockSize), at which stage it resumes from beginning of ring buffer. When setting such a ring buffer for streaming decompression, provides the minimum size of this ring buffer to be compatible with any source respecting maxBlockSize condition.

  **Result:** : minimum ring buffer size,
  or 0 if there is an error (invalid maxBlockSize).

  **Call shape [`LZ4_decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L1327):**

  ```lm2
  archive\lz4\decoderRingBufferSize(input_maxBlockSize)
  ```

  <a id="worked-capi_f34b805dd3ae6eeb"></a>
  **LMX example · `LZ4_decoderRingBufferSize`**

  Size a ring buffer for blocks up to 64 KiB.

  ```lm2
  int:
      blockBytes := 65536
      bufferBytes := archive\lz4\decoderRingBufferSize(blockBytes)
      usable := bufferBytes > 0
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

  Source: [lz4.c:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2723) · [lz4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-488) · [LMX adapter: archive.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1317)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f34b805dd3ae6eeb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:499 (lz4: LZ4_decoderRingBufferSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-499) · [LMX adapter: archive.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1317)

- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7170)

  init to single-thread mode

  **Call shape [`Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7170):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMtProps_Init(input_p)
  ```

  Source: [Lzma2DecMt.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-24) · [LMX adapter: archive.lm2:7164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7164) · [Lzma2DecMt.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-25) · [LMX adapter: archive.lm2:7164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7164)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2564707aa1fc50d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6604)

  Lzma86_GetUnpackSize: In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers

  **Call shape [`Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6604):**

  ```lm2
  archive\lzma_sdk\Lzma86_GetUnpackSize(input_src input_srcLen input_unpackSize)
  ```

  Source: [Lzma86.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-75) · [LMX adapter: archive.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6593) · [Lzma86.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-87) · [LMX adapter: archive.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6593)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_41feba63899392cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5667)

  LzmaProps_Decode - decodes properties

  **Result:** SZ_OK
  SZ_ERROR_UNSUPPORTED - Unsupported properties

  **Call shape [`LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5667):**

  ```lm2
  archive\lzma_sdk\LzmaProps_Decode(input_p input_data input_size)
  ```

  **C implementation:** [LzmaDec.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1262)

  Source: [LzmaDec.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-37) · [LMX adapter: archive.lm2:5656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5656) · [LzmaDec.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-43) · [LMX adapter: archive.lm2:5656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5656)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cba760168e78c782).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6676)

  **Call shape [`SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6676):**

  ```lm2
  archive\lzma_sdk\SzAr_GetFolderUnpackSize(input_p input_folderIndex)
  ```

  **C implementation:** [7zArcIn.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=en#line-816)

  Source: [7z.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-98) · [LMX adapter: archive.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6668)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_67e42cf1bc4e0005).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7583)

  **Call shape [`XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7583):**

  ```lm2
  archive\lzma_sdk\XzDecMtProps_Init(input_p)
  ```

  Source: [Xz.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-457) · [LMX adapter: archive.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7578) · [Xz.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-455) · [LMX adapter: archive.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7578)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_71aa1a68b1dac5df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L7736)

  XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state. These bytes can be some data after xz archive, or it can be start of new xz stream.

  **Call shape [`XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L7736):**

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

  Source: [Xz.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-380) · [LMX adapter: archive.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7728) · [Xz.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-392) · [LMX adapter: archive.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7728)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cb841abc19aaeba2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7707)

  **Call shape [`Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7707):**

  ```lm2
  archive\lzma_sdk\Xz_GetUnpackSize(input_p)
  ```

  Source: [Xz.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-130) · [LMX adapter: archive.lm2:7695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7695) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-122) · [LMX adapter: archive.lm2:7695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7695)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9c9a3171f7884100).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7753)

  **Call shape [`Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7753):**

  ```lm2
  archive\lzma_sdk\Xzs_GetUnpackSize(input_p)
  ```

  Source: [Xz.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-150) · [LMX adapter: archive.lm2:7741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7741) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:7741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7741)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a4f6d97e7e1ed5b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L16631)

  < when frame content size is not known, pass in frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

  **Call shape [`ZSTD_decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L16631):**

  ```lm2
  archive\zstd\decodingBufferSize_min(input_windowSize input_frameContentSize)
  ```

  **C implementation:** [zstd.c:45195](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45195)

  Source: [zstd.h:3197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3197) · [LMX adapter: archive.lm2:16623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16623)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2cf106090bb714d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3197 (zstd: ZSTD_decodingBufferSize_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3197) · [LMX adapter: archive.lm2:16623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16623)

- [`archive\decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14585)

  `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

  **Result:** : - upper-bound for the decompressed size of all data in all successive frames
  - if an error occurred: ZSTD_CONTENTSIZE_ERROR

  note 1  : an error can occur if `src` contains an invalid or incorrectly formatted frame,
  or the bound exceeds the largest returnable value, ZSTD_CONTENTSIZE_ERROR - 1.
  note 2  : the upper-bound is exact when the decompressed size field is available in every ZSTD encoded frame of `src`.
  When this exact size is representable, `ZSTD_findDecompressedSize` and `ZSTD_decompressBound` return the same value.
  note 3  : when the decompressed size field isn't available, the upper-bound for that frame is calculated by:
  upper-bound = # blocks * min(128 KB, Window_Size)

  **Call shape [`ZSTD_decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14585):**

  ```lm2
  archive\zstd\decompressBound(input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:43957](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43957)

  Source: [zstd.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1578) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [zstd.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1592) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1f25ccb11bc703ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1592 (zstd: ZSTD_decompressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1592) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

- [`archive\findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14605)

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

  **Call shape [`ZSTD_findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14605):**

  ```lm2
  archive\zstd\findDecompressedSize(input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:43786](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43786)

  Source: [zstd.h:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1555) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [zstd.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1576) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b20cfa599edf96bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1576 (zstd: ZSTD_findDecompressedSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1576) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

- [`archive\getDecompressedSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be)

  **Call form `ZSTD_getDecompressedSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:43833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43833)

  Source: [zstd.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-214) · [LMX description: archives_zstd.lmx:199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:214 (zstd: ZSTD_getDecompressedSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-214) · [LMX description: archives_zstd.lmx:199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-199)

- [`archive\nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L16380)

  **Call shape [`ZSTD_nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L16380):**

  ```lm2
  archive\zstd\nextSrcSizeToDecompress(input_dctx)
  ```

  **C implementation:** [zstd.c:44394](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44394)

  Source: [zstd.h:3210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3210) · [LMX adapter: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4704d1af4174d333).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3210 (zstd: ZSTD_nextSrcSizeToDecompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3210) · [LMX adapter: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)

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

- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2569)

  Create an LZ4F_dctx object, to track all decompression operations. provided MUST be LZ4F_VERSION. MUST be valid. The function fills @dctxPtr with the value of a pointer to an allocated and initialized LZ4F_dctx object. The @return is an errorCode, which can be tested using LZ4F_isError(). dctx memory can be released using LZ4F_freeDecompressionContext(); Result of LZ4F_freeDecompressionContext() indicates current state of decompressionContext when being released. That is, it should be == 0 if decompression has been completed fully and correctly.

  **Result:** : if != 0, there was an error during context creation.

  **Call shape [`LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2569):**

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

  Source: [lz4frame.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2764) · [lz4frame.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-490) · [LMX adapter: archive.lm2:2558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2558)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_8b2d0118f6b5ca8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:500 (lz4: LZ4F_createDecompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-500) · [LMX adapter: archive.lm2:2558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2558)

- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1370)

  **Call shape [`LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1370):**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext_advanced(input_customMem input_version)
  ```

  **C implementation:** [lz4frame.c:2754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2754)

  Source: [lz4frame.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-899) · [LMX adapter: archive.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1362)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_1576e5d628e1ea65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:899 (lz4: LZ4F_createDecompressionContext_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-899) · [LMX adapter: archive.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1362)

- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2825)

  **Call shape [`LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2825):**

  ```lm2
  archive\lz4\LZ4F_freeDecompressionContext(input_dctx)
  ```

  **C implementation:** [lz4frame.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2783)

  Source: [lz4frame.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-501) · [LMX adapter: archive.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2819)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_350600653c9f475d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:501 (lz4: LZ4F_freeDecompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-501) · [LMX adapter: archive.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2819)

- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2837)

  added in v1.8.0 In case of an error, the context is left in "undefined" state. In which case, it's necessary to reset it, before re-using it. This method can also be used to abruptly stop any unfinished decompression, and start a new one using same context resources.

  **Call shape [`LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2837):**

  ```lm2
  archive\lz4\LZ4F_resetDecompressionContext(input_dctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ==---   Streaming Decompression operations   ---==

  </details>

  **C implementation:** [lz4frame.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2804)

  Source: [lz4frame.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2803) · [lz4frame.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-631) · [LMX adapter: archive.lm2:2829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2829)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_832e0ca9a0a112cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:636 (lz4: LZ4F_resetDecompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-636) · [LMX adapter: archive.lm2:2829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2829)

- [`archive\createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2733)

  ===== streaming decompression functions =====

  **Call shape [`LZ4_createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2733):**

  ```lm2
  archive\lz4\createStreamDecode()
  ```

  <a id="worked-capi_439c57dd8c21b6ec"></a>
  **LMX example · `LZ4_createStreamDecode`**

  Save the address returned by `createStreamDecode` and check it before accessing the data.

  ```lm2
  @archive\lz4\LZ4_streamDecode_t: address := archive\lz4\createStreamDecode()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [lz4.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2687)

  Source: [lz4.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2684) · [lz4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-474) · [LMX adapter: archive.lm2:2727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2727)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_439c57dd8c21b6ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:474 (lz4: LZ4_createStreamDecode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-474) · [LMX adapter: archive.lm2:2727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2727)

- [`archive\freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2859)

  **Call shape [`LZ4_freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2859):**

  ```lm2
  archive\lz4\freeStreamDecode(input_LZ4_stream)
  ```

  **C implementation:** [lz4.c:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2693)

  Source: [lz4.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-475) · [LMX adapter: archive.lm2:2853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2853)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6d91a69eb6b9cacf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:475 (lz4: LZ4_freeStreamDecode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-475) · [LMX adapter: archive.lm2:2853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2853)

- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4278)

  Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

  **Call shape [`Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4278):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Create(input_alloc input_allocMid)
  ```

  Source: [Lzma2DecMt.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-43) · [LMX adapter: archive.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4271) · [Lzma2DecMt.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-45) · [LMX adapter: archive.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4271)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_74f1966981851baf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3460)

  **Call shape [`Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3460):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Destroy(input_p)
  ```

  Source: [Lzma2DecMt.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-46) · [LMX adapter: archive.lm2:3455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3455)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c6cceee999a5a539).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L4566)

  **Call shape [`Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L4566):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Init(input_pp input_prop input_props input_outDataSize input_finishMode input_inStream)
  ```

  Source: [Lzma2DecMt.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-68) · [LMX adapter: archive.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4549) · [Lzma2DecMt.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-22) · [LMX adapter: archive.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4549)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c7421b40f79c0dbc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5479)

  **Call shape [`Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5479):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Allocate(input_p input_prop input_alloc)
  ```

  **C implementation:** [Lzma2Dec.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-78)

  Source: [Lzma2Dec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-31) · [LMX adapter: archive.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5470)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4215bfaa6c8fa089).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5486)

  **Call shape [`Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5486):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_AllocateProbs(input_p input_prop input_alloc)
  ```

  **C implementation:** [Lzma2Dec.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-71)

  Source: [Lzma2Dec.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-30) · [LMX adapter: archive.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5470)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8e732bab9cfc1b56).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7159)

  **Call shape [`Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7159):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Init(input_p)
  ```

  **C implementation:** [Lzma2Dec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-85)

  Source: [Lzma2Dec.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-32) · [LMX adapter: archive.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7155)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4454b1bca4fa2361).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5640)

  **Call shape [`LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5640):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Allocate(input_p input_props input_propsSize input_alloc)
  ```

  **C implementation:** [LzmaDec.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1312)

  Source: [LzmaDec.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-143) · [LMX adapter: archive.lm2:5629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5629)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_38050a1c80788e0f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5651)

  There are two variants to allocate state for Dictionary Interface: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs You can use variant 2, if you set dictionary buffer manually. For Buffer Interface you must always use variant 1.

  **Call shape [`LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5651):**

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

  Source: [LzmaDec.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-128) · [LMX adapter: archive.lm2:5629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5629) · [LzmaDec.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-140) · [LMX adapter: archive.lm2:5629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5629)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bfa5133ef6dbb568).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L5565)

  **Call shape [`LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L5565):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Free(input_p input_alloc)
  ```

  **C implementation:** [LzmaDec.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1256)

  Source: [LzmaDec.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-144) · [LMX adapter: archive.lm2:5559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5559)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5a1efea6cb596ca7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L5571)

  **Call shape [`LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L5571):**

  ```lm2
  archive\lzma_sdk\LzmaDec_FreeProbs(input_p input_alloc)
  ```

  **C implementation:** [LzmaDec.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-1244)

  Source: [LzmaDec.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-141) · [LMX adapter: archive.lm2:5559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5559)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0d7cab883232dacf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7195)

  **Call shape [`LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7195):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Init(input_p)
  ```

  **C implementation:** [LzmaDec.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=en#line-926)

  Source: [LzmaDec.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-79) · [LMX adapter: archive.lm2:7191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7191)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f0a58eb6bf2125ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L7368)

  **Call shape [`MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L7368):**

  ```lm2
  archive\lzma_sdk\MtDecThread_FreeInBufs(input_t)
  ```

  Source: [MtDec.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-56) · [LMX adapter: archive.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7363) · [MtDec.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-54) · [LMX adapter: archive.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7363)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a1105c1c6b05ecb5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7458)

  Ppmd7a_* : original PPMdH

  **Call shape [`Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7458):**

  ```lm2
  archive\lzma_sdk\Ppmd7a_RangeDec_Init(input_p)
  ```

  Source: [Ppmd7.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-160) · [LMX adapter: archive.lm2:7451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7451) · [Ppmd7.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-161) · [LMX adapter: archive.lm2:7451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7451)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8db2325d20765e99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7465)

  Ppmd7z_* : modified PPMdH with 7z Range Coder

  **Call shape [`Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7465):**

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

  Source: [Ppmd7Dec.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-1) · [Ppmd7.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-165) · [LMX adapter: archive.lm2:7451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7451)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95482de3e29f1f83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4288)

  **Call shape [`XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4288):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Create(input_alloc input_allocMid)
  ```

  Source: [Xz.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-463) · [LMX adapter: archive.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4282) · [Xz.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-468) · [LMX adapter: archive.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4282)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7670cfae59085ab3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3881)

  **Call shape [`XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3881):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Destroy(input_p)
  ```

  Source: [Xz.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-469) · [LMX adapter: archive.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3877)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a231f06416bea8dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L7631)

  **Call shape [`XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L7631):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Free(input_p)
  ```

  Source: [Xz.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-285) · [LMX adapter: archive.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7627)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_98d916c80bdb3d6b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L7636)

  **Call shape [`XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L7636):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Init(input_p)
  ```

  Source: [Xz.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-283) · [LMX adapter: archive.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7627)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6571961d03f23f20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L196)

  Allocate a decoder with an input buffer of INPUT_BUFFER_SIZE bytes, an expansion buffer size of 2^WINDOW_SZ2, and a lookahead size of 2^lookahead_sz2. (The window buffer and lookahead sizes must match the settings used when the data was compressed.) Returns NULL on error.

  **Call shape [`heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L196):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_alloc(input_input_buffer_size input_expansion_buffer_sz2 input_lookahead_sz2)
  ```

  **C implementation:** [heatshrink_decoder.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-49)

  Source: [heatshrink_decoder.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-70) · [LMX adapter: archive.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-185) · [heatshrink_decoder.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-75) · [LMX adapter: archive.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_480f41f89effe56e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:75 (heatshrink: heatshrink_decoder_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-75) · [LMX adapter: archive.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-185)

- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L219)

  Free a decoder.

  **Call shape [`heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L219):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_free(input_hsd)
  ```

  **C implementation:** [heatshrink_decoder.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-72)

  Source: [heatshrink_decoder.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-78) · [LMX adapter: archive.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-213) · [heatshrink_decoder.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-79) · [LMX adapter: archive.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-213)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_2da6e039ce6421d0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:79 (heatshrink: heatshrink_decoder_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-79) · [LMX adapter: archive.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-213)

- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L226)

  Reset a decoder.

  **Call shape [`heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L226):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_reset(input_hsd)
  ```

  **C implementation:** [heatshrink_decoder.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-80)

  Source: [heatshrink_decoder.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-82) · [LMX adapter: archive.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-213) · [heatshrink_decoder.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-213)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_b285215ebad18dbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:83 (heatshrink: heatshrink_decoder_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-213)

- [`archive\inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L13266)

  strm provides memory allocation functions in zalloc and zfree, or Z_NULL to use the library memory allocation functions.

  **Call shape [`inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L13266):**

  ```lm2
  archive\zlib\inflateBackInit_(input_strm input_windowBits input_window input_version input_stream_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  windowBits is in the range 8..15, and window is a user-supplied
  window and output buffer that is 2**windowBits bytes.

  </details>

  **C implementation:** [infback.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-25)

  Source: [infback.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-18) · [zlib.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1923) · [LMX adapter: archive.lm2:13250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9953739ba03a2b26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10211)

  Compatiblity with zlib API. See called functions for documentation

  **Call shape [`inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10211):**

  ```lm2
  archive\miniz\inflateInit(input_pStream)
  ```

  **Implementation in header:** [miniz.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  Source: [miniz.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-541) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3cf9c1a34b51209b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:542 (miniz: inflateInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-542) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8926)

  **Call shape [`inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8926):**

  ```lm2
  archive\miniz\inflateInit2(input_pStream input_window_bits)
  ```

  **Implementation in header:** [miniz.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547) · [LMX adapter: archive.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

  Source: [miniz.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547) · [LMX adapter: archive.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5b4ec32cbf080efb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:547 (miniz: inflateInit2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-547) · [LMX adapter: archive.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

- [`archive\inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L13162)

  **Call shape [`inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L13162):**

  ```lm2
  archive\zlib\inflateInit2_(input_strm input_windowBits input_version input_stream_size)
  ```

  **C implementation:** [inflate.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-181)

  Source: [zlib.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1921) · [LMX adapter: archive.lm2:13151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_16a6e3d99ab36f24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L13013)

  **Call shape [`inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L13013):**

  ```lm2
  archive\zlib\inflateInit_(input_strm input_version input_stream_size)
  ```

  **C implementation:** [inflate.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-222)

  Source: [zlib.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1915) · [LMX adapter: archive.lm2:13004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_621ee93a0b2addcd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L13129)

  This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state. The stream will keep attributes that may have been set by inflateInit2. total_in, total_out, adler, and msg are initialized.

  **Call shape [`inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L13129):**

  ```lm2
  archive\zlib\inflateReset2(input_strm input_windowBits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateReset returns Z_OK if success, or Z_STREAM_ERROR if the source
  stream state was inconsistent (such as zalloc or state being Z_NULL).

  </details>

  **C implementation:** [inflate.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-144)

  Source: [zlib.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-990) · [LMX adapter: archive.lm2:13119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13119) · [zlib.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1000) · [LMX adapter: archive.lm2:13119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b46cc13a6d16ac72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13631)

  **Call shape [`inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13631):**

  ```lm2
  archive\zlib\inflateResetKeep(input_arg1)
  ```

  **C implementation:** [inflate.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-100)

  Source: [zlib.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2050) · [LMX adapter: archive.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13621) · [inflate.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8e2859bd4f74975b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10216)

  **Call shape [`inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10216):**

  ```lm2
  archive\miniz\inflateReset(input_pStream)
  ```

  **Implementation in header:** [miniz.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  Source: [miniz.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59fc88027dc901d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:552 (miniz: inflateReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-552) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10241)

  Initializes a decompressor.

  **Call shape [`mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10241):**

  ```lm2
  archive\miniz\mz_inflateInit(input_pStream)
  ```

  **C implementation:** [miniz.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-407)

  Source: [miniz.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-412) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-413) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_213613305d65ad73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:413 (miniz: mz_inflateInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-413) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8934)

  window_bits must be MZ_DEFAULT_WINDOW_BITS (to parse zlib header/footer) or -MZ_DEFAULT_WINDOW_BITS (raw deflate).

  **Call shape [`mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8934):**

  ```lm2
  archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
  ```

  **C implementation:** [miniz.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-371)

  Source: [miniz.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-416) · [LMX adapter: archive.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919) · [miniz.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-417) · [LMX adapter: archive.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fbbab96256893106).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:417 (miniz: mz_inflateInit2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-417) · [LMX adapter: archive.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8919)

- [`archive\mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10248)

  Quickly resets a compressor without having to reallocate anything. Same as calling mz_inflateEnd() followed by mz_inflateInit()/mz_inflateInit2().

  **Call shape [`mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10248):**

  ```lm2
  archive\miniz\mz_inflateReset(input_pStream)
  ```

  **C implementation:** [miniz.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-412)

  Source: [miniz.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-419) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-420) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6fd6c34ea861706f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:420 (miniz: mz_inflateReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-420) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10447)

  structure size and allocation mechanism.

  **Call shape [`tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10447):**

  ```lm2
  archive\miniz\tinfl_decompressor_alloc()
  ```

  **C implementation:** [miniz_tinfl.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-760)

  Source: [miniz_tinfl.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-50) · [LMX adapter: archive.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10441) · [miniz_tinfl.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-51) · [LMX adapter: archive.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10441)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1e8a58f36d12c21b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10647)

  **Call shape [`tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10647):**

  ```lm2
  archive\miniz\tinfl_decompressor_free(input_pDecomp)
  ```

  **C implementation:** [miniz_tinfl.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-768)

  Source: [miniz_tinfl.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-52) · [LMX adapter: archive.lm2:10642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10642)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c8dfb5b4d6412cfc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\zlib\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13712)

  Sets the destination stream as a complete copy of the source stream.

  **Call shape [`inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13712):**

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

  Source: [zlib.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-973) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675) · [zlib.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-989) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675)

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

- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1870)

  stable since v1.10 Same as LZ4F_decompress(), using a predefined dictionary. Dictionary is used "in place", without any preprocessing. * It must remain accessible throughout the entire frame decoding.

  **Call shape [`LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1870):**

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

  Source: [lz4frame.c:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3578) · [lz4frame.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-677) · [LMX adapter: archive.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06a5c94488ccffbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:682 (lz4: LZ4F_decompress_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-682) · [LMX adapter: archive.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1847)

- [`archive\decompress_fast_usingDict`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1)

  **Call form `LZ4_decompress_fast_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4.c:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2874)

  Source: [lz4.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-857) · [LMX description: systems_lz4.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-140)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:857 (lz4: LZ4_decompress_fast_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-857) · [LMX description: systems_lz4.lmx:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-140)

- [`archive\decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1533)

  Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

  **Call shape [`LZ4_decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1533):**

  ```lm2
  archive\lz4\decompress_safe_partial_usingDict(input_src input_dst input_compressedSize input_targetOutputSize input_maxOutputSize input_dictStart input_dictSize)
  ```

  **C implementation:** [lz4.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2858)

  Source: [lz4.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-559) · [LMX adapter: archive.lm2:1516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1516) · [lz4.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-566) · [LMX adapter: archive.lm2:1516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1516)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_fdb66a6865f2b666).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:566 (lz4: LZ4_decompress_safe_partial_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-566) · [LMX adapter: archive.lm2:1516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1516)

- [`archive\decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1442)

  Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state. Dictionary is presumed stable : it must remain accessible and unmodified during decompression. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

  **Call shape [`LZ4_decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1442):**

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

  Source: [lz4.c:2835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2835) · [lz4.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-546) · [LMX adapter: archive.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1424)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_be7ef5ae67e767e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:555 (lz4: LZ4_decompress_safe_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-555) · [LMX adapter: archive.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1424)

- [`archive\decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15612)

  **Call shape [`ZSTD_decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15612):**

  ```lm2
  archive\zstd\decompressBegin_usingDDict(input_dctx input_ddict)
  ```

  **C implementation:** [zstd.c:44792](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44792)

  Source: [zstd.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3208) · [LMX adapter: archive.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3820e06f91e5ef2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3208 (zstd: ZSTD_decompressBegin_usingDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3208) · [LMX adapter: archive.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)

- [`archive\decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15417)

  **Call shape [`ZSTD_decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15417):**

  ```lm2
  archive\zstd\decompressBegin_usingDict(input_dctx input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44776](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44776)

  Source: [zstd.h:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3207) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a3ef8128b5314c9a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3207 (zstd: ZSTD_decompressBegin_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3207) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

- [`archive\decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15565)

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

  **Call shape [`ZSTD_decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15565):**

  ```lm2
  archive\zstd\decompress_usingDDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_ddict)
  ```

  **C implementation:** [zstd.c:44851](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44851)

  Source: [zstd.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1072) · [LMX adapter: archive.lm2:15547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15547) · [zstd.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1078) · [LMX adapter: archive.lm2:15547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9300c14320bcd1df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1078 (zstd: ZSTD_decompress_usingDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1078) · [LMX adapter: archive.lm2:15547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15547)

- [`archive\decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15542)

  Decompression using a known Dictionary. Dictionary must be identical to the one used during compression. Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note : When `dict == NULL || dictSize < 8` no dictionary is used. Note : The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

  **Call shape [`ZSTD_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15542):**

  ```lm2
  archive\zstd\decompress_usingDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44330](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44330)

  Source: [zstd.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1003) · [LMX adapter: archive.lm2:15522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15522) · [zstd.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1011) · [LMX adapter: archive.lm2:15522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15522)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b3552a02896e9e53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1011 (zstd: ZSTD_decompress_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1011) · [LMX adapter: archive.lm2:15522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15522)

- [`archive\inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13294)

  Initializes the decompression dictionary from the given uncompressed byte sequence. This function must be called immediately after a call of inflate, if that call returned Z_NEED_DICT. The dictionary chosen by the compressor can be determined from the Adler-32 value returned by that call of inflate.

  **Call shape [`inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13294):**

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

  Source: [zlib.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-917) · [LMX adapter: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13271) · [zlib.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-937) · [LMX adapter: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0d3f0be93261f3f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13320)

  ZEXTERN int ZEXPORT inflateInit2(z_streamp strm, int windowBits);

  **Call shape [`inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13320):**

  ```lm2
  archive\zlib\inflateSetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <a id="worked-capi_145ab89df2254791"></a>
  **LMX example · `inflateSetDictionary`**

  Compare the result of `inflateSetDictionary` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := archive\zlib\inflateSetDictionary(strm dictionary dictLength)
      matches := observed = expected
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

  Source: [zlib.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-860) · [LMX adapter: archive.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13299) · [zlib.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-914) · [LMX adapter: archive.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13299)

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

  Source: [lz4.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-855) · [LMX description: systems_lz4.lmx:139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_03c649b8bd70e8f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:855 (lz4: LZ4_decompress_fast_continue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-855) · [LMX description: systems_lz4.lmx:139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-139)

- [`archive\decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L2027)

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

  **Call shape [`LZ4_decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L2027):**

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

  Source: [lz4.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2746) · [lz4.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-502) · [LMX adapter: archive.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1994)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b7771acf889e315b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:541 (lz4: LZ4_decompress_safe_continue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-541) · [LMX adapter: archive.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1994)

- [`archive\setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L1989)

  An LZ4_streamDecode_t context can be allocated once and re-used multiple times. Use this function to start decompression of a new stream of blocks. A dictionary can optionally be set. Use NULL or size 0 for a reset order. Dictionary is presumed stable : it must remain accessible and unmodified during next decompression.

  **Result:** : 1 if OK, 0 if error

  **Call shape [`LZ4_setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L1989):**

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

  Source: [lz4.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2701) · [lz4.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-479) · [LMX adapter: archive.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_33fee554de88eff4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:486 (lz4: LZ4_setStreamDecode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-486) · [LMX adapter: archive.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1975)

- [`archive\XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L6371)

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

  **Call shape [`XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L6371):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Code(input_p input_dest input_destLen input_src input_srcLen input_srcFinished input_finishMode input_status)
  ```

  Source: [Xz.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-333) · [LMX adapter: archive.lm2:6335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6335) · [Xz.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-365) · [LMX adapter: archive.lm2:6335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6335)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ac9a919122bc76ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L6330)

  **Call shape [`XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L6330):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_CodeFull(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  Source: [Xz.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-369) · [LMX adapter: archive.lm2:6311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6311)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9ed6eba5267164cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6306)

  **Call shape [`XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6306):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Construct(input_p input_alloc)
  ```

  Source: [Xz.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-281) · [LMX adapter: archive.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6300) · [Xz.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-282) · [LMX adapter: archive.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6300)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_adaa4ce9b72ea487).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L7717)

  **Call shape [`XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L7717):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsBlockFinished(input_p)
  ```

  Source: [Xz.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-408) · [LMX adapter: archive.lm2:7712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8d2bb4d4b69f56ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L7724)

  If you decode full xz stream(s), then you can call XzUnpacker_IsStreamWasFinished() after successful XzUnpacker_CodeFull() or after last call of XzUnpacker_Code().

  **Call shape [`XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L7724):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(input_p)
  ```

  Source: [Xz.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-373) · [LMX adapter: archive.lm2:7712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7712) · [Xz.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-378) · [LMX adapter: archive.lm2:7712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_623bf777b5095345).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L7643)

  for random block decoding: XzUnpacker_Init(); set CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

  **Call shape [`XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L7643):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(input_p)
  ```

  Source: [Xz.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-395) · [LMX adapter: archive.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7627) · [Xz.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-407) · [LMX adapter: archive.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7627)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d97732b5346d8643).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L6385)

  **Call shape [`XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L6385):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_SetOutBuf(input_p input_outBuf input_outBufSize)
  ```

  Source: [Xz.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-284) · [LMX adapter: archive.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6376)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_36030e45b47d0a6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L16369)

  Initialize the bufferless decoder to start a new frame without a dictionary. Decompression parameters must be configured before calling this function. Call this function, ZSTD_decompressBegin_usingDict(), or ZSTD_decompressBegin_usingDDict() before the first ZSTD_decompressContinue() call for each frame, including after ZSTD_DCtx_reset(). Use the dictionary-taking variants when the frame requires a dictionary.

  **Call shape [`ZSTD_decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L16369):**

  ```lm2
  archive\zstd\decompressBegin(input_dctx)
  ```

  **C implementation:** [zstd.c:44747](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44747)

  Source: [zstd.h:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3199) · [LMX adapter: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360) · [zstd.h:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3206) · [LMX adapter: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5274d213365784b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3206 (zstd: ZSTD_decompressBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3206) · [LMX adapter: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)

- [`archive\decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L15505)

  Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants. This function does not initialize the decoder. After finishing a frame or resetting the session, initialize the decoder again before calling this function for a new frame.

  **Call shape [`ZSTD_decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L15505):**

  ```lm2
  archive\zstd\decompressContinue(input_dctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:44447](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44447)

  Source: [zstd.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3212) · [LMX adapter: archive.lm2:15489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489) · [zstd.h:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3218) · [LMX adapter: archive.lm2:15489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9c211fad7df28e49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3218 (zstd: ZSTD_decompressContinue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3218) · [LMX adapter: archive.lm2:15489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)

- [`archive\decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15654)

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

  **Call shape [`ZSTD_decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15654):**

  ```lm2
  archive\zstd\decompressStream(input_zds input_output input_input)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Streaming decompression function. Call repetitively to consume full input updating it as necessary. Function will update both input and output `pos` fields exposing current state via these fields: - `input.pos < input.size`, some input remaining and caller should provide remaining input on the next call. - `output.pos < output.size`, decoder flushed internal output buffer. - `output.pos == output.size`, unflushed data potentially present in the internal buffers, check ZSTD_decompressStream() @return value, if > 0, invoke it again to flush remaining data to output. Note : with no additional input, amount of data flushed <= ZSTD_BLOCKSIZE_MAX.

  </details>

  **C implementation:** [zstd.c:45293](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45293)

  Source: [zstd.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-956) · [LMX adapter: archive.lm2:15633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15633) · [zstd.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-981) · [LMX adapter: archive.lm2:15633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15633)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_679d14c1ce5224b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:981 (zstd: ZSTD_decompressStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-981) · [LMX adapter: archive.lm2:15633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15633)

- [`archive\decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15589)

  Same as ZSTD_decompressStream(), but using only integral types as arguments. This can be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

  **Call shape [`ZSTD_decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15589):**

  ```lm2
  archive\zstd\decompressStream_simpleArgs(input_dctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos)
  ```

  **C implementation:** [zstd.c:45621](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45621)

  Source: [zstd.h:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2679) · [LMX adapter: archive.lm2:15570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15570) · [zstd.h:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2685) · [LMX adapter: archive.lm2:15570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15570)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de82321fd284fd28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2685 (zstd: ZSTD_decompressStream_simpleArgs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2685) · [LMX adapter: archive.lm2:15570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15570)

- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L209)

  Notify the dencoder that the input stream is finished. If the return value is HSDR_FINISH_MORE, there is still more output, so call heatshrink_decoder_poll and repeat.

  **Call shape [`heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L209):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_finish(input_hsd)
  ```

  **C implementation:** [heatshrink_decoder.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-337)

  Source: [heatshrink_decoder.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-95) · [LMX adapter: archive.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-201) · [heatshrink_decoder.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-98) · [LMX adapter: archive.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-201)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_0789c79a656d9661).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:98 (heatshrink: heatshrink_decoder_finish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-98) · [LMX adapter: archive.lm2:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-201)

- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L143)

  Poll for output from the decoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

  **Call shape [`heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L143):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_poll(input_hsd input_out_buf input_out_buf_size input_output_size)
  ```

  **C implementation:** [heatshrink_decoder.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-135)

  Source: [heatshrink_decoder.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-90) · [LMX adapter: archive.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-129) · [heatshrink_decoder.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-92) · [LMX adapter: archive.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-129)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_e0f2a470998dfc9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:92 (heatshrink: heatshrink_decoder_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-92) · [LMX adapter: archive.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-129)

- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L125)

  Sink at most SIZE bytes from IN_BUF into the decoder. *INPUT_SIZE is set to indicate how many bytes were actually sunk (in case a buffer was filled).

  **Call shape [`heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L125):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_sink(input_hsd input_in_buf input_size input_input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy SIZE bytes into the decoder's input buffer, if it will fit.

  </details>

  **C implementation:** [heatshrink_decoder.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-95)

  Source: [heatshrink_decoder.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-94) · [heatshrink_decoder.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-85) · [LMX adapter: archive.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_91ccb88d82ec9ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:87 (heatshrink: heatshrink_decoder_sink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-111)

- [`archive\inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L13698)

  inflateBack() does a raw inflate with a single call using a call-back interface for input and output. This is potentially more efficient than inflate() for file i/o applications, in that it avoids copying between the output and the sliding window by simply making the window itself the output buffer. inflate() can be faster on modern CPUs when used with large buffers. inflateBack() trusts the application to not change the output buffer passed by the output function, at least until inflateBack() returns.

  **Call shape [`inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L13698):**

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

  Source: [zlib.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1145) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675) · [zlib.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1212) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_4a01498f10b76792).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L13649)

  **Call shape [`inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L13649):**

  ```lm2
  archive\zlib\inflateCodesUsed(input_arg1)
  ```

  **C implementation:** [inflate.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1438)

  Source: [zlib.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2049) · [LMX adapter: archive.lm2:13644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13644) · [inflate.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d23ff18223153a5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13671)

  Skips invalid compressed data until a possible full flush point (see above for the description of deflate with Z_FULL_FLUSH) can be found, or until all available input is skipped. No output is provided.

  **Call shape [`inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13671):**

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

  Source: [zlib.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-953) · [LMX adapter: archive.lm2:13653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13653) · [zlib.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-971) · [LMX adapter: archive.lm2:13653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_664606b37b67bffc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L13189)

  This function is the same as inflateReset, but it also permits changing the wrap and window size requests. The windowBits parameter is interpreted the same as it is for inflateInit2. If the window size is changed, then the memory allocated for the window is freed, and the window will be reallocated by inflate() if needed.

  **Call shape [`inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L13189):**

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

  Source: [zlib.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1002) · [LMX adapter: archive.lm2:13167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13167) · [zlib.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1014) · [LMX adapter: archive.lm2:13167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_cf96981af11e46b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10205)

  **Call shape [`inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10205):**

  ```lm2
  archive\miniz\inflateEnd(input_pStream)
  ```

  **Implementation in header:** [miniz.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  Source: [miniz.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_623881289b95a8ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:562 (miniz: inflateEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-562) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10235)

  Deinitializes a decompressor.

  **Call shape [`mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10235):**

  ```lm2
  archive\miniz\mz_inflateEnd(input_pStream)
  ```

  <a id="worked-capi_9709811cc931661c"></a>
  **LMX example · `mz_inflateEnd`**

  Compare the result of `mz_inflateEnd` with a reference value `expected` of the same type.

  ```lm2
  int: observed := archive\miniz\mz_inflateEnd(pStream), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [miniz.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-550)

  Source: [miniz.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-438) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190) · [miniz.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-439) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9709811cc931661c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:439 (miniz: mz_inflateEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-439) · [LMX adapter: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10190)

- [`archive\zlib\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13706)

  inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. It may introduce some output latency (reading input without producing any output) except when forced to flush.

  **Call shape [`inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13706):**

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

  Source: [zlib.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-406) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675) · [zlib.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-525) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675)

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

[`heatshrink_decoder_finish`](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_0789c79a656d9661) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L61) · [Call check](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L89)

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

- [`archive\LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1905)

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

  **Call shape [`LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1905):**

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

  Source: [lz4frame.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3152) · [lz4frame.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-571) · [LMX adapter: archive.lm2:1875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1875)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_682724a25a80e59f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:625 (lz4: LZ4F_decompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-625) · [LMX adapter: archive.lm2:1875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1875)

- [`archive\decompress_fast`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c)

  **Call form `LZ4_decompress_fast`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [lz4.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2586)

  Source: [lz4.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-852) · [LMX description: systems_lz4.lmx:138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-138) · [lz4.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-839) · [LMX description: systems_lz4.lmx:138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-138)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:852 (lz4: LZ4_decompress_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-852) · [LMX description: systems_lz4.lmx:138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=en#line-138)

- [`archive\decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1398)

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

  **Call shape [`LZ4_decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1398):**

  ```lm2
  archive\lz4\decompress_safe(input_src input_dst input_compressedSize input_dstCapacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ===== Instantiate the API decoding functions. =====

  </details>

  **C implementation:** [lz4.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2569)

  Source: [lz4.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2566) · [lz4.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-197) · [LMX adapter: archive.lm2:1375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1375)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2624c67b655554ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:215 (lz4: LZ4_decompress_safe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-215) · [LMX adapter: archive.lm2:1375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1375)

- [`archive\decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1511)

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

  **Call shape [`LZ4_decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1511):**

  ```lm2
  archive\lz4\decompress_safe_partial(input_src input_dst input_srcSize input_targetOutputSize input_dstCapacity)
  ```

  **C implementation:** [lz4.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-2577)

  Source: [lz4.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-283) · [LMX adapter: archive.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1485) · [lz4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-317) · [LMX adapter: archive.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1485)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_7805f144f9e885f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:317 (lz4: LZ4_decompress_safe_partial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-317) · [LMX adapter: archive.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1485)

- [`archive\favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L2115)

  v1.8.2+ (experimental) Opt. Parser will favor decompression speed over compression ratio. Only applicable to levels >= LZ4HC_CLEVEL_OPT_MIN. The setting is preserved by LZ4_resetStreamHC_fast() and LZ4_loadDictHC(), it is reset by LZ4_initStreamHC().

  **Call shape [`LZ4_favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L2115):**

  ```lm2
  archive\lz4\favorDecompressionSpeed(input_LZ4_streamHCPtr input_favor)
  ```

  **C implementation:** [lz4hc.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1725)

  Source: [lz4hc.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-341) · [LMX adapter: archive.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2104) · [lz4hc.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-347) · [LMX adapter: archive.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2104)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_191e3f77f1311bfb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4544)

  **Call shape [`Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4544):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Decode(input_p input_prop input_props input_outStream input_outDataSize input_finishMode input_inStream input_inProcessed input_isMT input_progress)
  ```

  Source: [Lzma2DecMt.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-48) · [LMX adapter: archive.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4519) · [Lzma2DecMt.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-53) · [LMX adapter: archive.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4519)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_69d76e2ac2570be0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L4584)

  **Call shape [`Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L4584):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Read(input_pp input_data input_outSize input_inStreamProcessed)
  ```

  Source: [Lzma2DecMt.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2DecMt.h&lang=en#line-74) · [LMX adapter: archive.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4571)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f776b3e127290b3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5554)

  **Call shape [`Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5554):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  **C implementation:** [Lzma2Dec.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-430)

  Source: [Lzma2Dec.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-52) · [LMX adapter: archive.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5535)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ad8be639ead7ed24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5511)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  SZ_ERROR_DATA - Data error

  **Call shape [`Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5511):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
  ```

  **C implementation:** [Lzma2Dec.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-178)

  Source: [Lzma2Dec.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-34) · [LMX adapter: archive.lm2:5491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5491) · [Lzma2Dec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-49) · [LMX adapter: archive.lm2:5491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5491)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_33284b84197f5bcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5530)

  **Call shape [`Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5530):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Parse(input_p input_outSize input_src input_srcLen input_checkFinishBlock)
  ```

  **C implementation:** [Lzma2Dec.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-309)

  Source: [Lzma2Dec.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-79) · [LMX adapter: archive.lm2:5516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5516) · [Lzma2Dec.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-82) · [LMX adapter: archive.lm2:5516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5516)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_af80a79fc8a3bcc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L5309)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  SZ_ERROR_DATA - Data error
  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

  **Call shape [`Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L5309):**

  ```lm2
  archive\lzma_sdk\Lzma2Decode(input_dest input_destLen input_src input_srcLen input_prop input_finishMode input_status input_alloc)
  ```

  **C implementation:** [Lzma2Dec.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=en#line-471)

  Source: [Lzma2Dec.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-99) · [LMX adapter: archive.lm2:5284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5284) · [Lzma2Dec.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.h&lang=en#line-116) · [LMX adapter: archive.lm2:5284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b8abfc8ac2ef4898).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5279)

  Lzma86_Decode: In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer

  **Call shape [`Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5279):**

  ```lm2
  archive\lzma_sdk\Lzma86_Decode(input_dest input_destLen input_src input_srcLen)
  ```

  Source: [Lzma86.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-89) · [LMX adapter: archive.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5265) · [Lzma86.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=en#line-107) · [LMX adapter: archive.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5265)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b1342c6a681d7eaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5624)

  It's zlib-like interface. See LzmaDec_DecodeToDic description for information about STEPS and return results, but you must use LzmaDec_DecodeToBuf instead of LzmaDec_DecodeToDic and you don't need to work with CLzmaDec variables manually.

  **Call shape [`LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5624):**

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

  Source: [LzmaDec.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-194) · [LMX adapter: archive.lm2:5602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5602) · [LzmaDec.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-205) · [LMX adapter: archive.lm2:5602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5602)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ee6c3eba5faf4fa7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5597)

  LzmaDec_DecodeToDic

  **Result:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Data error
  SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

  **Call shape [`LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5597):**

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

  Source: [LzmaDec.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-167) · [LMX adapter: archive.lm2:5576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5576) · [LzmaDec.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-188) · [LMX adapter: archive.lm2:5576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5576)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab84a067825a1aa5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L5342)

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

  **Call shape [`LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L5342):**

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

  Source: [LzmaDec.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-211) · [LMX adapter: archive.lm2:5314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5314) · [LzmaDec.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.h&lang=en#line-231) · [LMX adapter: archive.lm2:5314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5314)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_10053ab7084b6456).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L7327)

  MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function

  **Call shape [`MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L7327):**

  ```lm2
  archive\lzma_sdk\MtDec_Code(input_p)
  ```

  Source: [MtDec.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-186) · [LMX adapter: archive.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7320) · [MtDec.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-192) · [LMX adapter: archive.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7320)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_53230e60128dc070).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7353)

  **Call shape [`MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7353):**

  ```lm2
  archive\lzma_sdk\MtDec_Construct(input_p)
  ```

  Source: [MtDec.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-183) · [LMX adapter: archive.lm2:7349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7349)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_721336b99185d769).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7358)

  **Call shape [`MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7358):**

  ```lm2
  archive\lzma_sdk\MtDec_Destruct(input_p)
  ```

  Source: [MtDec.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-184) · [LMX adapter: archive.lm2:7349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7349)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_75ecb90ac962c66b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L7345)

  **Call shape [`MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L7345):**

  ```lm2
  archive\lzma_sdk\MtDec_GetCrossBuff(input_p)
  ```

  Source: [MtDec.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-193) · [LMX adapter: archive.lm2:7340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7340)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_756fca6f956a5b3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L7336)

  **Call shape [`MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L7336):**

  ```lm2
  archive\lzma_sdk\MtDec_PrepareRead(input_p)
  ```

  Source: [MtDec.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-195) · [LMX adapter: archive.lm2:7331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7331)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bf4c6e3472bfa8b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5810)

  **Call shape [`MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5810):**

  ```lm2
  archive\lzma_sdk\MtDec_Read(input_p input_inLim)
  ```

  Source: [MtDec.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=en#line-196) · [LMX adapter: archive.lm2:5803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-5803)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_288615ba6cf109fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7405)

  **Call shape [`Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7405):**

  ```lm2
  archive\lzma_sdk\Ppmd7a_DecodeSymbol(input_p)
  ```

  Source: [Ppmd7.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-163) · [LMX adapter: archive.lm2:7400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7400)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_245f2256db21757c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7411)

  Z7_FORCE_INLINE static

  **Call shape [`Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7411):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_DecodeSymbol(input_p)
  ```

  **C implementation:** [Ppmd7Dec.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-64)

  Source: [Ppmd7Dec.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=en#line-62) · [Ppmd7.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=en#line-168) · [LMX adapter: archive.lm2:7400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7400)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_85c270961063ece7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L6699)

  **Call shape [`SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L6699):**

  ```lm2
  archive\lzma_sdk\SzAr_DecodeFolder(input_p input_folderIndex input_stream input_startPos input_outBuffer input_outSize input_allocMain)
  ```

  **C implementation:** [7zDec.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zDec.c&lang=en#line-630)

  Source: [7z.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7z.h&lang=en#line-100) · [LMX adapter: archive.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_370a7833effae010).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4755)

  XzDecMt_Decode() SRes: it's combined decoding result. It also is equal to stat->CombinedRes.

  **Call shape [`XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4755):**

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

  Source: [Xz.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-504) · [LMX adapter: archive.lm2:4731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4731) · [Xz.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-527) · [LMX adapter: archive.lm2:4731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-4731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_299ee1d125f40022).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decompress`](../../docs/core_catalog/bindings/archive.lm2#L15937)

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

  **Call shape [`ZSTD_decompress`](../../docs/core_catalog/bindings/archive.lm2#L15937):**

  ```lm2
  archive\zstd\decompress(input_dst input_dstCapacity input_src input_compressedSize)
  ```

  **C implementation:** [zstd.c:44373](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44373)

  Source: [zstd.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-164) · [LMX adapter: archive.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15920) · [zstd.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-173) · [LMX adapter: archive.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15920)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ad16ae631e328c4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:173 (zstd: ZSTD_decompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-173) · [LMX adapter: archive.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15920)

- [`archive\decompressBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4)

  **Call form `ZSTD_decompressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:47985](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-47985)

  Source: [zstd.h:3287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3287) · [LMX description: archives_zstd.lmx:160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3287 (zstd: ZSTD_decompressBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3287) · [LMX description: archives_zstd.lmx:160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-160)

- [`archive\decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15517)

  Same as ZSTD_decompress(), requires an allocated ZSTD_DCtx. Compatible with sticky parameters (see below). The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). See ZSTD_DCtx_refPrefix() for the effect on a referenced prefix.

  **Call shape [`ZSTD_decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15517):**

  ```lm2
  archive\zstd\decompressDCtx(input_dctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:44358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44358)

  Source: [zstd.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-329) · [LMX adapter: archive.lm2:15489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489) · [zstd.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-337) · [LMX adapter: archive.lm2:15489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bfaccc708e5dbecf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:337 (zstd: ZSTD_decompressDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-337) · [LMX adapter: archive.lm2:15489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)

- [`archive\decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14523)

  Zstd supports in-place decompression, where the input and output buffers overlap. In this case, the output buffer must be at least (Margin + Output_Size) bytes large, and the input buffer must be at the end of the output buffer.

  **Result:** The decompression margin or an error that can be checked with ZSTD_isError().

  **Call shape [`ZSTD_decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14523):**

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

  Source: [zstd.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1605) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512) · [zstd.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1628) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e6c5d428dab7e149).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1628 (zstd: ZSTD_decompressionMargin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1628) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

- [`archive\inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L13060)

  strm provides the memory allocation functions and window buffer on input, and provides information on the unused input on return. For Z_DATA_ERROR returns, strm will also provide an error message.

  **Call shape [`inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L13060):**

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

  Source: [infback.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=en#line-164) · [zlib.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1142) · [LMX adapter: archive.lm2:13045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13045)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_57021f75b7730042).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L13040)

  This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits. If the upper value is -1 and the lower value is zero, then inflate() is currently decoding information outside of a block. If the upper value is -1 and the lower value is non-zero, then inflate is in the middle of a stored block, with the lower value equaling the number of bytes from the input remaining to copy.

  **Call shape [`inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L13040):**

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

  Source: [zlib.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1046) · [LMX adapter: archive.lm2:13018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13018) · [zlib.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1073) · [LMX adapter: archive.lm2:13018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13018)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_05da648a2748092c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L13734)

  This function inserts bits in the inflate input stream.

  **Call shape [`inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L13734):**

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

  Source: [zlib.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1017) · [LMX adapter: archive.lm2:13725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13725) · [zlib.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1045) · [LMX adapter: archive.lm2:13725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13725)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b68b4064ff145a96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L13721)

  Returns the sliding dictionary being maintained by inflate. dictLength is set to the number of bytes in the dictionary, and that many bytes are copied to dictionary. dictionary must have enough space, where 32768 bytes is always enough. If inflateGetDictionary() is called with dictionary equal to Z_NULL, then only the dictionary length is returned, and nothing is copied. Similarly, if dictLength is Z_NULL, then it is not set.

  **Call shape [`inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L13721):**

  ```lm2
  archive\zlib\inflateSync(input_strm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inflateGetDictionary returns Z_OK on success, or Z_STREAM_ERROR if the
  stream state is inconsistent.

  </details>

  **C implementation:** [inflate.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1274)

  Source: [zlib.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-940) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675) · [zlib.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-952) · [LMX adapter: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_ee375976dbb4d324).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L13640)

  Returns true if inflate is currently at the end of a block generated by Z_SYNC_FLUSH or Z_FULL_FLUSH. This function is used by one PPP implementation to provide an additional safety check. PPP uses Z_SYNC_FLUSH but removes the length bytes of the resulting empty stored block. When decompressing, PPP checks that at the end of input packet, inflate is waiting for these length bytes.

  **Call shape [`inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L13640):**

  ```lm2
  archive\zlib\inflateSyncPoint(input_arg1)
  ```

  **C implementation:** [inflate.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1338)

  Source: [inflate.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1330) · [zlib.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2045) · [LMX adapter: archive.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13621)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_3278cf11cf1a5cda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L13073)

  **Call shape [`inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L13073):**

  ```lm2
  archive\zlib\inflateUndermine(input_arg1 input_arg2)
  ```

  **C implementation:** [inflate.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1396)

  Source: [zlib.h:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2047) · [LMX adapter: archive.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13065) · [inflate.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9bb0967a4b8064e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L13079)

  **Call shape [`inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L13079):**

  ```lm2
  archive\zlib\inflateValidate(input_arg1 input_arg2)
  ```

  **C implementation:** [inflate.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1411)

  Source: [zlib.h:2048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-2048) · [LMX adapter: archive.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13065) · [inflate.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-1411)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_473ff69ba9e1e63f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\inflate`](../../docs/core_catalog/bindings/archive.lm2#L8868)

  **Call shape [`inflate`](../../docs/core_catalog/bindings/archive.lm2#L8868):**

  ```lm2
  archive\miniz\inflate(input_pStream input_flush)
  ```

  **Implementation in header:** [miniz.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

  Source: [miniz.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cd94906b923cea9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:557 (miniz: inflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-557) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

- [`archive\mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8892)

  with more input data, or with more room in the output buffer (except when using single call decompression, described above).

  **Call shape [`mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8892):**

  ```lm2
  archive\miniz\mz_inflate(input_pStream input_flush)
  ```

  **C implementation:** [miniz.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=en#line-438)

  Source: [miniz.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-435) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847) · [miniz.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-436) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0a7f37cc739377f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [C source: miniz.h:436 (miniz: mz_inflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=en#line-436) · [LMX adapter: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8847)

- [`archive\tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L10042)

  This is a universal API, i.e. it can be used as a building block to build any desired higher level decompression API. In the limit case, it can be called once per every byte input or output.

  **Call shape [`tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L10042):**

  ```lm2
  archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
  ```

  **C implementation:** [miniz_tinfl.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-187)

  Source: [miniz_tinfl.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-103) · [LMX adapter: archive.lm2:10021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10021) · [miniz_tinfl.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-104) · [LMX adapter: archive.lm2:10021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10021)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_226335b40e2a1184).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8770)

  **Call shape [`tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8770):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **C implementation:** [miniz_tinfl.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-729)

  Source: [miniz_tinfl.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-42) · [LMX adapter: archive.lm2:8755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8755)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b0f0f190f13e9c21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8820)

  The caller must call mz_free() on the returned block when it's no longer needed.

  **Call shape [`tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8820):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Higher level helper functions.

  </details>

  **C implementation:** [miniz_tinfl.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-682)

  Source: [miniz_tinfl.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-681) · [miniz_tinfl.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-31) · [LMX adapter: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8793)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_09ce39c7fe43d743).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9079)

  Returns TINFL_DECOMPRESS_MEM_TO_MEM_FAILED on failure, or the number of bytes written on success.

  **Call shape [`tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9079):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
  ```

  **C implementation:** [miniz_tinfl.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=en#line-720)

  Source: [miniz_tinfl.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-35) · [LMX adapter: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053) · [miniz_tinfl.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=en#line-37) · [LMX adapter: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-9053)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5dc36e2519671f9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Repository: miniz](https://github.com/richgel999/miniz)

- [`archive\zlib\inflate`](../../docs/core_catalog/bindings/archive.lm2#L13115)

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

  **Call shape [`inflate`](../../docs/core_catalog/bindings/archive.lm2#L13115):**

  ```lm2
  archive\zlib\inflate(input_strm input_flush)
  ```

  <a id="worked-capi_a554bff72fc1c357"></a>
  **LMX example · `inflate`**

  Compare the result of `inflate` with a reference value `expected` of the same type.

  ```lm2
  int: observed := archive\zlib\inflate(strm flush), matches := observed = expected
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

  Source: [inflate.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=en#line-400) · [zlib.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-381) · [LMX adapter: archive.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-13083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a554bff72fc1c357).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Deflate](https://en.wikipedia.org/wiki/Deflate) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

- [`archive\LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L6723)

  LzmaUncompress -------------- In: dest - output data buffer destLen - output data buffer size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size

  **Result:** SZ_OK                - OK
  SZ_ERROR_DATA        - Data error
  SZ_ERROR_MEM         - Memory allocation arror
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF   - it needs more bytes in input buffer (src)

  **Call shape [`LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L6723):**

  ```lm2
  archive\lzma_sdk\LzmaUncompress(input_dest input_destLen input_src input_srcLen input_props input_propsSize)
  ```

  Source: [LzmaLib.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-114) · [LMX adapter: archive.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6704) · [LzmaLib.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=en#line-133) · [LMX adapter: archive.lm2:6704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6704)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2c17b07ecf284df4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
