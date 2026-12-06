# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A decoder reads compressed bytes from memory, a file or read methods and writes PCM to an output buffer. The returned frame count gives the amount actually produced; the next read continues using the same decoder state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L735) | Load audio sources and schedule playback/mixing through owned engine objects. |
| dr_flac | [Help](../../docs/core_catalog/bindings/media_dr_flac.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1231) | Decode FLAC from explicit streams or memory and seek in PCM frames rather than interleaved individual samples. |
| dr_mp3 | [Help](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1823) | Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage. |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2325) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37149) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| minimp3 | [Help](../../docs/core_catalog/bindings/media_minimp3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L49866) | Detect and decode MPEG audio from explicit memory buffers or streams. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L51449) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-decoding"></a>
## Reading and decoding


<a id="family-audio-decoder"></a>
### General decoding interface

| Arguments | Meaning and use |
| --- | --- |
| `pDecoder`, `pConfig` | Decoder state and selected output PCM settings. |
| `pFilePath`, `pVFS`, `pData`, `dataSize` | File or encoded memory bytes; `dataSize` is a byte count. |
| `preferredFormat`, `outputFormat`, `outputChannels`, `outputSampleRate` | Requested output format, channel count and sample rate in Hz. |
| `ppPCMFramesOut`, `pFrameCountOut` | Allocated buffer containing all decoded PCM and its PCM-frame count. |
| `pAvailableFrames`, `pCursor`, `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Destinations for decoder properties; cursor and remaining data are in PCM frames, `channelMapCap` is the channel-map capacity. |

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40698)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoding_backend_config_init(preferredFormat := input_preferredFormat; seekPointCount := input_seekPointCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9967)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_96dc4eaa8fa25a04).

- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L38439)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decode_file(pFilePath := input_pFilePath; pConfig := input_pConfig; pFrameCountOut := input_pFrameCountOut; ppPCMFramesOut := input_ppPCMFramesOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_91b60f0ddd265fcb).

- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L46713)

  Helper for opening and decoding a file into a heap allocated block of memory. Free the returned pointer with ma_free(). On input, pConfig should be set to what you want. On output it will be set to what you got.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decode_from_vfs(pVFS := input_pVFS; pFilePath := input_pFilePath; pConfig := input_pConfig; pFrameCountOut := input_pFrameCountOut; ppPCMFramesOut := input_ppPCMFramesOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10115) · [miniaudio.h:10119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10119)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a348ed08f04d9605).

- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L40564)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decode_memory(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pFrameCountOut := input_pFrameCountOut; ppPCMFramesOut := input_ppPCMFramesOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f5901d21eedef23b).

- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40781)

  **Upstream usage excerpt:**

  ```c
  g_decoderCount   = argc-1;
  g_pDecoders      = (ma_decoder*)malloc(sizeof(*g_pDecoders)      * g_decoderCount);
  g_pDecodersAtEnd = (ma_bool32*) malloc(sizeof(*g_pDecodersAtEnd) * g_decoderCount);

  /* In this example, all decoders need to have the same output format. */
  decoderConfig = ma_decoder_config_init(SAMPLE_FORMAT, CHANNEL_COUNT, SAMPLE_RATE);
  for (iDecoder = 0; iDecoder < g_decoderCount; ++iDecoder) {
      result = ma_decoder_init_file(argv[1+iDecoder], &decoderConfig, &g_pDecoders[iDecoder]);
      if (result != MA_SUCCESS) {
          ma_uint32 iDecoder2;
          for (iDecoder2 = 0; iDecoder2 < iDecoder; ++iDecoder2) {
              ma_decoder_uninit(&g_pDecoders[iDecoder2]);
          }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Указанные пользователем звуковые файлы и устройство вывода.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Source: [miniaudio.h:10049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10049) · [simple_mixing.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_mixing.c#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_20b67e7955ddb3b7).

- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47196)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_config_init_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [miniaudio.h:10050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46eb0b0aa08e46d6).

- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L42641)

  Retrieves the number of frames that can be read before reaching the end.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_get_available_frames(pDecoder := input_pDecoder; pAvailableFrames := input_pAvailableFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10104) · [miniaudio.h:10113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8f2313698877c114).

- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42653)

  Retrieves the current position of the read cursor in PCM frames.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_get_cursor_in_pcm_frames(pDecoder := input_pDecoder; pCursor := input_pCursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10083) · [miniaudio.h:10086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f91692c53f2c7b62).

- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L42628)

  Retrieves the decoder's output data format.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_get_data_format(pDecoder := input_pDecoder; pFormat := input_pFormat; pChannels := input_pChannels; pSampleRate := input_pSampleRate; pChannelMap := input_pChannelMap; channelMapCap := input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10078) · [miniaudio.h:10081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_05d1a92e63d6736c).

- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42665)

  Retrieves the length of the decoder in PCM frames.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_get_length_in_pcm_frames(pDecoder := input_pDecoder; pLength := input_pLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10088) · [miniaudio.h:10102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6ef15ef3ff2a9e5).

- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40610)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_init(onRead := input_onRead; onSeek := input_onSeek; pUserData := input_pUserData; pConfig := input_pConfig; pDecoder := input_pDecoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10052)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ba8b20bfd0e7977).

- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L38410)

  **Upstream usage excerpt:**

  ```c
  if (argc < 2) {
      printf("No input file.\n");
      return -1;
  }

  result = ma_decoder_init_file(argv[1], NULL, &decoder);
  if (result != MA_SUCCESS) {
      printf("Could not load file: %s\n", argv[1]);
      return -2;
  }

  deviceConfig = ma_device_config_init(ma_device_type_playback);
  deviceConfig.playback.format   = decoder.outputFormat;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиофайл пользователя и аудиоустройство воспроизведения.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Source: [miniaudio.h:10056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10056) · [simple_playback.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback.c#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1cecd47770daf344).

- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L40592)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_init_file_w(pFilePath := input_pFilePath; pConfig := input_pConfig; pDecoder := input_pDecoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10057)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab434cf2dc14a3ff).

- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L40546)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_init_memory(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pDecoder := input_pDecoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10053)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0581f1c5e110282b).

- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L46659)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs(pVFS := input_pVFS; pFilePath := input_pFilePath; pConfig := input_pConfig; pDecoder := input_pDecoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10054)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_899020f987b6a9a6).

- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L46761)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs_w(pVFS := input_pVFS; pFilePath := input_pFilePath; pConfig := input_pConfig; pDecoder := input_pDecoder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10055)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_002ba43ed9701840).

- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42607)

  Reads PCM frames from the given decoder.

  **Upstream usage excerpt:**

  ```c
      ma_decoder* pDecoder = (ma_decoder*)pDevice->pUserData;
      if (pDecoder == NULL) {
          return;
      }

      ma_decoder_read_pcm_frames(pDecoder, pOutput, frameCount, NULL);

      (void)pInput;
  }

  int main(int argc, char** argv)
  {
      ma_result result;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиофайл пользователя и аудиоустройство воспроизведения.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Source: [miniaudio.h:10064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10064) · [miniaudio.h:10069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10069)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b17b92db3bb2d1d9).

- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L42590)

  Seeks to a PCM frame based on its absolute index.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_decoder_seek_to_pcm_frame(pDecoder := input_pDecoder; frameIndex := input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10071) · [miniaudio.h:10076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a10f3dcaf3f9b603).

- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47451)

  Uninitializes a decoder.

  **Upstream usage excerpt:**

  ```c
  deviceConfig.dataCallback      = data_callback;
  deviceConfig.pUserData         = &decoder;

  if (ma_device_init(NULL, &deviceConfig, &device) != MA_SUCCESS) {
      printf("Failed to open playback device.\n");
      ma_decoder_uninit(&decoder);
      return -3;
  }

  if (ma_device_start(&device) != MA_SUCCESS) {
      printf("Failed to start playback device.\n");
      ma_device_uninit(&device);
      ma_decoder_uninit(&decoder);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиофайл пользователя и аудиоустройство воспроизведения.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Source: [miniaudio.h:10059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10059) · [miniaudio.h:10062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10062)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8ccdd0c02ce05d8).

<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Open WAV, requested PCM-frame count and output buffer large enough for all channels. |
| `filename`, `path`, `data`, `dataSize`, `src` | File, encoded in-memory WAV or SDL stream; `dataSize` is a byte count. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Output properties: channels, sample rate in Hz and total PCM-frame count. |
| `spec`, `audio_buf`, `audio_len` | SDL returns the format, allocated PCM buffer and its byte size. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Input and allocation callbacks; user data is passed to the callbacks. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L51754)

  Loads a WAV from a file path.

  **Result:** true on success. `audio_buf` will be filled with a pointer to an
  allocated buffer containing the audio data, and `audio_len` is
  filled with the length of that audio buffer in bytes.

  This function returns false if the .WAV file cannot be opened,
  uses an unknown data format, or is corrupt; call SDL_GetError()
  for more information.

  When the application is done with the data returned in
  `audio_buf`, it should call SDL_free() to dispose of it.

  **Call shape:**

  ```lm2
  audio\sdl\LoadWAV(path := input_path; spec := input_spec; audio_buf := input_audio_buf; audio_len := input_audio_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_audio.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2244) · [SDL_audio.h:2278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c91dc97821361fb).

- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L51985)

  Load the audio data of a WAVE file into memory.

  **Result:** true on success. `audio_buf` will be filled with a pointer to an
  allocated buffer containing the audio data, and `audio_len` is
  filled with the length of that audio buffer in bytes.

  This function returns false if the .WAV file cannot be opened,
  uses an unknown data format, or is corrupt; call SDL_GetError()
  for more information.

  When the application is done with the data returned in
  `audio_buf`, it should call SDL_free() to dispose of it.

  **Call shape:**

  ```lm2
  audio\sdl\LoadWAV_IO(src := input_src; closeio := input_closeio; spec := input_spec; audio_buf := input_audio_buf; audio_len := input_audio_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_audio.h:2164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2164) · [SDL_audio.h:2242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1d97068500936de).

- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L982)

  Load a WAV file from disk or memory.

  **Call shape:**

  ```lm2
  audio\cute_sound\cs_load_wav(path := input_path; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L226) · [cute_sound.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_0e9a258fd43788d6).

- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1043)

  Provides the ability to use cs_load_wav with an SDL_RWops object.

  **Call shape:**

  ```lm2
  audio\cute_sound\cs_load_wav_rw(context := input_context; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L255) · [cute_sound.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1bd191ee30ad090b).

- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1004)

  **Call shape:**

  ```lm2
  audio\cute_sound\cs_read_mem_wav(memory := input_memory; size := input_size; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_f27bdb9f5215efae).

- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2435)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1302](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f5fcd4760cf15ddf).

- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2482)

  Opens and reads an entire wav file in a single operation.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1296](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1296) · [dr_wav.h:1301](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_77ff4621b798a080).

- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2458)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1303](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_167eb6d7fe93afa5).

- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2535)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f35251402823d34b).

- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L2677)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1314](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ca17a62c788ce4c2).

- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2501)

  Opens and decodes an entire wav file in a single operation.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1305) · [dr_wav.h:1310](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_74821280f041fba7).

- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L2643)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1313](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_c1af2b5ae0c356ca).

- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2518)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6052c3db8740cc7b).

- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L2660)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1315](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_eed503c64fe737a3).

- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2605)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(data := input_data; dataSize := input_dataSize; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1323](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0c84cea94cae767c).

- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2625)

  Opens and decodes an entire wav file from a block of memory in a single operation.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(data := input_data; dataSize := input_dataSize; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1317](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1317) · [dr_wav.h:1322](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_117d7d0a27773e19).

- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2586)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(data := input_data; dataSize := input_dataSize; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1324](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_913fb1d9b85f4ca0).

- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L2815)

  Reads up to the specified number of PCM frames from the WAV file.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1072](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1072) · [dr_wav.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_3a67d69966095e3f).

- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L2822)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1088](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ddb265b12d242270).

- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2902)

  Reads a chunk of audio data and converts it to IEEE 32-bit floating point samples.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1165](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1165) · [dr_wav.h:1174](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_22fbebefbef5e9eb).

- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L2909)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_12f5ed0e72f48cf0).

- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L2916)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_90046c70917c294d).

- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L2829)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1087](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_85c25c75e85248bb).

- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2844)

  Reads a chunk of audio data and converts it to signed 16-bit PCM samples.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1130](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1130) · [dr_wav.h:1139](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_320367d21209cd34).

- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L2851)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1141](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_eea3e89123a29b8f).

- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L2858)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1140](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6fd5eea3255302be).

- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2873)

  Reads a chunk of audio data and converts it to signed 32-bit PCM samples.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1200](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1200) · [dr_wav.h:1209](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9752ad971985c899).

- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L2880)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1211](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_db39b5f2ce2827fb).

- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L2887)

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1210](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6fe3860e12a2027f).

- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L3536)

  Reads raw audio data.

  **Call shape:**

  ```lm2
  audio\dr_wav\drwav_read_raw(pWav := input_pWav; bytesToRead := input_bytesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_wav.h:1057](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1057) · [dr_wav.h:1070](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9fc407beecafe0c6).

<a id="family-audio-ogg"></a>
### Ogg data

| Arguments | Meaning and use |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Ogg source: file, SDL stream or `memory` buffer of `size` bytes. |
| `err` | Destination for an error message; a successful call returns loaded audio data. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L975)

  If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

  **Call shape:**

  ```lm2
  audio\cute_sound\cs_load_ogg(path := input_path; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L243) · [cute_sound.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4ad2585d388c7fbc).

- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1055)

  Provides the ability to use cs_load_ogg with an SDL_RWops object.

  **Call shape:**

  ```lm2
  audio\cute_sound\cs_load_ogg_rw(rw := input_rw; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L260) · [cute_sound.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_9b6f2eef056c4204).

- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L997)

  If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

  **Call shape:**

  ```lm2
  audio\cute_sound\cs_read_mem_ogg(memory := input_memory; size := input_size; err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L1795) · [cute_sound.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_8168050afbc0dc42).

<a id="family-audio-flac"></a>
### FLAC data

| Arguments | Meaning and use |
| --- | --- |
| `pFlac` | Open FLAC decoder and its current position. |
| `pFileName`, `filename`, `data`, `pData`, `dataSize` | Filename or encoded buffer and its byte size. |
| `framesToRead`, `pBufferOut` | Requested PCM-frame count and output buffer for all channels. |
| `channels`, `sampleRate`, `totalPCMFrameCount` | For whole-file decoding, output channel count, sample rate in Hz and PCM-frame count. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `pUserData` | Read, seek, tell and metadata callbacks; `pUserData` is passed to them. |
| `pAllocationCallbacks` | Allocation/free callbacks for decoder state and results. |

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L1745)

  Closes the given FLAC decoder.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_close(pFlac := input_pFlac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:877](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L877) · [dr_flac.h:903](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_fd74c21c47a41fe2).

- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L1610)

  Frees memory that was allocated internally by dr_flac.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_free(p := input_p; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1201](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1201) · [dr_flac.h:1206](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_b8ac4e94f7c1f22e).

- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L1683)

  Initializes a cuesheet track iterator. This can be used for iterating over the cuesheet tracks in a CUESHEET metadata block.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_init_cuesheet_track_iterator(pIter := input_pIter; trackCount := input_trackCount; pTrackData := input_pTrackData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1255) · [dr_flac.h:1259](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_9a30ab5a82f773fb).

- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L1712)

  Initializes a vorbis comment iterator. This can be used for iterating over the vorbis comments in a VORBIS_COMMENT metadata block.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_init_vorbis_comment_iterator(pIter := input_pIter; commentCount := input_commentCount; pComments := input_pComments)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1216) · [dr_flac.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_af1c823c0d985232).

- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L1697)

  Goes to the next cuesheet track in the given iterator. If DRFLAC_FALSE is returned it means there are no more comments.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_next_cuesheet_track(pIter := input_pIter; pCuesheetTrack := input_pCuesheetTrack)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1261](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1261) · [dr_flac.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_a992fafae4402adf).

- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L1726)

  Goes to the next vorbis comment in the given iterator. If null is returned it means there are no more comments. The returned string is NOT null terminated.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_next_vorbis_comment(pIter := input_pIter; pCommentLengthOut := input_pCommentLengthOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1222) · [dr_flac.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f8b08c531ffee621).

- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1314)

  Opens a FLAC decoder.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:710](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L710) · [dr_flac.h:761](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_e55c01161d8af916).

- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1388)

  Same as drflac_open_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1178) · [dr_flac.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1179)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_89b4dc8f781f88b4).

- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1364)

  Same as drflac_open_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1175) · [dr_flac.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_1100b14cd28755b1).

- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1340)

  Opens a FLAC stream from the given callbacks and fully decodes it in a single operation. The return value is a pointer to the sample data as interleaved signed 32-bit PCM. The returned data must be freed with drflac_free().

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1161) · [dr_flac.h:1173](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_d0eded0a34f584ee).

- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1419)

  Opens a FLAC decoder from the file at the given path.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file(pFileName := input_pFileName; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1014](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1014) · [dr_flac.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1049)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_541b7bb70ab5f213).

- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1474)

  Same as drflac_open_file_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(filename := input_filename; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1188) · [dr_flac.h:1189](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_7aaf991770aa51a3).

- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1438)

  Same as drflac_open_file_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(filename := input_filename; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1185) · [dr_flac.h:1186](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1186)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_154eaa19d93be1fa).

- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1456)

  Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a file.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(filename := input_filename; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1182) · [dr_flac.h:1183](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1183)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_494f31faa603ddb6).

- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1598)

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file_w(pFileName := input_pFileName; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1050](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_346e0280b5c335c6).

- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1406)

  Opens a FLAC decoder from the file at the given path and notifies the caller of the metadata chunks (album art, etc.)

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata(pFileName := input_pFileName; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1052](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1052) · [dr_flac.h:1085](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1085)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c8ef8cb4e9b58217).

- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1586)

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata_w(pFileName := input_pFileName; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_a1f14027539b1d43).

- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1509)

  Opens a FLAC decoder from a pre-allocated block of memory

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_memory(pData := input_pData; dataSize := input_dataSize; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1089](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1089) · [dr_flac.h:1120](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_69054cdaa7adc713).

- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1570)

  Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(data := input_data; dataSize := input_dataSize; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1198](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1198) · [dr_flac.h:1199](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_0aaa806ba95cd1a4).

- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1530)

  Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(data := input_data; dataSize := input_dataSize; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1195](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1195) · [dr_flac.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_379b9e7fbd87a999).

- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1550)

  Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a block of memory.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(data := input_data; dataSize := input_dataSize; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1192](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1192) · [dr_flac.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_4675971f7bda25b4).

- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1494)

  Opens a FLAC decoder from a pre-allocated block of memory and notifies the caller of the metadata chunks (album art, etc.)

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_memory_with_metadata(pData := input_pData; dataSize := input_dataSize; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:1122](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1122) · [dr_flac.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_5d7ff0d83c29226a).

- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1295)

  Opens a FLAC stream with relaxed validation of the header block.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_relaxed(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; container := input_container; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:763](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L763) · [dr_flac.h:805](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c6d3b855e5f36436).

- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1274)

  Opens a FLAC decoder and notifies the caller of the metadata chunks (album art, etc.).

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_with_metadata(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:807](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L807) · [dr_flac.h:865](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L865)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_9705b14678078375).

- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1253)

  The same as drflac_open_with_metadata(), except attempts to open the stream even when a header block is not present.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_open_with_metadata_relaxed(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; container := input_container; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:867](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L867) · [dr_flac.h:875](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_5c14b0e462217f26).

- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1668)

  Reads sample data from the given FLAC decoder, output as interleaved 32-bit floating point PCM.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_f32(pFlac := input_pFlac; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:963](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L963) · [dr_flac.h:990](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_3be7058dbe806c2e).

- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1638)

  Reads sample data from the given FLAC decoder, output as interleaved signed 16-bit PCM.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_s16(pFlac := input_pFlac; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:934](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L934) · [dr_flac.h:961](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_155ab251e562252f).

- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1653)

  Reads sample data from the given FLAC decoder, output as interleaved signed 32-bit PCM.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_s32(pFlac := input_pFlac; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:906](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L906) · [dr_flac.h:931](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_693467a90ba19824).

- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L1623)

  Seeks to the PCM frame at the given index.

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_seek_to_pcm_frame(pFlac := input_pFlac; pcmFrameIndex := input_pcmFrameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:992](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L992) · [dr_flac.h:1009](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1009)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f08afdc52770e901).

- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L1758)

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_version(pMajor := input_pMajor; pMinor := input_pMinor; pRevision := input_pRevision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_flac.h:215](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_6c7fa1baa53efea3).

- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L1735)

  **Call shape:**

  ```lm2
  audio\dr_flac\drflac_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [dr_flac.h:216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c0e6c38a3e9ff2aa).

<a id="example-capi_f08afdc52770e901"></a>
#### Call template: `audio\drflac_seek_to_pcm_frame`

Return to PCM frame zero after reading one frame from a valid in-memory FLAC fixture.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.drflac: pFlac
        c.drflac_uint64: pcmFrameIndex
        return: c.drflac_bool32
        run:
            return: audio\drflac_seek_to_pcm_frame(pFlac := pFlac; pcmFrameIndex := pcmFrameIndex)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pFlac` | Live drflac opened on a complete seekable memory fixture with at least two PCM frames, after successfully reading exactly one PCM frame. |
| `pcmFrameIndex` | `0` — Seek to the first PCM frame. |

Conditions of this example:

- Keep the encoded memory buffer alive, provide a genuinely seekable decoder, and close it with drflac_close.

The check expects the native result: `1`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe decoder currentPCMFrame through the admitted drflac layout after successful seek. | `0` |

[LMX example](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L76)

Test execution status: `NOT_RUN`.

