# Audio

Audio — the cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 and TinySoundFont libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A PCM frame contains one sample per channel. Sample format, channel count and sample rate define the audio representation; format conversion, resampling and mixing perform distinct tasks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_wav.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2886) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| jo_mp1 | [Help](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_jo_mp1.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40053) | MPEG Layer I audio decoding. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L58342) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Related groups

- [Signal processing](audio-dsp.en.md) — `audio\dsp`.
- [Data over audio](audio-modem.en.md) — `audio\modem`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Devices and streams](audio--devices.en.md) | 89 |
| [Audio engine and processing graph](audio--engine.en.md) | 83 |
| [Files, containers and seeking](audio--files.en.md) | 61 |
| [Reading and decoding](audio--decoding.en.md) | 143 |
| [Buffers and data sources](audio--buffers.en.md) | 146 |
| [Sample formats and channels](audio--conversion.en.md) | 91 |
| [Filters and effects](audio--filters.en.md) | 159 |
| [Synthesis and instruments](audio--synthesis.en.md) | 78 |
| [Spatial audio](audio--spatial.en.md) | 136 |
| [Playback and sound control](audio--sound.en.md) | 126 |
| [Memory, synchronization and diagnostics](audio--utilities.en.md) | 66 |

## Contents

- [Writing and encoding](#purpose-encoding)
- [Resampling](#purpose-resampling)
- [Mixing and sample processing](#purpose-mixing)

<a id="purpose-encoding"></a>
## Writing and encoding

An encoder accepts PCM in the agreed format and writes a stream or container. Closing the object at the end of recording allows container metadata to be finalized.

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `pEncoder` | Open encoder or WAV-file state, retained between writes. |
| `pFormat`, `pConfig` | Encoded-stream format: encoding, channels, sample rate and bit depth. |
| `filename`, `pFilePath`, `pVFS`, `onWrite`, `onSeek`, `pUserData` | File, virtual I/O or write/seek callbacks with user data. |
| `pData`, `framesToWrite`, `totalSampleCount`, `totalPCMFrameCount` | `pData` is the data to write; `framesToWrite` and `totalPCMFrameCount` count frames, while `totalSampleCount` counts individual samples across all channels. |
| `ppData`, `pDataSize` | Memory writers return the encoded buffer address and size here. |
| `pMetadata`, `metadataCount` | WAV metadata array and its element count. |

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3498)

  Helper for initializing a wave file for writing using stdio.

  **Call shape [`drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3498):**

  ```lm2
  audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
  objects because the operating system may restrict the number of file handles an application can have open at
  any given time.

  </details>

  **Implementation in header:** [dr_wav.h:5581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5581)

  Source: [dr_wav.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1255) · [dr_wav.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_db60c6ab041f16ff).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_write](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)

- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3481)

  **Call shape [`drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3481):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5586)

  Source: [dr_wav.h:1263](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ac9ae8dcf2e64baf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_write_sequential](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)

- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3464)

  **Call shape [`drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3464):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5591)

  Source: [dr_wav.h:1264](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_12e57dc248a5d080).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_write_sequential_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)

- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3623)

  **Call shape [`drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3623):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5611)

  Source: [dr_wav.h:1267](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1d82ea451ad3ce6c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_write_sequential_pcm_frames_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)

- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3640)

  **Call shape [`drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3640):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5606)

  Source: [dr_wav.h:1266](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_25c77a1b7346429d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_write_sequential_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)

- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3656)

  **Call shape [`drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3656):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5601)

  Source: [dr_wav.h:1265](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0b03cdc1bd25015b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_write_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)

- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L4212)

  Helper for initializing a writer which outputs data to a memory buffer.

  **Call shape [`drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L4212):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dr_wav will manage the memory allocations, however it is up to the caller to free the data with drwav_free().

  The buffer will remain allocated even after drwav_uninit() is called. The buffer should not be considered valid
  until after drwav_uninit() has been called.

  </details>

  **Implementation in header:** [dr_wav.h:5821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5821)

  Source: [dr_wav.h:1282](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1282) · [dr_wav.h:1290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f98514bfe0f9373f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_memory_write](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290)

  <a id="scenario-more_systems_wav_memory"></a>
  **Write and read four WAV samples**

  Create a mono WAV in memory at 8000 samples per second with 16-bit samples. Closing the writer completes the container header.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_dr_wav.lm2"

  MoreSystemsWavMemory:
      return: int
      run:
          audio\dr_wav\drwav: writer
          audio\dr_wav\drwav: reader
          DrWavNative\Format: format
          format\container := DrWavNative\drwav_container_riff()
          format\format := DrWavNative\DR_WAVE_FORMAT_PCM()
          format\channels := 1
          format\sampleRate := 8000
          format\bitsPerSample := 16
          []short: samples [-1000 0 1000 2000]
          [4]short: restored
          @: bytes 0
          size_t: size 0
          Standard\assert(audio\dr_wav\drwav_init_memory_write(@writer @bytes @size @format 0))
          Standard\assert(audio\dr_wav\drwav_write_pcm_frames(@writer 4 @samples[0]) = 4)
          Standard\assert(audio\dr_wav\drwav_uninit(@writer) = DrWavNative\DRWAV_SUCCESS())
          Standard\assert(audio\dr_wav\drwav_init_memory(@reader bytes size 0))
          Standard\assert(reader\channels = 1 && reader\sampleRate = 8000 && reader\totalPCMFrameCount = 4)
          Standard\assert(audio\dr_wav\drwav_read_pcm_frames_s16(@reader 4 @restored[0]) = 4)
          Standard\assert(Standard\memcmp(@samples[0] @restored[0] 8) = 0)
          Standard\assert(audio\dr_wav\drwav_uninit(@reader) = DrWavNative\DRWAV_SUCCESS())
          audio\dr_wav\drwav_free(bytes 0)
          Standard\puts("WAV: 8000 Hz mono, 4 samples preserved")
          return: 0
  ```

  The reader sees one channel and four samples; −1000, 0, 1000 and 2000 are preserved exactly. Release the reader and its backing buffer separately.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.lm3&lang=en&ref=main#line-1)

- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4193)

  **Call shape [`drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4193):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5826)

  Source: [dr_wav.h:1291](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291) · [dr_wav.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1287)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_73d71d2acb2d9525).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_memory_write_sequential](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291)

- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4174)

  **Call shape [`drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4174):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5831)

  Source: [dr_wav.h:1292](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292) · [dr_wav.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1287)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_7ab3db6729362b0e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_memory_write_sequential_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292)

- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L4129)

  Initializes a pre-allocated drwav object for writing.

  **Call shape [`drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L4129):**

  ```lm2
  audio\dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  onWrite               [in]           The function to call when data needs to be written.
  onSeek                [in]           The function to call when the write position needs to move.
  pUserData             [in, optional] A pointer to application defined data that will be passed to onWrite and onSeek.
  metadata, numMetadata [in, optional] An array of metadata objects that should be written to the file. The array is not edited. You are responsible for this metadata memory and it must maintain valid until drwav_uninit() is called.

  Returns true if successful; false otherwise.

  Close the writer with drwav_uninit().

  This is the lowest level function for initializing a WAV file. You can also use drwav_init_file_write() and drwav_init_memory_write()
  to open the stream from a file or from a block of memory respectively.

  If the total sample count is known, you can use drwav_init_write_sequential(). This avoids the need for dr_wav to perform
  a post-processing step for storing the total sample count and the size of the data chunk which requires a backwards seek.

  See also: drwav_init_file_write(), drwav_init_memory_write(), drwav_uninit()

  </details>

  **Implementation in header:** [dr_wav.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4778)

  Source: [dr_wav.h:1000](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1000) · [dr_wav.h:1020](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1f882198d69d8dd6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_write](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)

- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4084)

  **Call shape [`drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4084):**

  ```lm2
  audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4787)

  Source: [dr_wav.h:1021](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4a9606290c578405).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_write_sequential](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)

- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4065)

  **Call shape [`drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4065):**

  ```lm2
  audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4796)

  Source: [dr_wav.h:1022](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5d348bbd54e12a2c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_write_sequential_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)

- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4108)

  **Call shape [`drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4108):**

  ```lm2
  audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
  ```

  **Implementation in header:** [dr_wav.h:4805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4805)

  Source: [dr_wav.h:1023](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_645be2f8bc53cf30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_write_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)

- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3382)

  Utility function to determine the target size of the entire data to be written (including all headers and chunks).

  **Call shape [`drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3382):**

  ```lm2
  audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
  ```

  <a id="worked-capi_e05e581e04562fc8"></a>
  **LMX example · `drwav_target_write_size_bytes`**

  Collect the inputs of `drwav_target_write_size_bytes` in one method description.

  ```lm2
  ReadDrwavTargetWriteSizeBytes:
      @audio\dr_wav\const_drwav_data_format: pFormat
      audio\dr_wav\drwav_uint64: totalFrameCount
      @audio\dr_wav\drwav_metadata: pMetadata
      audio\dr_wav\drwav_uint32: metadataCount
      return: audio\dr_wav\drwav_uint64
      run:
          return: audio\dr_wav\drwav_target_write_size_bytes(pFormat totalFrameCount pMetadata metadataCount)
  ```

  Calling `run` yields a `drwav_uint64` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Returns the target size in bytes.

  The metadata argument can be NULL meaning no metadata exists.

  Useful if the application needs to know the size to allocate.

  Only writing to the RIFF chunk and one data chunk is currently supported.

  See also: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

  </details>

  **Implementation in header:** [dr_wav.h:4818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4818)

  Source: [dr_wav.h:1025](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1025) · [dr_wav.h:1038](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_e05e581e04562fc8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_target_write_size_bytes](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)

- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3753)

  Writes PCM frames.

  **Call shape [`drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3753):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the number of PCM frames written.

  Input samples need to be in native-endian byte order. On big-endian architectures the input data will be converted to
  little-endian. Use drwav_write_raw() to write raw audio data without performing any conversion.

  </details>

  **Implementation in header:** [dr_wav.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6413)

  Source: [dr_wav.h:1115](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1115) · [dr_wav.h:1123](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0e5eff81e939f0e6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_write_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)

- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3760)

  **Call shape [`drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3760):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
  ```

  **Implementation in header:** [dr_wav.h:6354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6354)

  Source: [dr_wav.h:1125](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_938b48c63c9d3c39).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_write_pcm_frames_be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)

- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3767)

  **Call shape [`drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3767):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
  ```

  **Implementation in header:** [dr_wav.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6316)

  Source: [dr_wav.h:1124](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1ca2b78155888432).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_write_pcm_frames_le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)

- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L4227)

  Writes raw audio data.

  **Call shape [`drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L4227):**

  ```lm2
  audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the number of bytes actually written. If this differs from bytesToWrite, it indicates an error.

  </details>

  **Implementation in header:** [dr_wav.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6287)

  Source: [dr_wav.h:1108](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1108) · [dr_wav.h:1113](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_235f8ad2d7519af8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_write_raw](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)

- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L40072)

  public domain Simple, Minimalistic MPEG Layer 1 decoder - http://jonolick.com

  **Call shape [`jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L40072):**

  ```lm2
  audio\jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Revision History:
  1.00 (2014-26-1) Initial release.

  Basic usage:
  int hz, channels, outputSize;
  short *output;
  jo_read_mp1(input, inputSize, output, outputSize, hz, channels);
  // Do something with the data here
  free(output);

  </details>

  Source: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_mp1.md#method-capi_dd7db9a5c2d6654c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MPEG-1 Audio Layer I](https://en.wikipedia.org/wiki/MPEG-1_Audio_Layer_I) · [Author's source: jo_mp1](https://www.jonolick.com/code.html)

  <a id="scenario-more_systems_mp1_silent_frame"></a>
  **Decode a silent MPEG Layer I frame**

  Supply a short MPEG-1 Layer I frame with zero bit allocations across frequency bands. It decodes to silence in two channels.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp1SilentFrame:
      return: int
      run:
          [136]uchar: frame
          Standard\memset(@frame[0] 0 136)
          frame[0] := 0xff
          frame[1] := 0xff
          frame[2] := 0x40
          @short: pcm 0
          int: count 0
          int: rate 0
          int: channels 0
          Standard\assert(audio\jo_mp1\jo_read_mp1(@frame[0] 136 @pcm @count @rate @channels))
          Standard\assert(pcm != 0 && count = 768 && rate = 44100 && channels = 2)
          int: i 0
          while: i < count
              Standard\assert(pcm[i] = 0)
              i += 1
          Standard\free(pcm)
          Standard\puts("MPEG Layer I: 384 silent stereo samples at 44100 Hz")
          return: 0
  ```

  The result contains 768 PCM values: 384 per channel at 44100 Hz. Every value is zero, and the application frees the returned buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.lm3&lang=en&ref=main#line-1)

- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43364)

  **Upstream usage excerpt:**

  ```c
  if (argc < 2) {
      printf("No output file.\n");
      return -1;
  }

  encoderConfig = ma_encoder_config_init(ma_encoding_format_wav, ma_format_f32, 2, 44100);

  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43364):**

  ```lm2
  audio\miniaudio\ma_encoder_config_init(input_encodingFormat input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:68156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68156)

  Source: [miniaudio.h:10152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10152) · [simple_capture.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c462d4b4d607406a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43348)

  **Call shape [`ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43348):**

  ```lm2
  audio\miniaudio\ma_encoder_init(input_onWrite input_onSeek input_pUserData input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68315)

  Source: [miniaudio.h:10174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10174) · [miniaudio.h:68315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68315)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_524ec0ed4037943c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L43124)

  **Upstream usage excerpt:**

  ```c
      return -1;
  }

  encoderConfig = ma_encoder_config_init(ma_encoding_format_wav, ma_format_f32, 2, 44100);

  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  deviceConfig.capture.format   = encoder.config.format;
  deviceConfig.capture.channels = encoder.config.channels;
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L43124):**

  ```lm2
  audio\miniaudio\ma_encoder_init_file(input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68305)

  Source: [miniaudio.h:10177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10177) · [simple_capture.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4660b8065af5f0f4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43296)

  **Call shape [`ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43296):**

  ```lm2
  audio\miniaudio\ma_encoder_init_file_w(input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68310)

  Source: [miniaudio.h:10178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10178) · [miniaudio.h:10150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0ee9436be6e1bd6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52123)

  **Call shape [`ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52123):**

  ```lm2
  audio\miniaudio\ma_encoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68249)

  Source: [miniaudio.h:10175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10175) · [miniaudio.h:10150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_10b00baaa6cc6101).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52216)

  **Call shape [`ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52216):**

  ```lm2
  audio\miniaudio\ma_encoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68277)

  Source: [miniaudio.h:10176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10176) · [miniaudio.h:10150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_59bdb2bdf02bd592).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53952)

  **Upstream usage excerpt:**

  ```c

      printf("Press Enter to stop recording...\n");
      getchar();

      ma_device_uninit(&device);
      ma_encoder_uninit(&encoder);

      return 0;
  }
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53952):**

  ```lm2
  audio\miniaudio\ma_encoder_uninit(input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68328)

  Source: [miniaudio.h:10179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10179) · [simple_capture.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_35d82a9322ae4866).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48052)

  **Upstream usage excerpt:**

  ```c
  #include <stdlib.h>
  #include <stdio.h>

  void data_callback(ma_device* pDevice, void* pOutput, const void* pInput, ma_uint32 frameCount)
  {
      ma_encoder_write_pcm_frames((ma_encoder*)pDevice->pUserData, pInput, frameCount, NULL);

      (void)pOutput;
  }

  int main(int argc, char** argv)
  {
      ma_result result;
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48052):**

  ```lm2
  audio\miniaudio\ma_encoder_write_pcm_frames(input_pEncoder input_pFramesIn input_frameCount input_pFramesWritten)
  ```

  **Implementation in header:** [miniaudio.h:68346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68346)

  Source: [miniaudio.h:10180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10180) · [simple_capture.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcd35321e2d25b42).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50242)

  Does not copy. Increments the reference count if already exists and returns MA_SUCCESS.

  **Call shape [`ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50242):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_encoded_data(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:71995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71995)

  Source: [miniaudio.h:10566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10566) · [miniaudio.h:71995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L71995)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2c544d5b2586ba60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50391)

  **Call shape [`ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50391):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_encoded_data_w(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:72000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72000)

  Source: [miniaudio.h:10567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10567) · [miniaudio.h:72000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L72000)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_653d9258995cd470).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="example-capi_dd7db9a5c2d6654c"></a>
