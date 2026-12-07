# Audio

Audio — the cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 and TinySoundFont libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A PCM frame contains one sample per channel. Sample format, channel count and sample rate define the audio representation; format conversion, resampling and mixing perform distinct tasks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2325) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| jo_mp1 | [Help](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37125) | MPEG Layer I audio decoding. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37149) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L51449) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3019)

  Helper for initializing a wave file for writing using stdio.

  **Call shape [`drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3019):**

  ```lm2
  audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1255) · [dr_wav.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_db60c6ab041f16ff).

- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3002)

  **Call shape [`drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3002):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1263](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ac9ae8dcf2e64baf).

- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L2985)

  **Call shape [`drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L2985):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1264](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_12e57dc248a5d080).

- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3228)

  **Call shape [`drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3228):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1267](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1d82ea451ad3ce6c).

- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3245)

  **Call shape [`drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3245):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1266](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_25c77a1b7346429d).

- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3261)

  **Call shape [`drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3261):**

  ```lm2
  audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1265](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0b03cdc1bd25015b).

- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L3467)

  Helper for initializing a writer which outputs data to a memory buffer.

  **Call shape [`drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L3467):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1282](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1282) · [dr_wav.h:1290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f98514bfe0f9373f).

- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3506)

  **Call shape [`drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3506):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1291](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_73d71d2acb2d9525).

- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3487)

  **Call shape [`drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3487):**

  ```lm2
  audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1292](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_7ab3db6729362b0e).

- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L3103)

  Initializes a pre-allocated drwav object for writing.

  **Call shape [`drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L3103):**

  ```lm2
  audio\dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1000](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1000) · [dr_wav.h:1020](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1f882198d69d8dd6).

- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3082)

  **Call shape [`drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3082):**

  ```lm2
  audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1021](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4a9606290c578405).

- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3063)

  **Call shape [`drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3063):**

  ```lm2
  audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1022](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5d348bbd54e12a2c).

- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3043)

  **Call shape [`drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3043):**

  ```lm2
  audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1023](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_645be2f8bc53cf30).

- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L2553)

  Utility function to determine the target size of the entire data to be written (including all headers and chunks).

  **Call shape [`drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L2553):**

  ```lm2
  audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1025](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1025) · [dr_wav.h:1038](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_e05e581e04562fc8).

- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L2786)

  Writes PCM frames.

  **Call shape [`drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L2786):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1115](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1115) · [dr_wav.h:1123](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0e5eff81e939f0e6).

- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L2793)

  **Call shape [`drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L2793):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1125](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_938b48c63c9d3c39).

- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L2800)

  **Call shape [`drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L2800):**

  ```lm2
  audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1124](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1ca2b78155888432).

- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L3521)

  Writes raw audio data.

  **Call shape [`drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L3521):**

  ```lm2
  audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1108](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1108) · [dr_wav.h:1113](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_235f8ad2d7519af8).

- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L37144)

  public domain Simple, Minimalistic MPEG Layer 1 decoder - http://jonolick.com

  **Call shape [`jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L37144):**

  ```lm2
  audio\jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/media_jo_mp1.md#method-capi_dd7db9a5c2d6654c).

- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40644)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40644):**

  ```lm2
  audio\miniaudio\ma_encoder_config_init(input_encodingFormat input_format input_channels input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10152) · [simple_capture.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c462d4b4d607406a).

- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40628)

  **Call shape [`ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40628):**

  ```lm2
  audio\miniaudio\ma_encoder_init(input_onWrite input_onSeek input_pUserData input_pConfig input_pEncoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10174)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_524ec0ed4037943c).

- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L38396)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L38396):**

  ```lm2
  audio\miniaudio\ma_encoder_init_file(input_pFilePath input_pConfig input_pEncoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10177) · [simple_capture.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4660b8065af5f0f4).

- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L40578)

  **Call shape [`ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L40578):**

  ```lm2
  audio\miniaudio\ma_encoder_init_file_w(input_pFilePath input_pConfig input_pEncoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10178)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0ee9436be6e1bd6).

- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L46643)

  **Call shape [`ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L46643):**

  ```lm2
  audio\miniaudio\ma_encoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_10b00baaa6cc6101).

- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L46745)

  **Call shape [`ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L46745):**

  ```lm2
  audio\miniaudio\ma_encoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_59bdb2bdf02bd592).

- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47516)

  **Upstream usage excerpt:**

  ```c

      printf("Press Enter to stop recording...\n");
      getchar();

      ma_device_uninit(&device);
      ma_encoder_uninit(&encoder);

      return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47516):**

  ```lm2
  audio\miniaudio\ma_encoder_uninit(input_pEncoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10179) · [simple_capture.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_35d82a9322ae4866).

- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42931)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42931):**

  ```lm2
  audio\miniaudio\ma_encoder_write_pcm_frames(input_pEncoder input_pFramesIn input_frameCount input_pFramesWritten)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10180) · [simple_capture.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_capture.c#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcd35321e2d25b42).

- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L44971)

  Does not copy. Increments the reference count if already exists and returns MA_SUCCESS.

  **Call shape [`ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L44971):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_encoded_data(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10566) · [miniaudio.h:10566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10566)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2c544d5b2586ba60).

- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L45204)

  **Call shape [`ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L45204):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_encoded_data_w(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10567)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_653d9258995cd470).

<a id="example-capi_dd7db9a5c2d6654c"></a>
### Call template: `audio\jo_read_mp1`

Reject the sync-like header FF F0 00 00 followed by four zero bytes because it is not a supported Layer I header.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_media_jo_mp1_readonly_void_076ce333ff: input
        int: inputSize
        @@c.short: output
        @int: outputSize
        @int: hz
        @int: channels
        return: c.bool
        run:
            return: audio\jo_read_mp1(input inputSize output outputSize hz channels)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `input` | Eight readable bytes [255,240,0,0,0,0,0,0]. |
| `inputSize` | `8` — Actual input size. |
| `output` | Writable slot for a native short pointer, initialized to null; no existing allocation may be discarded here. |
| `outputSize` | Writable native int initialized to 99. |
| `hz` | Writable native int initialized to 99. |
| `channels` | Writable native int initialized to 99. |

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe the reset outputSize; no PCM samples were produced. | `0` |

[LMX example](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L71) · [LMX test](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L95)

Test execution status: `NOT_RUN`.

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

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40797)

  **Call shape [`ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40797):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5344)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1be87b142de3cba9).

- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L39569)

  **Call shape [`ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L39569):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5380)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6659fefcdc2154da).

- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39622)

  **Call shape [`ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39622):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5370)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c62b3dbed2afdd3).

- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37428)

  **Call shape [`ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37428):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_input_latency(input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5377)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bfe75c6915dcdd1).

- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37433)

  **Call shape [`ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37433):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_output_latency(input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5378)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_adca8339abdfb5a2).

- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L39582)

  **Call shape [`ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L39582):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f97a37658c0588b).

- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L39596)

  **Call shape [`ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L39596):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5372)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f022f827b984079c).

- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39610)

  **Call shape [`ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39610):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5371)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e91aed1b48bb58c).

- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43725)

  **Call shape [`ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43725):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5374)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea312ef205935c8a).

- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L47706)

  **Call shape [`ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L47706):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_reset(input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5381)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b94fe320c51618e3).

- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L43739)

  **Call shape [`ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L43739):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5375)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_03c6b49554340640).

- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L43751)

  **Call shape [`ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L43751):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_set_rate_ratio(input_pResampler input_ratioInOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5376)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1ad8b2ffdb94285a).

- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43707)

  **Call shape [`ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43707):**

  ```lm2
  audio\miniaudio\ma_linear_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5373)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f86fafe8f5adde4f).

- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40815)

  **Call shape [`ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40815):**

  ```lm2
  audio\miniaudio\ma_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut input_algorithm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5422)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcea6d6f3f96f5c1).

- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L40201)

  Calculates the number of whole output frames that would be output after fully reading and consuming the specified number of input frames.

  **Call shape [`ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L40201):**

  ```lm2
  audio\miniaudio\ma_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5512) · [miniaudio.h:5516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5516)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67658b1c30acad7f).

- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40185)

  **Call shape [`ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40185):**

  ```lm2
  audio\miniaudio\ma_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5443)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_43b92ca383424341).

- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37613)

  Retrieves the latency introduced by the resampler in input frames.

  **Call shape [`ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37613):**

  ```lm2
  audio\miniaudio\ma_resampler_get_input_latency(input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5493) · [miniaudio.h:5496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5496)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ed4d83d5acaf8664).

- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37619)

  Retrieves the latency introduced by the resampler in output frames.

  **Call shape [`ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37619):**

  ```lm2
  audio\miniaudio\ma_resampler_get_output_latency(input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5498) · [miniaudio.h:5501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5501)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c78ea22a24b5b883).

- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L40216)

  Calculates the number of whole input frames that would need to be read from the client in order to output the specified number of output frames.

  **Call shape [`ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L40216):**

  ```lm2
  audio\miniaudio\ma_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5503) · [miniaudio.h:5510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5510)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f94ee09d2d4a951).

- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L40173)

  Initializes a new resampler object from a config.

  **Call shape [`ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L40173):**

  ```lm2
  audio\miniaudio\ma_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5446) · [miniaudio.h:5449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d4fa413603dc733).

- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40158)

  **Call shape [`ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40158):**

  ```lm2
  audio\miniaudio\ma_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5444)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9f70c34483cd0408).

- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44870)

  Converts the given input data.

  **Call shape [`ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44870):**

  ```lm2
  audio\miniaudio\ma_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5456) · [miniaudio.h:5478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e79ef21c7cf97927).

- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L47951)

  Resets the resampler's timer and clears its internal cache.

  **Call shape [`ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L47951):**

  ```lm2
  audio\miniaudio\ma_resampler_reset(input_pResampler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5518) · [miniaudio.h:5521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5521)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0ba31fea64839502).

- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L44885)

  Sets the input and output sample rate.

  **Call shape [`ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L44885):**

  ```lm2
  audio\miniaudio\ma_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5481) · [miniaudio.h:5484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b63a02a194b39bff).

- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L44898)

  Sets the input and output sample rate as a ratio.

  **Call shape [`ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L44898):**

  ```lm2
  audio\miniaudio\ma_resampler_set_rate_ratio(input_pResampler input_ratio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5486) · [miniaudio.h:5491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5491)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7bac9f5c9d6251d3).

- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44851)

  Uninitializes a resampler.

  **Call shape [`ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44851):**

  ```lm2
  audio\miniaudio\ma_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5451) · [miniaudio.h:5454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5454)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ec0d827a52d55ead).

<a id="purpose-mixing"></a>
## Mixing and sample processing

| Arguments | Meaning and use |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Source and destination buffers; mixing operations add a contribution to existing destination data. |
| `pFrames`, `pSamples` | Data modified in place by scaling operations. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` gives the sample count; `sampleCount`/`count` in sample operations already count individual values. |
| `factor`, `volume` | Amplitude multiplier; `volume` is linear gain. |
| `format`, `len` | Sample format; `SDL_MixAudio` measures `len` in bytes. |

- [`audio\MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L52005)

  Mix audio data in a specified format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L52005):**

  ```lm2
  audio\sdl\MixAudio(input_dst input_src input_format input_len input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_mixer.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/audio/SDL_mixer.c#L85) · [SDL_audio.h:2280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78eeb92716a1c752).

- [`audio\SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L51584)

  Set a callback that fires when data is about to be fed to an audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L51584):**

  ```lm2
  audio\sdl\SetAudioPostmixCallback(input_devid input_callback input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_audio.h:2109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2109) · [SDL_audio.h:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc01db9371e6d00e).

- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L47064)

  **Call shape [`ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L47064):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_f32(input_pSamples input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9821)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d43348afe84bdb4e).

- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41891)

  **Call shape [`ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41891):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames(input_pFrames input_frameCount input_format input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14cc1f8f5c86940a).

- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L47051)

  **Call shape [`ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L47051):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_f32(input_pFrames input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9834)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3753f7bef0cfa19e).

- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L43559)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L43559):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s16(input_pFrames input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9831)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_603ba38b863f8013).

- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41906)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41906):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s24(input_pFrames input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9832)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b150a33a179acd2b).

- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L43647)

  **Call shape [`ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L43647):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_s32(input_pFrames input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9833)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c79cdb2483b5fb2a).

- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L46614)

  **Call shape [`ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L46614):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_pcm_frames_u8(input_pFrames input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9830)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ddf144c556b157da).

- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L43572)

  **Call shape [`ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L43572):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s16(input_pSamples input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_727d7114a7d74f59).

- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L41919)

  **Call shape [`ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L41919):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s24(input_pSamples input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9819)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab32c62af35b320b).

- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L43660)

  **Call shape [`ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L43660):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_s32(input_pSamples input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9820)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_902a526673bc909a).

- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L46627)

  **Call shape [`ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L46627):**

  ```lm2
  audio\miniaudio\ma_apply_volume_factor_u8(input_pSamples input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9817)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31d31c7548cc3972).

- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L47082)

  Blends two frames in floating point format.

  **Call shape [`ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L47082):**

  ```lm2
  audio\miniaudio\ma_blend_f32(input_pOut input_pInA input_pInB input_factor input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6157) · [miniaudio.h:6160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6160)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_586cf5ba156efaab).

- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41753)

  **Call shape [`ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41753):**

  ```lm2
  audio\miniaudio\ma_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9107af57f57c7c8c).

- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46993)

  **Call shape [`ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46993):**

  ```lm2
  audio\miniaudio\ma_clip_samples_f32(input_pDst input_pSrc input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9803)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4c4a206edcb7e00d).

- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L43529)

  **Call shape [`ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L43529):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s16(input_pDst input_pSrc input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9800)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94c816095de7c9b4).

- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L46551)

  **Call shape [`ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L46551):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s24(input_pDst input_pSrc input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9801)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e3bd1fae92bed93a).

- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L43617)

  **Call shape [`ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L43617):**

  ```lm2
  audio\miniaudio\ma_clip_samples_s32(input_pDst input_pSrc input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9802)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09cb3c8ac1562c69).

- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L46538)

  Clips samples.

  **Call shape [`ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L46538):**

  ```lm2
  audio\miniaudio\ma_clip_samples_u8(input_pDst input_pSrc input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9796) · [miniaudio.h:9799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9799)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93e3862c9610d938).

- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41701)

  **Call shape [`ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41701):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9845)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f4e883192ff7eaef).

- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L47008)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L47008):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_f32(input_pDst input_pSrc input_count input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9844)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dd209c95ccc54634).

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L43544)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L43544):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s16(input_pDst input_pSrc input_count input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9841)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa285b57a26604bf).

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L46566)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L46566):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s24(input_pDst input_pSrc input_count input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9842)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_837397fd49653331).

- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L43632)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L43632):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_s32(input_pDst input_pSrc input_count input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_094da7026c3d49b3).

- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L46524)

  **Call shape [`ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L46524):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_and_clip_samples_u8(input_pDst input_pSrc input_count input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9840)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_753e34169361abb8).

- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L47022)

  **Call shape [`ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L47022):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_f32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9815)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb8e7c7639776047).

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41719)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41719):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames(input_pFramesOut input_pFramesIn input_frameCount input_format input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9828)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dbe1122eced36b96).

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46963)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46963):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9827)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_70eae880bfc2ce5f).

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L43501)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L43501):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s16(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9824)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9311eb08f9a711d5).

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41667)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41667):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s24(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9825)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eae510c4a937770c).

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L43589)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L43589):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9826)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_90320e5f61aa2404).

- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L46599)

  **Call shape [`ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L46599):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_u8(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9823)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b771e7100d770c2d).

- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46980)

  **Call shape [`ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46980):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_per_channel_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_pChannelGains)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9837)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f177fab305a0ece5).

- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L43516)

  **Call shape [`ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L43516):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s16(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9812)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e1221a49b9513ed).

- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L41682)

  **Call shape [`ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L41682):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s24(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9813)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cd1ebe088c75e6d).

- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L43604)

  **Call shape [`ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L43604):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_s32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9814)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d78417b00194e725).

- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L46582)

  Helper for applying a volume factor to samples.

  **Call shape [`ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L46582):**

  ```lm2
  audio\miniaudio\ma_copy_and_apply_volume_factor_u8(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9806) · [miniaudio.h:9811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9811)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d4b1406e10d8546).

- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41737)

  Copies PCM frames from one buffer to another.

  **Call shape [`ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41737):**

  ```lm2
  audio\miniaudio\ma_copy_pcm_frames(input_dst input_src input_frameCount input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9771) · [miniaudio.h:9774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe4f16c03a247fa1).

- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46947)

  Mixes the specified number of frames in floating point format with a volume factor.

  **Call shape [`ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46947):**

  ```lm2
  audio\miniaudio\ma_mix_pcm_frames_f32(input_pDst input_pSrc input_frameCount input_channels input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9859) · [miniaudio.h:9864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9864)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1bafa3db98fc3d6e).

- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L38382)

  Helper for converting gain in decibels to a linear factor.

  **Call shape [`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L38382):**

  ```lm2
  audio\miniaudio\ma_volume_db_to_linear(input_gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9853) · [miniaudio.h:9856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9856)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a2f8cee60c4d8f0).

- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L38372)

  Helper for converting a linear factor to gain in decibels.

  **Call shape [`ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L38372):**

  ```lm2
  audio\miniaudio\ma_volume_linear_to_db(input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9848) · [miniaudio.h:9851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9851)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3582f6a73d85fb13).

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### Call template: `audio\ma_volume_db_to_linear`

Zero decibels corresponds to linear amplitude gain 1.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        float: gain
        return: float
        run:
            return: audio\ma_volume_db_to_linear(gain)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `gain` | `0.0` — Gain in decibels. |

The check expects the native result: `1.0`.

[LMX example](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L63)

Test execution status: `NOT_RUN`.