<a id="family-audio-mp3"></a>
### MPEG Audio data

| Arguments | Meaning and use |
| --- | --- |
| `pMP3`, `dec` | dr_mp3 or minimp3 decoder state. |
| `pFilePath`, `file_name`, `pData`, `dataSize`, `buf`, `buf_size` | File or encoded MPEG buffer; buffer sizes are in bytes. |
| `pConfig`, `info`, `pTotalFrameCount` | dr_mp3 output format, minimp3 frame information and the total result’s PCM-frame count. |
| `pBufferOut`, `framesToRead`, `pcm`, `samples` | Output PCM; `framesToRead` counts frames across channels, while `samples` in `mp3dec_ex_read` counts individual samples. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `io`, `callback`, `progress_cb`, `pUserData`, `user_data` | Input, metadata or progress callbacks with user data. |
| `flags`, `pAllocationCallbacks` | Decoding flags and allocation callbacks. |

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L1995)

  Binds a seek table to the decoder.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_bind_seek_table(pMP3 := input_pMP3; seekPointCount := input_seekPointCount; pSeekPoints := input_pSeekPoints)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:544](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L544) · [dr_mp3.h:552](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_ffb82c47e638cc0a).

- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2155)

  Calculates the seekpoints based on PCM frames. This is slow.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_calculate_seek_points(pMP3 := input_pMP3; pSeekPointCount := input_pSeekPointCount; pSeekPoints := input_pSeekPoints)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:533](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L533) · [dr_mp3.h:542](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_02b6cd57bf5d28c2).

- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L1957)

  Frees any memory that was allocated by a public drmp3 API.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_free(p := input_p; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:578](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L578) · [dr_mp3.h:581](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_dca02f86a9ac18f9).

- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2171)

  Calculates the total number of MP3 and PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(pMP3 := input_pMP3; pMP3FrameCount := input_pMP3FrameCount; pPCMFrameCount := input_pPCMFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:525](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L525) · [dr_mp3.h:531](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_5b23779478a1ccfb).

- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2224)

  Calculates the total number of MP3 frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3 := input_pMP3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:519](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L519) · [dr_mp3.h:523](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3af2fcdadc405762).

- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2232)

  Calculates the total number of PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Should be considered a hint. Unreliable for malformed streams. Runs in linear time. Returns 0 on error.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_get_pcm_frame_count(pMP3 := input_pMP3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:513](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L513) · [dr_mp3.h:517](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_d184673810071299).

- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L1980)

  Initializes an MP3 decoder.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init(pMP3 := input_pMP3; onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:445](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L445) · [dr_mp3.h:459](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_e085bfdfad662f72).

- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2071)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init_file(pMP3 := input_pMP3; pFilePath := input_pFilePath; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:483](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_4e5b4cd0e49f2b71).

- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2140)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init_file_w(pMP3 := input_pMP3; pFilePath := input_pFilePath; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:484](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_e2badf4fd026a58a).

- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2057)

  Initializes an MP3 decoder from a file.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata(pMP3 := input_pMP3; pFilePath := input_pFilePath; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:473](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L473) · [dr_mp3.h:480](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3c59bd94c51fe71e).

- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2126)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata_w(pMP3 := input_pMP3; pFilePath := input_pFilePath; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:481](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_f2e026c539af0c54).

- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2108)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init_memory(pMP3 := input_pMP3; pData := input_pData; dataSize := input_dataSize; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:470](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_71510c3f6821670c).

- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2092)

  Initializes an MP3 decoder from a block of memory.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_init_memory_with_metadata(pMP3 := input_pMP3; pData := input_pData; dataSize := input_dataSize; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:461](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L461) · [dr_mp3.h:469](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_dbbf5f7627f74072).

- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2203)

  Allocates a block of memory on the heap.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_malloc(sz := input_sz; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:573](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L573) · [dr_mp3.h:576](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_72b8288581f542a9).

- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1865)

  Opens an decodes an entire MP3 stream as a single operation.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:555](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L555) · [dr_mp3.h:562](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_a73287fd983ed9d4).

- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1843)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:563](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_467d2b60e547912c).

- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1896)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(filePath := input_filePath; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:569](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3b890ca4e6169b3e).

- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1881)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(filePath := input_filePath; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:570](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_fb5ea65dcbaa74b6).

- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1945)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:565](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_96123dd58c6e46f8).

- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1928)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:566](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_6f5de296d84f8864).

- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2038)

  Reads PCM frames as interleaved 32-bit IEEE floating point PCM.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_f32(pMP3 := input_pMP3; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:492](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L492) · [dr_mp3.h:497](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_fceecda4040169b4).

- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2023)

  Reads PCM frames as interleaved signed 16-bit integer PCM.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_s16(pMP3 := input_pMP3; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:499](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L499) · [dr_mp3.h:504](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3ebdcf0c906fed1a).

- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2008)

  Seeks to a specific frame.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_seek_to_pcm_frame(pMP3 := input_pMP3; frameIndex := input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:506](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L506) · [dr_mp3.h:511](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_1b35f3dee35d54f1).

- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2241)

  Uninitializes an MP3 decoder.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_uninit(pMP3 := input_pMP3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:487](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L487) · [dr_mp3.h:490](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_a101fa4df106c49e).

- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2255)

  End Inline

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_version(pMajor := input_pMajor; pMinor := input_pMinor; pRevision := input_pRevision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:238](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L238) · [dr_mp3.h:241](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_9d5683221e476793).

- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2212)

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [dr_mp3.h:242](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_03e76879a2152b91).

- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2190)

  Reads a frame from a low level decoder.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3dec_decode_frame(dec := input_dec; mp3 := input_mp3; mp3_bytes := input_mp3_bytes; pcm := input_pcm; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:308](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L308) · [dr_mp3.h:309](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_decf731eafcbadf0).

- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L1910)

  Helper for converting between f32 and s16.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3dec_f32_to_s16(in := input_in; out := input_out; num_samples := input_num_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L311) · [dr_mp3.h:312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_bca8f284b0f812cd).

- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2265)

  Initializes a low level decoder.

  **Call shape:**

  ```lm2
  audio\dr_mp3\drmp3dec_init(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dr_mp3.h:305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L305) · [dr_mp3.h:306](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_bd4b77ae672c761d).

- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L50149)

  Decodes one MPEG frame, first locating the next frame and skipping any leading garbage or ID3v2 tag.

  **Result:** number of PCM samples per channel, or 0 on error/EOF

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_decode_frame(dec := input_dec; mp3 := input_mp3; mp3_bytes := input_mp3_bytes; pcm := input_pcm; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_78e4e0e0ed659329).

- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L49875)

  stdio versions of file detect, load, iterate and stream

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_detect(file_name := input_file_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b313b25441d4e1f5).

- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L49925)

  detect mp3/mpa format

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_detect_buf(buf := input_buf; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_7e39e65659d399ff).

- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L50071)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_detect_cb(io := input_io; buf := input_buf; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b5821f136a1da6ac).

- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L49885)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_detect_w(file_name := input_file_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_4dc354e12a705be6).

- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L50198)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_close(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_e09c6536df236407).

- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L49970)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_open(dec := input_dec; file_name := input_file_name; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_52d2135103a491db).

- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L49987)

  streaming decoder with seeking capability

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_open_buf(dec := input_dec; buf := input_buf; buf_size := input_buf_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_bbb82ed76de042e8).

- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L50041)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_open_cb(dec := input_dec; io := input_io; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_56c1d346c362e5a7).

- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L50001)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_open_w(dec := input_dec; file_name := input_file_name; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_9bc6cfce8e6365db).

- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L50027)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_read(dec := input_dec; buf := input_buf; samples := input_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_d90207d202d0351e).

- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L50057)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_read_frame(dec := input_dec; buf := input_buf; frame_info := input_frame_info; max_samples := input_max_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b27b07194f0c01b3).

- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L50013)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_ex_seek(dec := input_dec; position := input_position)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_006e1e36ac88decf).

- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L49912)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_f32_to_s16(in := input_in; out := input_out; num_samples := input_num_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_688dd86b048a6b71).

- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L50207)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_init(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_826d8c880af3e96c).

- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L49899)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_iterate(file_name := input_file_name; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_48960870eab676e3).

- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L49942)

  iterate through frames

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_iterate_buf(buf := input_buf; buf_size := input_buf_size; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_5c23372f0261e08c).

- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L50089)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_iterate_cb(io := input_io; buf := input_buf; buf_size := input_buf_size; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_e2a7abe504114a0c).

- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L49956)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_iterate_w(file_name := input_file_name; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_49daa7512a1cc6a1).

- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L50107)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_load(dec := input_dec; file_name := input_file_name; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_412788c6a4131acd).

- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L50128)

  decode whole buffer block

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_load_buf(dec := input_dec; buf := input_buf; buf_size := input_buf_size; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_d1c3fc89c8031670).

- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L50189)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_load_cb(dec := input_dec; io := input_io; buf := input_buf; buf_size := input_buf_size; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b387f78a758f511f).

- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L50167)

  **Call shape:**

  ```lm2
  audio\minimp3\mp3dec_load_w(dec := input_dec; file_name := input_file_name; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_09ef368158620a73).