### LMX example · `jo_read_mp1`

The first bytes `FF F0` look like a possible audio frame. Follow them with six zero bytes. Supply a null sample pointer slot and space for count, rate and channels.

```lm2
CheckAudioHeader:
    const_void_ptr: data
    @@short: samples
    @int: sampleCount
    @int: rate
    @int: channels
    return: native_bool
    run:
        int: length 8
        return: audio\jo_mp1\jo_read_mp1(data length samples sampleCount rate channels)
```

The decoder rejects the Layer I header and clears the sample count. The first two bytes alone cannot identify a frame.

[`jo_read_mp1`](../../docs/core_catalog/bindings/help/media_jo_mp1.md#method-capi_dd7db9a5c2d6654c) · [Reference inputs](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L72) · [Call check](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L96)

**Practical examples**

- [Decode a silent MPEG Layer I frame](../../docs/core_catalog/bindings/help/media_jo_mp1.md#scenario-more_systems_mp1_silent_frame)

<a id="purpose-resampling"></a>
## Resampling

Output-frame count depends on the rate ratio and converter state. Send successive blocks to the same object and use its reported input and output counts.

| Arguments | Meaning and use |
| --- | --- |
| `pResampler` | Resampler state, retaining processing history between blocks. |
| `format`, `channels`, `sampleRateIn`, `sampleRateOut` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `pFramesIn`, `pFramesOut` | Input and output PCM buffers. |
| `pFrameCountIn`, `pFrameCountOut` | On input, available/requested frames; on return, input frames consumed and output frames written. |
| `sampleRateIn`, `sampleRateOut`, `ratioInOut`, `ratio` | The rate ratio is input/output; sample rates are in Hz. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43750)

  **Call shape [`ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43750):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut)
  ```

  **Implementation in header:** [miniaudio.h:53231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53231)

  Source: [miniaudio.h:5344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5344) · [miniaudio.h:53231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53231)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1be87b142de3cba9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45854)

  **Call shape [`ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45854):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:53974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53974)

  Source: [miniaudio.h:5380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5380) · [miniaudio.h:53974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53974)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6659fefcdc2154da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45839)

  **Call shape [`ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45839):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:53391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53391)

  Source: [miniaudio.h:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5370) · [miniaudio.h:5342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5342)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c62b3dbed2afdd3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L52884)

  **Call shape [`ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L52884):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_input_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53925)

  Source: [miniaudio.h:5377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5377) · [miniaudio.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bfe75c6915dcdd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L52890)

  **Call shape [`ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L52890):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_output_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53934)

  Source: [miniaudio.h:5378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5378) · [miniaudio.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_adca8339abdfb5a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45868)

  **Call shape [`ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45868):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:53943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53943)

  Source: [miniaudio.h:5379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5379) · [miniaudio.h:53943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53943)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f97a37658c0588b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L45826)

  **Call shape [`ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L45826):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53453)

  Source: [miniaudio.h:5372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5372) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f022f827b984079c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45809)

  **Call shape [`ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45809):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53412)

  Source: [miniaudio.h:5371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5371) · [miniaudio.h:5342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5342)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e91aed1b48bb58c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48894)

  **Call shape [`ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48894):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  **Implementation in header:** [miniaudio.h:53877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53877)

  Source: [miniaudio.h:5374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5374) · [miniaudio.h:53877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea312ef205935c8a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54155)

  **Call shape [`ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54155):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_reset(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54019)

  Source: [miniaudio.h:5381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5381) · [miniaudio.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b94fe320c51618e3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48922)

  **Call shape [`ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L48922):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  **Implementation in header:** [miniaudio.h:53895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53895)

  Source: [miniaudio.h:5375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5375) · [miniaudio.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_03c6b49554340640).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L48907)

  **Call shape [`ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L48907):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_set_rate_ratio(input_pResampler input_ratioInOut)
  ```

  **Implementation in header:** [miniaudio.h:53900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53900)

  Source: [miniaudio.h:5376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5376) · [miniaudio.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1ad8b2ffdb94285a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48935)

  **Call shape [`ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48935):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:53483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53483)

  Source: [miniaudio.h:5373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5373) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f86fafe8f5adde4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43768)

  **Call shape [`ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43768):**

  ```lm2
  audio\miniaudio\ma_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut input_algorithm)
  ```

  **Implementation in header:** [miniaudio.h:54166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54166)

  Source: [miniaudio.h:5422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5422) · [miniaudio.h:54166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L54166)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcea6d6f3f96f5c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46484)

  Calculates the number of whole output frames that would be output after fully reading and consuming the specified number of input frames.

  **Call shape [`ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46484):**

  ```lm2
  audio\miniaudio\ma_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:54444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54444)

  Source: [miniaudio.h:5512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5512) · [miniaudio.h:5516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5516)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67658b1c30acad7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46467)

  **Call shape [`ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46467):**

  ```lm2
  audio\miniaudio\ma_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:54213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54213)

  Source: [miniaudio.h:5443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5443) · [miniaudio.h:5407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5407)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_43b92ca383424341).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L53084)

  Retrieves the latency introduced by the resampler in input frames.

  **Call shape [`ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L53084):**

  ```lm2
  audio\miniaudio\ma_resampler_get_input_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54399)

  Source: [miniaudio.h:5493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5493) · [miniaudio.h:5496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5496)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ed4d83d5acaf8664).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L53091)

  Retrieves the latency introduced by the resampler in output frames.

  **Call shape [`ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L53091):**

  ```lm2
  audio\miniaudio\ma_resampler_get_output_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54412)

  Source: [miniaudio.h:5498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5498) · [miniaudio.h:5501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5501)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c78ea22a24b5b883).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46500)

  Calculates the number of whole input frames that would need to be read from the client in order to output the specified number of output frames.

  **Call shape [`ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46500):**

  ```lm2
  audio\miniaudio\ma_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned value does not include cached input frames. It only returns the number of extra frames that would need to be
  read from the input buffer in order to output the specified number of output frames.

  </details>

  **Implementation in header:** [miniaudio.h:54425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54425)

  Source: [miniaudio.h:5503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5503) · [miniaudio.h:5510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5510)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f94ee09d2d4a951).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L46454)

  Initializes a new resampler object from a config.

  **Call shape [`ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L46454):**

  ```lm2
  audio\miniaudio\ma_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54283)

  Source: [miniaudio.h:5446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5446) · [miniaudio.h:5449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d4fa413603dc733).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46436)

  **Call shape [`ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46436):**

  ```lm2
  audio\miniaudio\ma_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54246)

  Source: [miniaudio.h:5444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5444) · [miniaudio.h:5407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5407)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9f70c34483cd0408).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50127)

  Converts the given input data.

  **Call shape [`ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50127):**

  ```lm2
  audio\miniaudio\ma_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Both the input and output frames must be in the format specified in the config when the resampler was initialized.

  On input, [pFrameCountOut] contains the number of output frames to process. On output it contains the number of output frames that
  were actually processed, which may be less than the requested amount which will happen if there's not enough input data. You can use
  ma_resampler_get_expected_output_frame_count() to know how many output frames will be processed for a given number of input frames.

  On input, [pFrameCountIn] contains the number of input frames contained in [pFramesIn]. On output it contains the number of whole
  input frames that were actually processed. You can use ma_resampler_get_required_input_frame_count() to know how many input frames
  you should provide for a given number of output frames. [pFramesIn] can be NULL, in which case zeroes will be used instead.

  If [pFramesOut] is NULL, a seek is performed. In this case, if [pFrameCountOut] is not NULL it will seek by the specified number of
  output frames. Otherwise, if [pFramesCountOut] is NULL and [pFrameCountIn] is not NULL, it will seek by the specified number of input
  frames. When seeking, [pFramesIn] is allowed to NULL, in which case the internal timing state will be updated, but no input will be
  processed. In this case, any internal filter state will be updated as if zeroes were passed in.

  It is an error for [pFramesOut] to be non-NULL and [pFrameCountOut] to be NULL.

  It is an error for both [pFrameCountOut] and [pFrameCountIn] to be NULL.

  </details>

  **Implementation in header:** [miniaudio.h:54330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54330)

  Source: [miniaudio.h:5456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5456) · [miniaudio.h:5478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e79ef21c7cf97927).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54417)

  Resets the resampler's timer and clears its internal cache.

  **Call shape [`ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54417):**

  ```lm2
  audio\miniaudio\ma_resampler_reset(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54463)

  Source: [miniaudio.h:5518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5518) · [miniaudio.h:5521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5521)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0ba31fea64839502).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L50157)

  Sets the input and output sample rate.

  **Call shape [`ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L50157):**

  ```lm2
  audio\miniaudio\ma_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  **Implementation in header:** [miniaudio.h:54347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54347)

  Source: [miniaudio.h:5481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5481) · [miniaudio.h:5484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b63a02a194b39bff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L50141)

  Sets the input and output sample rate as a ratio.

  **Call shape [`ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L50141):**

  ```lm2
  audio\miniaudio\ma_resampler_set_rate_ratio(input_pResampler input_ratio)
  ```

  <a id="worked-capi_7bac9f5c9d6251d3"></a>
  **LMX example · `ma_resampler_set_rate_ratio`**

  Raise the sample rate from 24 to 48 kHz. A variable-rate resampler takes the ratio of input to output rates.

  ```lm2
  DoubleRate:
      @audio\miniaudio\ma_resampler: resampler
      return: audio\miniaudio\ma_result
      run:
          float: ratio 0.5
          return: audio\miniaudio\ma_resampler_set_rate_ratio(resampler ratio)
  ```

  The ratio is 0.5. Status 0 means the new setting was accepted.

  <details>
  <summary>Details from the library documentation</summary>

  The ration is in/out.

  </details>

  **Implementation in header:** [miniaudio.h:54374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54374)

  Source: [miniaudio.h:5486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5486) · [miniaudio.h:5491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5491)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7bac9f5c9d6251d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50171)

  Uninitializes a resampler.

  **Call shape [`ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50171):**

  ```lm2
  audio\miniaudio\ma_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:54313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54313)

  Source: [miniaudio.h:5451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5451) · [miniaudio.h:5454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5454)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ec0d827a52d55ead).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="purpose-mixing"></a>
## Mixing and sample processing

| Arguments | Meaning and use |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Source and destination buffers; mixing operations add a contribution to existing destination data. |
| `pFrames`, `pSamples` | Data modified in place by scaling operations. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` gives the sample count; `sampleCount`/`count` in sample operations already count individual values. |
| `factor`, `volume` | Amplitude multiplier; `volume` is linear gain. |
| `format`, `len` | Sample format; `SDL_MixAudio` measures `len` in bytes. |

- [`audio\MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L59001)

  Mix audio data in a specified format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L59001):**

  ```lm2
  audio\sdl\MixAudio(input_dst input_src input_format input_len input_volume)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This takes an audio buffer `src` of `len` bytes of `format` data and mixes
  it into `dst`, performing addition, volume adjustment, and overflow
  clipping. The buffer pointed to by `dst` must also be `len` bytes of
  `format` data.

  This is provided for convenience -- you can mix your own audio data.

  Do not use this function for mixing together more than two streams of
  sample data. The output from repeated application of this function may be
  distorted by clipping, because there is no accumulator with greater range
  than the input (not to mention this being an inefficient way of doing it).

  It is a common misconception that this function is required to write audio
  data to an output stream in an audio callback. While you can do that,
  SDL_MixAudio() is really only needed when you're mixing a single audio
  stream with a volume adjustment.

  !!! FIXME: This needs some SIMD magic.
  !!! FIXME: Add fast-path for volume = 1
  !!! FIXME: Use larger scales for 16-bit/32-bit integers

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_mixer.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_mixer.c&lang=en#line-89)

  Source: [SDL_mixer.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/audio/SDL_mixer.c#L85) · [SDL_audio.h:2280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78eeb92716a1c752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_MixAudio](https://wiki.libsdl.org/SDL3/SDL_MixAudio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L58603)

  Set a callback that fires when data is about to be fed to an audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L58603):**

  ```lm2
  audio\sdl\SetAudioPostmixCallback(input_devid input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is useful for accessing the final mix, perhaps for writing a
  visualizer or applying a final effect to the audio data before playback.

  The buffer is the final mix of all bound audio streams on an opened device;
  this callback will fire regularly for any device that is both opened and
  unpaused. If there is no new data to mix, either because no streams are
  bound to the device or all the streams are empty, this callback will still
  fire with the entire buffer set to silence.

  This callback is allowed to make changes to the data; the contents of the
  buffer after this call is what is ultimately passed along to the hardware.

  The callback is always provided the data in float format (values from -1.0f
  to 1.0f), but the number of channels or sample rate may be different than
  the format the app requested when opening the device; SDL might have had to
  manage a conversion behind the scenes, or the playback might have jumped to
  new physical hardware when a system default changed, etc. These details may
  change between calls. Accordingly, the size of the buffer might change
  between calls as well.

  This callback can run at any time, and from any thread; if you need to
  serialize access to your app's data, you should provide and use a mutex or
  other synchronization device.

  All of this to say: there are specific needs this callback can fulfill, but
  it is not the simplest interface. Apps should generally provide audio in
  their preferred format through an SDL_AudioStream and let SDL handle the
  difference.

  This function is extremely time-sensitive; the callback should do the least
  amount of work possible and return as quickly as it can. The longer the
  callback runs, the higher the risk of audio dropouts or other problems.

  This function will block until the audio device is in between iterations,
  so any existing callback that might be running will finish before this
  function sets the new callback and returns.

  Setting a NULL callback function disables any previously-set callback.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_audio.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2025)

  Source: [SDL_audio.h:2109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2109) · [SDL_audio.h:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc01db9371e6d00e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioPostmixCallback](https://wiki.libsdl.org/SDL3/SDL_SetAudioPostmixCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46936)

  **Call shape [`ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46936):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_f32(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45011)

  Source: [miniaudio.h:9821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9821) · [miniaudio.h:45011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45011)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d43348afe84bdb4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44570)

  **Call shape [`ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44570):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames(input_pFrames input_frameCount input_format input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45079)

  Source: [miniaudio.h:9835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9835) · [miniaudio.h:45079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45079)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14cc1f8f5c86940a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46965)

  **Call shape [`ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46965):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_f32(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45074)

  Source: [miniaudio.h:9834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9834) · [miniaudio.h:45074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45074)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3753f7bef0cfa19e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48690)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48690):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s16(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45059)

  Source: [miniaudio.h:9831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9831) · [miniaudio.h:45059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45059)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_603ba38b863f8013).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44616)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44616):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s24(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45064)

  Source: [miniaudio.h:9832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9832) · [miniaudio.h:45064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45064)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b150a33a179acd2b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48778)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48778):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s32(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45069)

  Source: [miniaudio.h:9833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9833) · [miniaudio.h:45069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45069)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c79cdb2483b5fb2a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L51981)

  **Call shape [`ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L51981):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_u8(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45054)

  Source: [miniaudio.h:9830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9830) · [miniaudio.h:45054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45054)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ddf144c556b157da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48675)

  **Call shape [`ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48675):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s16(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44996)

  Source: [miniaudio.h:9818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9818) · [miniaudio.h:44996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44996)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_727d7114a7d74f59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L44521)

  **Call shape [`ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L44521):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s24(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45001)

  Source: [miniaudio.h:9819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9819) · [miniaudio.h:45001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab32c62af35b320b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48763)

  **Call shape [`ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48763):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s32(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45006)

  Source: [miniaudio.h:9820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9820) · [miniaudio.h:45006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45006)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_902a526673bc909a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L51966)

  **Call shape [`ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L51966):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_u8(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44991)

  Source: [miniaudio.h:9817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9817) · [miniaudio.h:44991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44991)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31d31c7548cc3972).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L46983)

  Blends two frames in floating point format.

  **Call shape [`ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L46983):**

  ```lm2
  audio\miniaudio\ma_blend_f32(input_pOut input_pInA input_pInB input_factor input_channels)
  ```

  **Implementation in header:** [miniaudio.h:59298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59298)

  Source: [miniaudio.h:6157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6157) · [miniaudio.h:6160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6160)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_586cf5ba156efaab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44394)

  **Call shape [`ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44394):**

  ```lm2
  audio\miniaudio\ma_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:44879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44879)

  Source: [miniaudio.h:9804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9804) · [miniaudio.h:44879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44879)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9107af57f57c7c8c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46842)

  **Call shape [`ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46842):**

  ```lm2
  audio\miniaudio\ma_clip_samples_f32(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44867)

  Source: [miniaudio.h:9803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9803) · [miniaudio.h:44867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44867)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4c4a206edcb7e00d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48735)

  **Call shape [`ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48735):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s16(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44828)

  Source: [miniaudio.h:9800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9800) · [miniaudio.h:44828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44828)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94c816095de7c9b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52023)

  **Call shape [`ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52023):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s24(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44840)

  Source: [miniaudio.h:9801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9801) · [miniaudio.h:44840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44840)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e3bd1fae92bed93a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48823)

  **Call shape [`ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48823):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s32(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44855)

  Source: [miniaudio.h:9802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9802) · [miniaudio.h:44855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09cb3c8ac1562c69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L51995)

  Clips samples.

  **Call shape [`ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L51995):**

  ```lm2
  audio\miniaudio\ma_clip_samples_u8(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44816)

  Source: [miniaudio.h:9796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9796) · [miniaudio.h:9799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9799)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93e3862c9610d938).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44413)

  **Call shape [`ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44413):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45206)

  Source: [miniaudio.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9845) · [miniaudio.h:45206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f4e883192ff7eaef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46857)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46857):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_f32(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45192)

  Source: [miniaudio.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9844) · [miniaudio.h:45192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45192)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dd209c95ccc54634).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48750)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48750):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s16(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45144)

  Source: [miniaudio.h:9841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9841) · [miniaudio.h:45144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45144)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa285b57a26604bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52038)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52038):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s24(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45159)

  Source: [miniaudio.h:9842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9842) · [miniaudio.h:45159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45159)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_837397fd49653331).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48838)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48838):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s32(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45177)

  Source: [miniaudio.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9843) · [miniaudio.h:45177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45177)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_094da7026c3d49b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L52010)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L52010):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_u8(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45129)

  Source: [miniaudio.h:9840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9840) · [miniaudio.h:45129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_753e34169361abb8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46871)

  **Call shape [`ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46871):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_f32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44967)

  Source: [miniaudio.h:9815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9815) · [miniaudio.h:44967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44967)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb8e7c7639776047).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44431)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44431):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames(input_pFramesOut input_pFramesIn input_frameCount input_format input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45041)

  Source: [miniaudio.h:9828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9828) · [miniaudio.h:45041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45041)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dbe1122eced36b96).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46906)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46906):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45036)

  Source: [miniaudio.h:9827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9827) · [miniaudio.h:45036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45036)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_70eae880bfc2ce5f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48722)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48722):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s16(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45021)

  Source: [miniaudio.h:9824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9824) · [miniaudio.h:45021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45021)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9311eb08f9a711d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44448)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44448):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s24(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45026)

  Source: [miniaudio.h:9825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9825) · [miniaudio.h:45026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45026)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eae510c4a937770c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48810)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48810):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45031)

  Source: [miniaudio.h:9826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9826) · [miniaudio.h:45031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45031)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_90320e5f61aa2404).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L52071)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L52071):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_u8(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45016)

  Source: [miniaudio.h:9823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9823) · [miniaudio.h:45016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45016)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b771e7100d770c2d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46923)

  **Call shape [`ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46923):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_per_channel_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_pChannelGains)
  ```

  **Implementation in header:** [miniaudio.h:45085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45085)

  Source: [miniaudio.h:9837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9837) · [miniaudio.h:45085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45085)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f177fab305a0ece5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48705)

  **Call shape [`ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48705):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s16(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44916)

  Source: [miniaudio.h:9812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9812) · [miniaudio.h:44916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44916)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e1221a49b9513ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L44191)

  **Call shape [`ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L44191):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s24(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44929)

  Source: [miniaudio.h:9813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9813) · [miniaudio.h:44929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44929)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cd1ebe088c75e6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48793)

  **Call shape [`ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48793):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44954)

  Source: [miniaudio.h:9814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9814) · [miniaudio.h:44954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44954)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d78417b00194e725).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L52054)

  Helper for applying a volume factor to samples.

  **Call shape [`ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L52054):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_u8(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the source and destination buffers can be the same, in which case it'll perform the operation in-place.

  </details>

  **Implementation in header:** [miniaudio.h:44903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44903)

  Source: [miniaudio.h:9806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9806) · [miniaudio.h:9811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9811)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d4b1406e10d8546).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44378)

  Copies PCM frames from one buffer to another.

  **Call shape [`ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44378):**

  ```lm2
  audio\miniaudio\ma_copy_pcm_frames(input_dst input_src input_frameCount input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:44783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44783)

  Source: [miniaudio.h:9771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9771) · [miniaudio.h:9774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe4f16c03a247fa1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46890)

  Mixes the specified number of frames in floating point format with a volume factor.

  **Call shape [`ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46890):**

  ```lm2
  audio\miniaudio\ma_mix_pcm_frames_f32(input_pDst input_pSrc input_frameCount input_channels input_volume)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will run on an optimized path when the volume is equal to 1.

  </details>

  **Implementation in header:** [miniaudio.h:45246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45246)

  Source: [miniaudio.h:9859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9859) · [miniaudio.h:9864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9864)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1bafa3db98fc3d6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L41176)

  Helper for converting gain in decibels to a linear factor.

  **Call shape [`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L41176):**

  ```lm2
  audio\miniaudio\ma_volume_db_to_linear(input_gain)
  ```

  **Implementation in header:** [miniaudio.h:45240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45240)

  Source: [miniaudio.h:9853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9853) · [miniaudio.h:9856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9856)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a2f8cee60c4d8f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L41166)

  Helper for converting a linear factor to gain in decibels.

  **Call shape [`ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L41166):**

  ```lm2
  audio\miniaudio\ma_volume_linear_to_db(input_factor)
  ```

  <a id="worked-capi_3582f6a73d85fb13"></a>
  **LMX example · `ma_volume_linear_to_db`**

  The signal amplitude has halved. Express the change in decibels.

  ```lm2
  HalfAmplitude:
      return: float
      run:
          float: factor 0.5
          return: audio\miniaudio\ma_volume_linear_to_db(factor)
  ```

  The result is about −6.02 dB. A gain of one would give 0 dB.

  **Implementation in header:** [miniaudio.h:45235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45235)

  Source: [miniaudio.h:9848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9848) · [miniaudio.h:9851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9851)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3582f6a73d85fb13).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### LMX example · `ma_volume_db_to_linear`

A volume control at 0 decibels preserves the source level. Convert it to an amplitude multiplier and apply it to a sample of 0.25.

```lm2
UnchangedSample:
    return: float
    run:
        float: decibels 0.0
        float: gain audio\miniaudio\ma_volume_db_to_linear(decibels)
        return: gain * 0.25
```

The multiplier is 1, so the sample remains 0.25 and the level stays unchanged.

[`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a2f8cee60c4d8f0) · [Reference inputs](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L64)

**Practical examples**

- [Read an audio buffer with looping](../../docs/core_catalog/bindings/help/media_miniaudio.md#scenario-more_systems_audio_buffer_loop)
