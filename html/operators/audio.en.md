# Audio

Audio — the cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 and TinySoundFont libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A PCM frame contains one sample per channel. Sample format, channel count and sample rate define the audio representation; format conversion, resampling and mixing perform distinct tasks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_wav.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3016) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| jo_mp1 | [Help](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_jo_mp1.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40540) | MPEG Layer I audio decoding. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L58765) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3659)

  Helper for initializing a wave file for writing using stdio.

  **Call shape [`drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3659):**

  ```lm2
  audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
  objects because the operating system may restrict the number of file handles an application can have open at
  any given time.

  </details>

  **Implementation in header:** [dr_wav.h:5581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5581) · [LMX adapter: audio.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3645)

  Source: [dr_wav.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1255) · [LMX adapter: audio.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3645) · [dr_wav.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1262) · [LMX adapter: audio.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3645)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_db60c6ab041f16ff).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1262 (dr_wav: drwav_init_file_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1262) · [LMX adapter: audio.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3645)

- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3640)

  **Call shape [`drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3640):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5586) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

  Source: [dr_wav.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1263) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ac9ae8dcf2e64baf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1263 (dr_wav: drwav_init_file_write_sequential)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1263) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3620)

  **Call shape [`drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3620):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5591) · [LMX adapter: audio.lm2:3604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3604)

  Source: [dr_wav.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1264) · [LMX adapter: audio.lm2:3604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3604)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_12e57dc248a5d080).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1264 (dr_wav: drwav_init_file_write_sequential_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1264) · [LMX adapter: audio.lm2:3604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3604)

- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3799)

  **Call shape [`drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3799):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5611) · [LMX adapter: audio.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3783)

  Source: [dr_wav.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1267) · [LMX adapter: audio.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3783)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1d82ea451ad3ce6c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1267 (dr_wav: drwav_init_file_write_sequential_pcm_frames_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1267) · [LMX adapter: audio.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3783)

- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3819)

  **Call shape [`drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3819):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5606) · [LMX adapter: audio.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3803)

  Source: [dr_wav.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1266) · [LMX adapter: audio.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3803)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_25c77a1b7346429d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1266 (dr_wav: drwav_init_file_write_sequential_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1266) · [LMX adapter: audio.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3803)

- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3837)

  **Call shape [`drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3837):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5601) · [LMX adapter: audio.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3824)

  Source: [dr_wav.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1265) · [LMX adapter: audio.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3824)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0b03cdc1bd25015b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1265 (dr_wav: drwav_init_file_write_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1265) · [LMX adapter: audio.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3824)

- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L4464)

  Helper for initializing a writer which outputs data to a memory buffer.

  **Call shape [`drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L4464):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dr_wav will manage the memory allocations, however it is up to the caller to free the data with drwav_free().

  The buffer will remain allocated even after drwav_uninit() is called. The buffer should not be considered valid
  until after drwav_uninit() has been called.

  </details>

  **Implementation in header:** [dr_wav.h:5821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5821) · [LMX adapter: audio.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4447)

  Source: [dr_wav.h:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1282) · [LMX adapter: audio.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4447) · [dr_wav.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1290) · [LMX adapter: audio.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4447)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f98514bfe0f9373f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1290 (dr_wav: drwav_init_memory_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1290) · [LMX adapter: audio.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4447)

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
          audio\dr_wav\drwav: writer reader
          DrWavNative\Format: format
          format\container := DrWavNative\drwav_container_riff()
          format\format := DrWavNative\DR_WAVE_FORMAT_PCM()
          format\channels := 1
          format\sampleRate := 8000
          format\bitsPerSample := 16
          []short: samples := [-1000 0 1000 2000]
          [4]short: restored
          @: bytes := 0
          size_t: size := 0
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

- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4442)

  **Call shape [`drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4442):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5826) · [LMX adapter: audio.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4423)

  Source: [dr_wav.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1291) · [LMX adapter: audio.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4423) · [dr_wav.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1287) · [LMX adapter: audio.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_73d71d2acb2d9525).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1291 (dr_wav: drwav_init_memory_write_sequential)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1291) · [LMX adapter: audio.lm2:4423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4423)

- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4419)

  **Call shape [`drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4419):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5831) · [LMX adapter: audio.lm2:4400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4400)

  Source: [dr_wav.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1292) · [LMX adapter: audio.lm2:4400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4400) · [dr_wav.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1287) · [LMX adapter: audio.lm2:4400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4400)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_7ab3db6729362b0e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1292 (dr_wav: drwav_init_memory_write_sequential_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1292) · [LMX adapter: audio.lm2:4400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4400)

- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L4369)

  Initializes a pre-allocated drwav object for writing.

  **Call shape [`drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L4369):**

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

  **Implementation in header:** [dr_wav.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4778) · [LMX adapter: audio.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4349)

  Source: [dr_wav.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1000) · [LMX adapter: audio.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4349) · [dr_wav.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1020) · [LMX adapter: audio.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1f882198d69d8dd6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1020 (dr_wav: drwav_init_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1020) · [LMX adapter: audio.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4349)

- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4315)

  **Call shape [`drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4315):**

  ```lm2
  audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4787) · [LMX adapter: audio.lm2:4296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4296)

  Source: [dr_wav.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1021) · [LMX adapter: audio.lm2:4296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4296)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4a9606290c578405).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1021 (dr_wav: drwav_init_write_sequential)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1021) · [LMX adapter: audio.lm2:4296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4296)

- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4292)

  **Call shape [`drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4292):**

  ```lm2
  audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4796) · [LMX adapter: audio.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4273)

  Source: [dr_wav.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1022) · [LMX adapter: audio.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4273)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5d348bbd54e12a2c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1022 (dr_wav: drwav_init_write_sequential_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1022) · [LMX adapter: audio.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4273)

- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4344)

  **Call shape [`drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4344):**

  ```lm2
  audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
  ```

  **Implementation in header:** [dr_wav.h:4805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4805) · [LMX adapter: audio.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4320)

  Source: [dr_wav.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1023) · [LMX adapter: audio.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4320)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_645be2f8bc53cf30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1023 (dr_wav: drwav_init_write_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1023) · [LMX adapter: audio.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4320)

- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3529)

  Utility function to determine the target size of the entire data to be written (including all headers and chunks).

  **Call shape [`drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3529):**

  ```lm2
  audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
  ```

  <a id="worked-capi_e05e581e04562fc8"></a>
  **LMX example · `drwav_target_write_size_bytes`**

  Collect the inputs of `drwav_target_write_size_bytes` in one method description.

  ```lm2
  ReadDrwavTargetWriteSizeBytes:
      const: @audio\dr_wav\drwav_data_format: pFormat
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

  **Implementation in header:** [dr_wav.h:4818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4818) · [LMX adapter: audio.lm2:3513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3513)

  Source: [dr_wav.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1025) · [LMX adapter: audio.lm2:3513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3513) · [dr_wav.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1038) · [LMX adapter: audio.lm2:3513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3513)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_e05e581e04562fc8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1038 (dr_wav: drwav_target_write_size_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1038) · [LMX adapter: audio.lm2:3513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3513)

- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3948)

  Writes PCM frames.

  **Call shape [`drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3948):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the number of PCM frames written.

  Input samples need to be in native-endian byte order. On big-endian architectures the input data will be converted to
  little-endian. Use drwav_write_raw() to write raw audio data without performing any conversion.

  </details>

  **Implementation in header:** [dr_wav.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6413) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

  Source: [dr_wav.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1115) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936) · [dr_wav.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1123) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0e5eff81e939f0e6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1123 (dr_wav: drwav_write_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1123) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3957)

  **Call shape [`drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3957):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
  ```

  **Implementation in header:** [dr_wav.h:6354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6354) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

  Source: [dr_wav.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1125) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_938b48c63c9d3c39).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1125 (dr_wav: drwav_write_pcm_frames_be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1125) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3966)

  **Call shape [`drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3966):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
  ```

  **Implementation in header:** [dr_wav.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6316) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

  Source: [dr_wav.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1124) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1ca2b78155888432).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1124 (dr_wav: drwav_write_pcm_frames_le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1124) · [LMX adapter: audio.lm2:3936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3936)

- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L4479)

  Writes raw audio data.

  **Call shape [`drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L4479):**

  ```lm2
  audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the number of bytes actually written. If this differs from bytesToWrite, it indicates an error.

  </details>

  **Implementation in header:** [dr_wav.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6287) · [LMX adapter: audio.lm2:4469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4469)

  Source: [dr_wav.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1108) · [LMX adapter: audio.lm2:4469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4469) · [dr_wav.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1113) · [LMX adapter: audio.lm2:4469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4469)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_235f8ad2d7519af8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1113 (dr_wav: drwav_write_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1113) · [LMX adapter: audio.lm2:4469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4469)

- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L40557)

  public domain Simple, Minimalistic MPEG Layer 1 decoder - http://jonolick.com

  **Call shape [`jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L40557):**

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

  Source: [jo_mp1.cpp:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mp1%2Fjo_mp1.cpp&lang=en#line-1) · [jo_mp1.cpp:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mp1%2Fjo_mp1.cpp&lang=en#line-18)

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
          @short: pcm := 0
          int:
              count := 0
              rate := 0
              channels := 0
          Standard\assert(audio\jo_mp1\jo_read_mp1(@frame[0] 136 @pcm @count @rate @channels))
          Standard\assert(pcm != 0 && count = 768 && rate = 44100 && channels = 2)
          int: i := 0
          while: i < count
              Standard\assert(pcm[i] = 0)
              i += 1
          Standard\free(pcm)
          Standard\puts("MPEG Layer I: 384 silent stereo samples at 44100 Hz")
          return: 0
  ```

  The result contains 768 PCM values: 384 per channel at 44100 Hz. Every value is zero, and the application frees the returned buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.lm3&lang=en&ref=main#line-1)

- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43197)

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

  **Call shape [`ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43197):**

  ```lm2
  audio\miniaudio\ma_encoder_config_init(input_encodingFormat input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:68156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68156) · [LMX adapter: audio.lm2:43187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43187)

  Source: [miniaudio.h:10152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10152) · [LMX adapter: audio.lm2:43187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43187) · [simple_capture.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=en#line-36)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c462d4b4d607406a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43182)

  **Call shape [`ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43182):**

  ```lm2
  audio\miniaudio\ma_encoder_init(input_onWrite input_onSeek input_pUserData input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68315) · [LMX adapter: audio.lm2:43167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43167)

  Source: [miniaudio.h:10174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10174) · [LMX adapter: audio.lm2:43167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43167) · [miniaudio.h:68315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68315) · [LMX adapter: audio.lm2:43167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43167)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_524ec0ed4037943c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L42955)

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

  **Call shape [`ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L42955):**

  ```lm2
  audio\miniaudio\ma_encoder_init_file(input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68305) · [LMX adapter: audio.lm2:42944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42944)

  Source: [miniaudio.h:10177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10177) · [LMX adapter: audio.lm2:42944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42944) · [simple_capture.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4660b8065af5f0f4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43128)

  **Call shape [`ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43128):**

  ```lm2
  audio\miniaudio\ma_encoder_init_file_w(input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68310) · [LMX adapter: audio.lm2:43117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43117)

  Source: [miniaudio.h:10178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10178) · [LMX adapter: audio.lm2:43117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43117) · [miniaudio.h:10150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10150) · [LMX adapter: audio.lm2:43117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0ee9436be6e1bd6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52400)

  **Call shape [`ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52400):**

  ```lm2
  audio\miniaudio\ma_encoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68249) · [LMX adapter: audio.lm2:52386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52386)

  Source: [miniaudio.h:10175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10175) · [LMX adapter: audio.lm2:52386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52386) · [miniaudio.h:10150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10150) · [LMX adapter: audio.lm2:52386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52386)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_10b00baaa6cc6101).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52500)

  **Call shape [`ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52500):**

  ```lm2
  audio\miniaudio\ma_encoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68277) · [LMX adapter: audio.lm2:52486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52486)

  Source: [miniaudio.h:10176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10176) · [LMX adapter: audio.lm2:52486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52486) · [miniaudio.h:10150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10150) · [LMX adapter: audio.lm2:52486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52486)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_59bdb2bdf02bd592).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54271)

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

  **Call shape [`ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54271):**

  ```lm2
  audio\miniaudio\ma_encoder_uninit(input_pEncoder)
  ```

  **Implementation in header:** [miniaudio.h:68328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68328) · [LMX adapter: audio.lm2:54266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54266)

  Source: [miniaudio.h:10179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10179) · [LMX adapter: audio.lm2:54266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54266) · [simple_capture.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_35d82a9322ae4866).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48109)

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

  **Call shape [`ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48109):**

  ```lm2
  audio\miniaudio\ma_encoder_write_pcm_frames(input_pEncoder input_pFramesIn input_frameCount input_pFramesWritten)
  ```

  **Implementation in header:** [miniaudio.h:68346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68346) · [LMX adapter: audio.lm2:48097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48097)

  Source: [miniaudio.h:10180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10180) · [LMX adapter: audio.lm2:48097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48097) · [simple_capture.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcd35321e2d25b42).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50463)

  Does not copy. Increments the reference count if already exists and returns MA_SUCCESS.

  **Call shape [`ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50463):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_encoded_data(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:71995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71995) · [LMX adapter: audio.lm2:50449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50449)

  Source: [miniaudio.h:10566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10566) · [LMX adapter: audio.lm2:50449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50449) · [miniaudio.h:71995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71995) · [LMX adapter: audio.lm2:50449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2c544d5b2586ba60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50619)

  **Call shape [`ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50619):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_encoded_data_w(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:72000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72000) · [LMX adapter: audio.lm2:50606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50606)

  Source: [miniaudio.h:10567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10567) · [LMX adapter: audio.lm2:50606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50606) · [miniaudio.h:72000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72000) · [LMX adapter: audio.lm2:50606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50606)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_653d9258995cd470).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="example-capi_dd7db9a5c2d6654c"></a>
### LMX example · `jo_read_mp1`

The first bytes `FF F0` look like a possible audio frame. Follow them with six zero bytes. Supply a null sample pointer slot and space for count, rate and channels.

```lm2
CheckAudioHeader:
    const: @: data
    @@short: samples
    @int: sampleCount rate channels
    return: native_bool
    run:
        int: length := 8
        return: audio\jo_mp1\jo_read_mp1(data length samples sampleCount rate channels)
```

The decoder rejects the Layer I header and clears the sample count. The first two bytes alone cannot identify a frame.

[`jo_read_mp1`](../../docs/core_catalog/bindings/help/media_jo_mp1.md#method-capi_dd7db9a5c2d6654c) · [Reference inputs](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L81) · [Call check](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L105)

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

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43553)

  **Call shape [`ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43553):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut)
  ```

  **Implementation in header:** [miniaudio.h:53231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53231) · [LMX adapter: audio.lm2:43544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43544)

  Source: [miniaudio.h:5344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5344) · [LMX adapter: audio.lm2:43544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43544) · [miniaudio.h:53231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53231) · [LMX adapter: audio.lm2:43544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43544)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1be87b142de3cba9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45781)

  **Call shape [`ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45781):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:53974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53974) · [LMX adapter: audio.lm2:45770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45770)

  Source: [miniaudio.h:5380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5380) · [LMX adapter: audio.lm2:45770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45770) · [miniaudio.h:53974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53974) · [LMX adapter: audio.lm2:45770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45770)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6659fefcdc2154da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45765)

  **Call shape [`ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45765):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:53391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53391) · [LMX adapter: audio.lm2:45756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45756)

  Source: [miniaudio.h:5370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5370) · [LMX adapter: audio.lm2:45756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45756) · [miniaudio.h:5342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5342) · [LMX adapter: audio.lm2:45756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45756)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c62b3dbed2afdd3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L53188)

  **Call shape [`ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L53188):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_input_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53925) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  Source: [miniaudio.h:5377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5377) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5368) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bfe75c6915dcdd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L53194)

  **Call shape [`ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L53194):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_output_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53934) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  Source: [miniaudio.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5378) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5368) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_adca8339abdfb5a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45797)

  **Call shape [`ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45797):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:53943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53943) · [LMX adapter: audio.lm2:45785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45785)

  Source: [miniaudio.h:5379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5379) · [LMX adapter: audio.lm2:45785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45785) · [miniaudio.h:53943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53943) · [LMX adapter: audio.lm2:45785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45785)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f97a37658c0588b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L45751)

  **Call shape [`ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L45751):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53453) · [LMX adapter: audio.lm2:45739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45739)

  Source: [miniaudio.h:5372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5372) · [LMX adapter: audio.lm2:45739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45739) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45739)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f022f827b984079c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45734)

  **Call shape [`ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45734):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:53412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53412) · [LMX adapter: audio.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45722)

  Source: [miniaudio.h:5371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5371) · [LMX adapter: audio.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45722) · [miniaudio.h:5342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5342) · [LMX adapter: audio.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45722)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e91aed1b48bb58c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49019)

  **Call shape [`ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49019):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  **Implementation in header:** [miniaudio.h:53877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53877) · [LMX adapter: audio.lm2:49002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49002)

  Source: [miniaudio.h:5374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5374) · [LMX adapter: audio.lm2:49002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49002) · [miniaudio.h:53877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53877) · [LMX adapter: audio.lm2:49002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49002)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea312ef205935c8a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54477)

  **Call shape [`ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54477):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_reset(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54019) · [LMX adapter: audio.lm2:54471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54471)

  Source: [miniaudio.h:5381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5381) · [LMX adapter: audio.lm2:54471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54471) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5368) · [LMX adapter: audio.lm2:54471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b94fe320c51618e3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L49046)

  **Call shape [`ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L49046):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  **Implementation in header:** [miniaudio.h:53895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53895) · [LMX adapter: audio.lm2:49037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49037)

  Source: [miniaudio.h:5375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5375) · [LMX adapter: audio.lm2:49037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49037) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5368) · [LMX adapter: audio.lm2:49037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_03c6b49554340640).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L49032)

  **Call shape [`ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L49032):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_set_rate_ratio(input_pResampler input_ratioInOut)
  ```

  **Implementation in header:** [miniaudio.h:53900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53900) · [LMX adapter: audio.lm2:49024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49024)

  Source: [miniaudio.h:5376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5376) · [LMX adapter: audio.lm2:49024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49024) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5368) · [LMX adapter: audio.lm2:49024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49024)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1ad8b2ffdb94285a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49059)

  **Call shape [`ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49059):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:53483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53483) · [LMX adapter: audio.lm2:49051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49051)

  Source: [miniaudio.h:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5373) · [LMX adapter: audio.lm2:49051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49051) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49051)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f86fafe8f5adde4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43569)

  **Call shape [`ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43569):**

  ```lm2
  audio\miniaudio\ma_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut input_algorithm)
  ```

  **Implementation in header:** [miniaudio.h:54166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54166) · [LMX adapter: audio.lm2:43558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43558)

  Source: [miniaudio.h:5422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5422) · [LMX adapter: audio.lm2:43558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43558) · [miniaudio.h:54166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54166) · [LMX adapter: audio.lm2:43558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43558)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcea6d6f3f96f5c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46474)

  Calculates the number of whole output frames that would be output after fully reading and consuming the specified number of input frames.

  **Call shape [`ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46474):**

  ```lm2
  audio\miniaudio\ma_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:54444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54444) · [LMX adapter: audio.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46461)

  Source: [miniaudio.h:5512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5512) · [LMX adapter: audio.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46461) · [miniaudio.h:5516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5516) · [LMX adapter: audio.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46461)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67658b1c30acad7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46456)

  **Call shape [`ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46456):**

  ```lm2
  audio\miniaudio\ma_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:54213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54213) · [LMX adapter: audio.lm2:46447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46447)

  Source: [miniaudio.h:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5443) · [LMX adapter: audio.lm2:46447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46447) · [miniaudio.h:5407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5407) · [LMX adapter: audio.lm2:46447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46447)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_43b92ca383424341).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L53394)

  Retrieves the latency introduced by the resampler in input frames.

  **Call shape [`ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L53394):**

  ```lm2
  audio\miniaudio\ma_resampler_get_input_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54399) · [LMX adapter: audio.lm2:53387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53387)

  Source: [miniaudio.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5493) · [LMX adapter: audio.lm2:53387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53387) · [miniaudio.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5496) · [LMX adapter: audio.lm2:53387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53387)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ed4d83d5acaf8664).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L53401)

  Retrieves the latency introduced by the resampler in output frames.

  **Call shape [`ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L53401):**

  ```lm2
  audio\miniaudio\ma_resampler_get_output_latency(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54412) · [LMX adapter: audio.lm2:53387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53387)

  Source: [miniaudio.h:5498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5498) · [LMX adapter: audio.lm2:53387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53387) · [miniaudio.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5501) · [LMX adapter: audio.lm2:53387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53387)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c78ea22a24b5b883).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46492)

  Calculates the number of whole input frames that would need to be read from the client in order to output the specified number of output frames.

  **Call shape [`ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46492):**

  ```lm2
  audio\miniaudio\ma_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned value does not include cached input frames. It only returns the number of extra frames that would need to be
  read from the input buffer in order to output the specified number of output frames.

  </details>

  **Implementation in header:** [miniaudio.h:54425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54425) · [LMX adapter: audio.lm2:46478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46478)

  Source: [miniaudio.h:5503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5503) · [LMX adapter: audio.lm2:46478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46478) · [miniaudio.h:5510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5510) · [LMX adapter: audio.lm2:46478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f94ee09d2d4a951).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L46442)

  Initializes a new resampler object from a config.

  **Call shape [`ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L46442):**

  ```lm2
  audio\miniaudio\ma_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54283) · [LMX adapter: audio.lm2:46429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46429)

  Source: [miniaudio.h:5446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5446) · [LMX adapter: audio.lm2:46429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46429) · [miniaudio.h:5449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5449) · [LMX adapter: audio.lm2:46429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46429)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d4fa413603dc733).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46424)

  **Call shape [`ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46424):**

  ```lm2
  audio\miniaudio\ma_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54246) · [LMX adapter: audio.lm2:46412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46412)

  Source: [miniaudio.h:5444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5444) · [LMX adapter: audio.lm2:46412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46412) · [miniaudio.h:5407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5407) · [LMX adapter: audio.lm2:46412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46412)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9f70c34483cd0408).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50349)

  Converts the given input data.

  **Call shape [`ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50349):**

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

  **Implementation in header:** [miniaudio.h:54330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54330) · [LMX adapter: audio.lm2:50331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50331)

  Source: [miniaudio.h:5456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5456) · [LMX adapter: audio.lm2:50331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50331) · [miniaudio.h:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5478) · [LMX adapter: audio.lm2:50331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50331)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e79ef21c7cf97927).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54748)

  Resets the resampler's timer and clears its internal cache.

  **Call shape [`ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L54748):**

  ```lm2
  audio\miniaudio\ma_resampler_reset(input_pResampler)
  ```

  **Implementation in header:** [miniaudio.h:54463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54463) · [LMX adapter: audio.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54741)

  Source: [miniaudio.h:5518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5518) · [LMX adapter: audio.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54741) · [miniaudio.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5521) · [LMX adapter: audio.lm2:54741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0ba31fea64839502).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L50378)

  Sets the input and output sample rate.

  **Call shape [`ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L50378):**

  ```lm2
  audio\miniaudio\ma_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  **Implementation in header:** [miniaudio.h:54347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54347) · [LMX adapter: audio.lm2:50368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50368)

  Source: [miniaudio.h:5481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5481) · [LMX adapter: audio.lm2:50368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50368) · [miniaudio.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5484) · [LMX adapter: audio.lm2:50368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b63a02a194b39bff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L50363)

  Sets the input and output sample rate as a ratio.

  **Call shape [`ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L50363):**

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
          float: ratio := 0.5
          return: audio\miniaudio\ma_resampler_set_rate_ratio(resampler ratio)
  ```

  The ratio is 0.5. Status 0 means the new setting was accepted.

  <details>
  <summary>Details from the library documentation</summary>

  The ration is in/out.

  </details>

  **Implementation in header:** [miniaudio.h:54374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54374) · [LMX adapter: audio.lm2:50354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50354)

  Source: [miniaudio.h:5486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5486) · [LMX adapter: audio.lm2:50354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50354) · [miniaudio.h:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5491) · [LMX adapter: audio.lm2:50354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50354)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7bac9f5c9d6251d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50392)

  Uninitializes a resampler.

  **Call shape [`ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50392):**

  ```lm2
  audio\miniaudio\ma_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:54313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54313) · [LMX adapter: audio.lm2:50383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50383)

  Source: [miniaudio.h:5451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5451) · [LMX adapter: audio.lm2:50383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50383) · [miniaudio.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5454) · [LMX adapter: audio.lm2:50383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50383)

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

- [`audio\MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L59425)

  Mix audio data in a specified format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L59425):**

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

  Source: [SDL_mixer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_mixer.c&lang=en#line-85) · [SDL_audio.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2280) · [LMX adapter: audio.lm2:59410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78eeb92716a1c752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_MixAudio](https://wiki.libsdl.org/SDL3/SDL_MixAudio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L59030)

  Set a callback that fires when data is about to be fed to an audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L59030):**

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

  Source: [SDL_audio.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2109) · [LMX adapter: audio.lm2:59019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59019) · [SDL_audio.h:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2161) · [LMX adapter: audio.lm2:59019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59019)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc01db9371e6d00e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioPostmixCallback](https://wiki.libsdl.org/SDL3/SDL_SetAudioPostmixCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46947)

  **Call shape [`ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46947):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_f32(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45011) · [LMX adapter: audio.lm2:46937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46937)

  Source: [miniaudio.h:9821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9821) · [LMX adapter: audio.lm2:46937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46937) · [miniaudio.h:45011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45011) · [LMX adapter: audio.lm2:46937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46937)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d43348afe84bdb4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44396)

  **Call shape [`ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44396):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames(input_pFrames input_frameCount input_format input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45079) · [LMX adapter: audio.lm2:44382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44382)

  Source: [miniaudio.h:9835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9835) · [LMX adapter: audio.lm2:44382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44382) · [miniaudio.h:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45079) · [LMX adapter: audio.lm2:44382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44382)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14cc1f8f5c86940a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46978)

  **Call shape [`ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46978):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_f32(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45074) · [LMX adapter: audio.lm2:46966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46966)

  Source: [miniaudio.h:9834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9834) · [LMX adapter: audio.lm2:46966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46966) · [miniaudio.h:45074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45074) · [LMX adapter: audio.lm2:46966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3753f7bef0cfa19e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48781)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48781):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s16(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45059) · [LMX adapter: audio.lm2:48769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48769)

  Source: [miniaudio.h:9831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9831) · [LMX adapter: audio.lm2:48769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48769) · [miniaudio.h:45059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45059) · [LMX adapter: audio.lm2:48769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48769)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_603ba38b863f8013).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44442)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44442):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s24(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45064) · [LMX adapter: audio.lm2:44430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44430)

  Source: [miniaudio.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9832) · [LMX adapter: audio.lm2:44430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44430) · [miniaudio.h:45064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45064) · [LMX adapter: audio.lm2:44430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44430)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b150a33a179acd2b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48884)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48884):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s32(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45069) · [LMX adapter: audio.lm2:48872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48872)

  Source: [miniaudio.h:9833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9833) · [LMX adapter: audio.lm2:48872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48872) · [miniaudio.h:45069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45069) · [LMX adapter: audio.lm2:48872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48872)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c79cdb2483b5fb2a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L52237)

  **Call shape [`ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L52237):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_u8(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45054) · [LMX adapter: audio.lm2:52225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52225)

  Source: [miniaudio.h:9830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9830) · [LMX adapter: audio.lm2:52225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52225) · [miniaudio.h:45054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45054) · [LMX adapter: audio.lm2:52225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52225)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ddf144c556b157da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48764)

  **Call shape [`ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48764):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s16(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44996) · [LMX adapter: audio.lm2:48754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48754)

  Source: [miniaudio.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9818) · [LMX adapter: audio.lm2:48754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48754) · [miniaudio.h:44996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44996) · [LMX adapter: audio.lm2:48754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48754)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_727d7114a7d74f59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L44344)

  **Call shape [`ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L44344):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s24(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45001) · [LMX adapter: audio.lm2:44334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44334)

  Source: [miniaudio.h:9819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9819) · [LMX adapter: audio.lm2:44334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44334) · [miniaudio.h:45001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45001) · [LMX adapter: audio.lm2:44334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab32c62af35b320b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48867)

  **Call shape [`ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48867):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s32(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45006) · [LMX adapter: audio.lm2:48857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48857)

  Source: [miniaudio.h:9820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9820) · [LMX adapter: audio.lm2:48857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48857) · [miniaudio.h:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45006) · [LMX adapter: audio.lm2:48857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48857)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_902a526673bc909a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L52220)

  **Call shape [`ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L52220):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_u8(input_pSamples input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44991) · [LMX adapter: audio.lm2:52210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52210)

  Source: [miniaudio.h:9817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9817) · [LMX adapter: audio.lm2:52210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52210) · [miniaudio.h:44991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44991) · [LMX adapter: audio.lm2:52210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52210)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31d31c7548cc3972).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L46994)

  Blends two frames in floating point format.

  **Call shape [`ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L46994):**

  ```lm2
  audio\miniaudio\ma_blend_f32(input_pOut input_pInA input_pInB input_factor input_channels)
  ```

  **Implementation in header:** [miniaudio.h:59298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59298) · [LMX adapter: audio.lm2:46983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46983)

  Source: [miniaudio.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6157) · [LMX adapter: audio.lm2:46983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46983) · [miniaudio.h:6160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6160) · [LMX adapter: audio.lm2:46983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46983)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_586cf5ba156efaab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44204)

  **Call shape [`ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44204):**

  ```lm2
  audio\miniaudio\ma_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:44879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44879) · [LMX adapter: audio.lm2:44190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44190)

  Source: [miniaudio.h:9804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9804) · [LMX adapter: audio.lm2:44190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44190) · [miniaudio.h:44879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44879) · [LMX adapter: audio.lm2:44190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44190)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9107af57f57c7c8c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46837)

  **Call shape [`ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46837):**

  ```lm2
  audio\miniaudio\ma_clip_samples_f32(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44867) · [LMX adapter: audio.lm2:46827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46827)

  Source: [miniaudio.h:9803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9803) · [LMX adapter: audio.lm2:46827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46827) · [miniaudio.h:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44867) · [LMX adapter: audio.lm2:46827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46827)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4c4a206edcb7e00d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48834)

  **Call shape [`ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48834):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s16(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44828) · [LMX adapter: audio.lm2:48824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48824)

  Source: [miniaudio.h:9800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9800) · [LMX adapter: audio.lm2:48824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48824) · [miniaudio.h:44828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44828) · [LMX adapter: audio.lm2:48824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48824)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94c816095de7c9b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52286)

  **Call shape [`ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52286):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s24(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44840) · [LMX adapter: audio.lm2:52276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52276)

  Source: [miniaudio.h:9801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9801) · [LMX adapter: audio.lm2:52276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52276) · [miniaudio.h:44840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44840) · [LMX adapter: audio.lm2:52276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52276)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e3bd1fae92bed93a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48937)

  **Call shape [`ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48937):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s32(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44855) · [LMX adapter: audio.lm2:48927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48927)

  Source: [miniaudio.h:9802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9802) · [LMX adapter: audio.lm2:48927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48927) · [miniaudio.h:44855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44855) · [LMX adapter: audio.lm2:48927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09cb3c8ac1562c69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L52253)

  Clips samples.

  **Call shape [`ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L52253):**

  ```lm2
  audio\miniaudio\ma_clip_samples_u8(input_pDst input_pSrc input_count)
  ```

  **Implementation in header:** [miniaudio.h:44816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44816) · [LMX adapter: audio.lm2:52242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52242)

  Source: [miniaudio.h:9796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9796) · [LMX adapter: audio.lm2:52242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52242) · [miniaudio.h:9799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9799) · [LMX adapter: audio.lm2:52242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52242)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93e3862c9610d938).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44226)

  **Call shape [`ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44226):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45206) · [LMX adapter: audio.lm2:44209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44209)

  Source: [miniaudio.h:9845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9845) · [LMX adapter: audio.lm2:44209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44209) · [miniaudio.h:45206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45206) · [LMX adapter: audio.lm2:44209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44209)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f4e883192ff7eaef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46855)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46855):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_f32(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45192) · [LMX adapter: audio.lm2:46842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46842)

  Source: [miniaudio.h:9844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9844) · [LMX adapter: audio.lm2:46842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46842) · [miniaudio.h:45192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45192) · [LMX adapter: audio.lm2:46842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46842)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dd209c95ccc54634).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48852)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L48852):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s16(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45144) · [LMX adapter: audio.lm2:48839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48839)

  Source: [miniaudio.h:9841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9841) · [LMX adapter: audio.lm2:48839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48839) · [miniaudio.h:45144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45144) · [LMX adapter: audio.lm2:48839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa285b57a26604bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52304)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L52304):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s24(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45159) · [LMX adapter: audio.lm2:52291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52291)

  Source: [miniaudio.h:9842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9842) · [LMX adapter: audio.lm2:52291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52291) · [miniaudio.h:45159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45159) · [LMX adapter: audio.lm2:52291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_837397fd49653331).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48955)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L48955):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s32(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45177) · [LMX adapter: audio.lm2:48942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48942)

  Source: [miniaudio.h:9843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9843) · [LMX adapter: audio.lm2:48942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48942) · [miniaudio.h:45177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45177) · [LMX adapter: audio.lm2:48942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48942)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_094da7026c3d49b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L52271)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L52271):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_u8(input_pDst input_pSrc input_count input_volume)
  ```

  **Implementation in header:** [miniaudio.h:45129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45129) · [LMX adapter: audio.lm2:52258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52258)

  Source: [miniaudio.h:9840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9840) · [LMX adapter: audio.lm2:52258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52258) · [miniaudio.h:45129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45129) · [LMX adapter: audio.lm2:52258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52258)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_753e34169361abb8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46871)

  **Call shape [`ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46871):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_f32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44967) · [LMX adapter: audio.lm2:46859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46859)

  Source: [miniaudio.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9815) · [LMX adapter: audio.lm2:46859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46859) · [miniaudio.h:44967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44967) · [LMX adapter: audio.lm2:46859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46859)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb8e7c7639776047).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44247)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44247):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames(input_pFramesOut input_pFramesIn input_frameCount input_format input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45041) · [LMX adapter: audio.lm2:44230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44230)

  Source: [miniaudio.h:9828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9828) · [LMX adapter: audio.lm2:44230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44230) · [miniaudio.h:45041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45041) · [LMX adapter: audio.lm2:44230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44230)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dbe1122eced36b96).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46912)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46912):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45036) · [LMX adapter: audio.lm2:46896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46896)

  Source: [miniaudio.h:9827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9827) · [LMX adapter: audio.lm2:46896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46896) · [miniaudio.h:45036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45036) · [LMX adapter: audio.lm2:46896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46896)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_70eae880bfc2ce5f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48819)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L48819):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s16(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45021) · [LMX adapter: audio.lm2:48803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48803)

  Source: [miniaudio.h:9824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9824) · [LMX adapter: audio.lm2:48803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48803) · [miniaudio.h:45021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45021) · [LMX adapter: audio.lm2:48803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48803)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9311eb08f9a711d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44267)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L44267):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s24(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45026) · [LMX adapter: audio.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44252)

  Source: [miniaudio.h:9825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9825) · [LMX adapter: audio.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44252) · [miniaudio.h:45026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45026) · [LMX adapter: audio.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44252)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eae510c4a937770c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48922)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L48922):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45031) · [LMX adapter: audio.lm2:48906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48906)

  Source: [miniaudio.h:9826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9826) · [LMX adapter: audio.lm2:48906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48906) · [miniaudio.h:45031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45031) · [LMX adapter: audio.lm2:48906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48906)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_90320e5f61aa2404).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L52343)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L52343):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_u8(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Implementation in header:** [miniaudio.h:45016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45016) · [LMX adapter: audio.lm2:52327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52327)

  Source: [miniaudio.h:9823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9823) · [LMX adapter: audio.lm2:52327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52327) · [miniaudio.h:45016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45016) · [LMX adapter: audio.lm2:52327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52327)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b771e7100d770c2d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46932)

  **Call shape [`ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46932):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_per_channel_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_pChannelGains)
  ```

  **Implementation in header:** [miniaudio.h:45085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45085) · [LMX adapter: audio.lm2:46917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46917)

  Source: [miniaudio.h:9837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9837) · [LMX adapter: audio.lm2:46917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46917) · [miniaudio.h:45085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45085) · [LMX adapter: audio.lm2:46917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46917)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f177fab305a0ece5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48798)

  **Call shape [`ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L48798):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s16(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44916) · [LMX adapter: audio.lm2:48786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48786)

  Source: [miniaudio.h:9812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9812) · [LMX adapter: audio.lm2:48786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48786) · [miniaudio.h:44916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44916) · [LMX adapter: audio.lm2:48786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48786)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e1221a49b9513ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L43978)

  **Call shape [`ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L43978):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s24(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44929) · [LMX adapter: audio.lm2:43966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43966)

  Source: [miniaudio.h:9813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9813) · [LMX adapter: audio.lm2:43966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43966) · [miniaudio.h:44929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44929) · [LMX adapter: audio.lm2:43966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cd1ebe088c75e6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48901)

  **Call shape [`ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L48901):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Implementation in header:** [miniaudio.h:44954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44954) · [LMX adapter: audio.lm2:48889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48889)

  Source: [miniaudio.h:9814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9814) · [LMX adapter: audio.lm2:48889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48889) · [miniaudio.h:44954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44954) · [LMX adapter: audio.lm2:48889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48889)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d78417b00194e725).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L52322)

  Helper for applying a volume factor to samples.

  **Call shape [`ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L52322):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_u8(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that the source and destination buffers can be the same, in which case it'll perform the operation in-place.

  </details>

  **Implementation in header:** [miniaudio.h:44903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44903) · [LMX adapter: audio.lm2:52309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52309)

  Source: [miniaudio.h:9806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9806) · [LMX adapter: audio.lm2:52309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52309) · [miniaudio.h:9811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9811) · [LMX adapter: audio.lm2:52309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52309)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d4b1406e10d8546).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44186)

  Copies PCM frames from one buffer to another.

  **Call shape [`ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44186):**

  ```lm2
  audio\miniaudio\ma_copy_pcm_frames(input_dst input_src input_frameCount input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:44783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44783) · [LMX adapter: audio.lm2:44172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44172)

  Source: [miniaudio.h:9771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9771) · [LMX adapter: audio.lm2:44172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44172) · [miniaudio.h:9774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9774) · [LMX adapter: audio.lm2:44172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44172)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe4f16c03a247fa1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46892)

  Mixes the specified number of frames in floating point format with a volume factor.

  **Call shape [`ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46892):**

  ```lm2
  audio\miniaudio\ma_mix_pcm_frames_f32(input_pDst input_pSrc input_frameCount input_channels input_volume)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will run on an optimized path when the volume is equal to 1.

  </details>

  **Implementation in header:** [miniaudio.h:45246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45246) · [LMX adapter: audio.lm2:46876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46876)

  Source: [miniaudio.h:9859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9859) · [LMX adapter: audio.lm2:46876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46876) · [miniaudio.h:9864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9864) · [LMX adapter: audio.lm2:46876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1bafa3db98fc3d6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L40581)

  Helper for converting gain in decibels to a linear factor.

  **Call shape [`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L40581):**

  ```lm2
  audio\miniaudio\ma_volume_db_to_linear(input_gain)
  ```

  **Implementation in header:** [miniaudio.h:45240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45240) · [LMX adapter: audio.lm2:40575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40575)

  Source: [miniaudio.h:9853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9853) · [LMX adapter: audio.lm2:40575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40575) · [miniaudio.h:9856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9856) · [LMX adapter: audio.lm2:40575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40575)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a2f8cee60c4d8f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L40571)

  Helper for converting a linear factor to gain in decibels.

  **Call shape [`ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L40571):**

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
          float: factor := 0.5
          return: audio\miniaudio\ma_volume_linear_to_db(factor)
  ```

  The result is about −6.02 dB. A gain of one would give 0 dB.

  **Implementation in header:** [miniaudio.h:45235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45235) · [LMX adapter: audio.lm2:40565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40565)

  Source: [miniaudio.h:9848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9848) · [LMX adapter: audio.lm2:40565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40565) · [miniaudio.h:9851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9851) · [LMX adapter: audio.lm2:40565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40565)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3582f6a73d85fb13).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### LMX example · `ma_volume_db_to_linear`

A volume control at 0 decibels preserves the source level. Convert it to an amplitude multiplier and apply it to a sample of 0.25.

```lm2
UnchangedSample:
    return: float
    run:
        float: decibels := 0.0, gain := audio\miniaudio\ma_volume_db_to_linear(decibels)
        return: gain * 0.25
```

The multiplier is 1, so the sample remains 0.25 and the level stays unchanged.

[`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a2f8cee60c4d8f0) · [Reference inputs](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L71)

**Practical examples**

- [Read an audio buffer with looping](../../docs/core_catalog/bindings/help/media_miniaudio.md#scenario-more_systems_audio_buffer_loop)