<a id="example-capi_decf731eafcbadf0"></a>
#### Call template: `audio\drmp3dec_decode_frame`

A sixteen-byte zero buffer contains no MPEG audio frame and yields zero decoded PCM frames.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.drmp3dec: dec
        c.lmx_media_dr_mp3_readonly_drmp3_uint8_7c9eade593: mp3
        int: mp3_bytes
        @: pcm
        @c.drmp3dec_frame_info: info
        return: int
        run:
            return: audio\drmp3dec_decode_frame(dec := dec; mp3 := mp3; mp3_bytes := mp3_bytes; pcm := pcm; info := info)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `dec` | Writable drmp3dec initialized with drmp3dec_init before the call. |
| `mp3` | Exactly 16 readable zero bytes. |
| `mp3_bytes` | `16` — Actual input length. |
| `pcm` | Writable PCM buffer large enough for DRMP3_MAX_SAMPLES_PER_FRAME in the configured sample representation. |
| `info` | Writable drmp3dec_frame_info initialized to a sentinel state. |

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe the layer field written to info; zero means no frame layer was recognized. | `0` |

[LMX example](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L67) · [LMX test](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L90)

Test execution status: `NOT_RUN`.

<a id="example-capi_7e39e65659d399ff"></a>
#### Call template: `audio\mp3dec_detect_buf`

Sixteen zero bytes contain neither an ID3 tag nor a valid MPEG audio frame.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_media_minimp3_readonly_uint8_t_1a2725103c: buf
        size_t: buf_size
        return: int
        run:
            return: audio\mp3dec_detect_buf(buf := buf; buf_size := buf_size)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `buf` | Exactly 16 readable zero bytes. |
| `buf_size` | `16` — Actual byte count. |

The check expects the native result: `-4`.

[LMX example](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L64)

Test execution status: `NOT_RUN`.

<a id="family-audio-buffer"></a>
### PCM buffers

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | PCM source and its current read position. |
| `pFramesOut`, `frameCount` | Output buffer, requested PCM frames and actual frames read. |
| `loop` | Allows reading to wrap to the buffer beginning at its end. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41974)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_audio_buffer_read_pcm_frames(pAudioBuffer := input_pAudioBuffer; pFramesOut := input_pFramesOut; frameCount := input_frameCount; loop := input_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5950)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_521a9bfbad8a2922).

- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42028)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(pAudioBufferRef := input_pAudioBufferRef; pFramesOut := input_pFramesOut; frameCount := input_frameCount; loop := input_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5914)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_79fc9e7e632c09e1).

<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42510)

  Must support pFramesOut = NULL in which case a forward seek should be performed.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_data_source_read_pcm_frames(pDataSource := input_pDataSource; pFramesOut := input_pFramesOut; frameCount := input_frameCount; pFramesRead := input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5876) · [miniaudio.h:5876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a52772972a3599e4).

<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | PCM registration specifies manager, name, data, format, channels and sample rate in Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45285)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(pDataBuffer := input_pDataBuffer; pFramesOut := input_pFramesOut; frameCount := input_frameCount; pFramesRead := input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10579)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_790295cf67e1abf5).

- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45379)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_read_pcm_frames(pDataSource := input_pDataSource; pFramesOut := input_pFramesOut; frameCount := input_frameCount; pFramesRead := input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10610)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b68ccfc5a649d700).

- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45473)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_read_pcm_frames(pDataStream := input_pDataStream; pFramesOut := input_pFramesOut; frameCount := input_frameCount; pFramesRead := input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10594)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_95f0b9656a4f556e).

- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L44994)

  Does not copy. Increments the reference count if already exists and returns MA_SUCCESS.

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data(pResourceManager := input_pResourceManager; pName := input_pName; pData := input_pData; frameCount := input_frameCount; format := input_format; channels := input_channels; sampleRate := input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10564) · [miniaudio.h:10564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10564)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ead7284cebdfbfae).

- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L45138)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data_w(pResourceManager := input_pResourceManager; pName := input_pName; pData := input_pData; frameCount := input_frameCount; format := input_format; channels := input_channels; sampleRate := input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10565)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_50c0cff205c65dc1).

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
