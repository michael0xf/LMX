# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A decoder reads compressed bytes from memory, a file or read methods and writes PCM to an output buffer. The returned frame count gives the amount actually produced; the next read continues using the same decoder state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L905) | Load audio sources and schedule playback/mixing through owned engine objects. |
| dr_flac | [Help](../../docs/core_catalog/bindings/media_dr_flac.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_flac.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1481) | Decode FLAC from explicit streams or memory and seek in PCM frames rather than interleaved individual samples. |
| dr_mp3 | [Help](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_mp3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2234) | Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage. |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_wav.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2886) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| minimp3 | [Help](../../docs/core_catalog/bindings/media_minimp3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_minimp3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L56389) | Detect and decode MPEG audio from explicit memory buffers or streams. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L58342) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43418)

  **Call shape [`ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43418):**

  ```lm2
  audio\miniaudio\ma_decoding_backend_config_init(input_preferredFormat input_seekPointCount)
  ```

  **Implementation in header:** [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63087)

  Source: [miniaudio.h:9967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9967) · [miniaudio.h:63087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L63087)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_96dc4eaa8fa25a04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L43155)

  **Call shape [`ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L43155):**

  ```lm2
  audio\miniaudio\ma_decode_file(input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Implementation in header:** [miniaudio.h:68015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68015)

  Source: [miniaudio.h:10120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10120) · [miniaudio.h:10011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10011)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_91b60f0ddd265fcb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52145)

  Helper for opening and decoding a file into a heap allocated block of memory. Free the returned pointer with ma_free(). On input, pConfig should be set to what you want. On output it will be set to what you got.

  **Call shape [`ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52145):**

  ```lm2
  audio\miniaudio\ma_decode_from_vfs(input_pVFS input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Implementation in header:** [miniaudio.h:67990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67990)

  Source: [miniaudio.h:10115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10115) · [miniaudio.h:10119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10119)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a348ed08f04d9605).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L43264)

  **Call shape [`ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L43264):**

  ```lm2
  audio\miniaudio\ma_decode_memory(input_pData input_dataSize input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Implementation in header:** [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68020)

  Source: [miniaudio.h:10121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10121) · [miniaudio.h:68020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68020)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f5901d21eedef23b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43505)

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

  Supply audio files and select a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43505):**

  ```lm2
  audio\miniaudio\ma_decoder_config_init(input_outputFormat input_outputChannels input_outputSampleRate)
  ```

  **Implementation in header:** [miniaudio.h:63099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63099)

  Source: [miniaudio.h:10049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10049) · [simple_mixing.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_mixing.c#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_20b67e7955ddb3b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52510)

  **Call shape [`ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52510):**

  ```lm2
  audio\miniaudio\ma_decoder_config_init_default()
  ```

  **Implementation in header:** [miniaudio.h:63114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63114)

  Source: [miniaudio.h:10050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46eb0b0aa08e46d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47741)

  Retrieves the number of frames that can be read before reaching the end.

  **Call shape [`ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47741):**

  ```lm2
  audio\miniaudio\ma_decoder_get_available_frames(input_pDecoder input_pAvailableFrames)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This calls `ma_decoder_get_length_in_pcm_frames()` so you need to be aware of the rules for that function, in
  particular ensuring you do not call it on streams of an undefined length, such as internet radio.

  If the total length of the decoder cannot be retrieved, such as with Vorbis decoders, `MA_NOT_IMPLEMENTED` will be
  returned.

  </details>

  **Implementation in header:** [miniaudio.h:67881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67881)

  Source: [miniaudio.h:10104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10104) · [miniaudio.h:10113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8f2313698877c114).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47754)

  Retrieves the current position of the read cursor in PCM frames.

  **Call shape [`ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47754):**

  ```lm2
  audio\miniaudio\ma_decoder_get_cursor_in_pcm_frames(input_pDecoder input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:67825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67825)

  Source: [miniaudio.h:10083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10083) · [miniaudio.h:10086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f91692c53f2c7b62).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47727)

  Retrieves the decoder's output data format.

  **Call shape [`ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47727):**

  ```lm2
  audio\miniaudio\ma_decoder_get_data_format(input_pDecoder input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:67800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67800)

  Source: [miniaudio.h:10078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10078) · [miniaudio.h:10081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_05d1a92e63d6736c).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47767)

  Retrieves the length of the decoder in PCM frames.

  **Call shape [`ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47767):**

  ```lm2
  audio\miniaudio\ma_decoder_get_length_in_pcm_frames(input_pDecoder input_pLength)
  ```

  <a id="worked-capi_f6ef15ef3ff2a9e5"></a>
  **LMX example · `ma_decoder_get_length_in_pcm_frames`**

  A decoder reads a three-second WAV at 16,000 frames per second. Pass a slot for the decoded length.

  ```lm2
  DecodedLength:
      @audio\miniaudio\ma_decoder: decoder
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_decoder_get_length_in_pcm_frames(decoder frames)
  ```

  Status 0 yields 48,000 frames. Use this count to size the output array.

  <details>
  <summary>Details from the library documentation</summary>

  Do not call this on streams of an undefined length, such as internet radio.

  If the length is unknown or an error occurs, 0 will be returned.

  This will always return 0 for Vorbis decoders. This is due to a limitation with stb_vorbis in push mode which is what miniaudio
  uses internally.

  For MP3's, this will decode the entire file. Do not call this in time critical scenarios.

  This function is not thread safe without your own synchronization.

  </details>

  **Implementation in header:** [miniaudio.h:67842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67842)

  Source: [miniaudio.h:10088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10088) · [miniaudio.h:10102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6ef15ef3ff2a9e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43329)

  **Call shape [`ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43329):**

  ```lm2
  audio\miniaudio\ma_decoder_init(input_onRead input_onSeek input_pUserData input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-66581)

  Source: [miniaudio.h:10052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10052) · [miniaudio.h:66581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L66581)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ba8b20bfd0e7977).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L43109)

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

  Supply an audio file and a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L43109):**

  ```lm2
  audio\miniaudio\ma_decoder_init_file(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67295)

  Source: [miniaudio.h:10056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10056) · [simple_playback.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback.c#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1cecd47770daf344).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43281)

  **Call shape [`ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43281):**

  ```lm2
  audio\miniaudio\ma_decoder_init_file_w(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67437)

  Source: [miniaudio.h:10057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10057) · [miniaudio.h:10011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10011)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab434cf2dc14a3ff).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L43244)

  **Call shape [`ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L43244):**

  ```lm2
  audio\miniaudio\ma_decoder_init_memory(input_pData input_dataSize input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-66700)

  Source: [miniaudio.h:10053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10053) · [miniaudio.h:66700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L66700)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0581f1c5e110282b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52106)

  **Call shape [`ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52106):**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67045)

  Source: [miniaudio.h:10054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10054) · [miniaudio.h:10011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10011)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_899020f987b6a9a6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52199)

  **Call shape [`ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52199):**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67176)

  Source: [miniaudio.h:10055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10055) · [miniaudio.h:10011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10011)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_002ba43ed9701840).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47705)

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

  Supply an audio file and a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47705):**

  ```lm2
  audio\miniaudio\ma_decoder_read_pcm_frames(input_pDecoder input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is not thread safe without your own synchronization.

  </details>

  **Implementation in header:** [miniaudio.h:67590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67590)

  Source: [miniaudio.h:10064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10064) · [miniaudio.h:10069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10069)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b17b92db3bb2d1d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47683)

  Seeks to a PCM frame based on its absolute index.

  **Call shape [`ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47683):**

  ```lm2
  audio\miniaudio\ma_decoder_seek_to_pcm_frame(input_pDecoder input_frameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is not thread safe without your own synchronization.

  </details>

  **Implementation in header:** [miniaudio.h:67758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67758)

  Source: [miniaudio.h:10071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10071) · [miniaudio.h:10076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a10f3dcaf3f9b603).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53885)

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

  Supply an audio file and a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53885):**

  ```lm2
  audio\miniaudio\ma_decoder_uninit(input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67563)

  Source: [miniaudio.h:10059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10059) · [miniaudio.h:10062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10062)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8ccdd0c02ce05d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Open WAV, requested PCM-frame count and output buffer large enough for all channels. |
| `filename`, `path`, `data`, `dataSize`, `src` | File, encoded in-memory WAV or SDL stream; `dataSize` is a byte count. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Output properties: channels, sample rate in Hz and total PCM-frame count. |
| `spec`, `audio_buf`, `audio_len` | SDL returns the format, allocated PCM buffer and its byte size. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Input and allocation callbacks; user data is passed to the callbacks. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L58738)

  Loads a WAV from a file path.

  **Result:** true on success. `audio_buf` will be filled with a pointer to an
  allocated buffer containing the audio data, and `audio_len` is
  filled with the length of that audio buffer in bytes.

  This function returns false if the .WAV file cannot be opened,
  uses an unknown data format, or is corrupt; call SDL_GetError()
  for more information.

  When the application is done with the data returned in
  `audio_buf`, it should call SDL_free() to dispose of it.

  **Call shape [`SDL_LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L58738):**

  ```lm2
  audio\sdl\LoadWAV(input_path input_spec input_audio_buf input_audio_len)
  ```

  <a id="worked-capi_0c91dc97821361fb"></a>
  **LMX example · `SDL_LoadWAV`**

  Open a WAV chime. Supply a C filename, a format record, a null audio pointer slot and a byte count field.

  ```lm2
  LoadChime:
      const_char_ptr: filename
      @audio\sdl\SDL_AudioSpec: format
      @@audio\sdl\Uint8: data
      @audio\sdl\Uint32: bytes
      return: native_bool
      run:
          return: audio\sdl\LoadWAV(filename format data bytes)
  ```

  On success SDL fills all three outputs. Release the returned audio buffer with SDL_free after playback.

  <details>
  <summary>Details from the library documentation</summary>

  This is a convenience function that is effectively the same as:

  ```c
  SDL_LoadWAV_IO(SDL_IOFromFile(path, "rb"), true, spec, audio_buf, audio_len);
  ```

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_free
  sa: SDL_LoadWAV_IO

  </details>

  **C implementation:** [SDL_wave.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_wave.c&lang=en#line-2146)

  Source: [SDL_audio.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2244) · [SDL_audio.h:2278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c91dc97821361fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_LoadWAV](https://wiki.libsdl.org/SDL3/SDL_LoadWAV) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L58981)

  Load the audio data of a WAVE file into memory.

  **Result:** true on success. `audio_buf` will be filled with a pointer to an
  allocated buffer containing the audio data, and `audio_len` is
  filled with the length of that audio buffer in bytes.

  This function returns false if the .WAV file cannot be opened,
  uses an unknown data format, or is corrupt; call SDL_GetError()
  for more information.

  When the application is done with the data returned in
  `audio_buf`, it should call SDL_free() to dispose of it.

  **Call shape [`SDL_LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L58981):**

  ```lm2
  audio\sdl\LoadWAV_IO(input_src input_closeio input_spec input_audio_buf input_audio_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Loading a WAVE file requires `src`, `spec`, `audio_buf` and `audio_len` to
  be valid pointers. The entire data portion of the file is then loaded into
  memory and decoded if necessary.

  Supported formats are RIFF WAVE files with the formats PCM (8, 16, 24, and
  32 bits), IEEE Float (32 bits), Microsoft ADPCM and IMA ADPCM (4 bits), and
  A-law and mu-law (8 bits). Other formats are currently unsupported and
  cause an error.

  If this function succeeds, the return value is zero and the pointer to the
  audio data allocated by the function is written to `audio_buf` and its
  length in bytes to `audio_len`. The SDL_AudioSpec members `freq`,
  `channels`, and `format` are set to the values of the audio data in the
  buffer.

  It's necessary to use SDL_free() to free the audio data returned in
  `audio_buf` when it is no longer used.

  Because of the underspecification of the .WAV format, there are many
  problematic files in the wild that cause issues with strict decoders. To
  provide compatibility with these files, this decoder is lenient in regards
  to the truncation of the file, the fact chunk, and the size of the RIFF
  chunk. The hints `SDL_HINT_WAVE_RIFF_CHUNK_SIZE`,
  `SDL_HINT_WAVE_TRUNCATION`, and `SDL_HINT_WAVE_FACT_CHUNK` can be used to
  tune the behavior of the loading process.

  Any file that is invalid (due to truncation, corruption, or wrong values in
  the headers), too big, or unsupported causes an error. Additionally, any
  critical I/O error from the data source will terminate the loading process
  with an error. The function returns NULL on error and in all cases (with
  the exception of `src` being NULL), an appropriate error message will be
  set.

  It is required that the data source supports seeking.

  Example:

  ```c
  SDL_LoadWAV_IO(SDL_IOFromFile("sample.wav", "rb"), true, &spec, &buf, &len);
  ```

  Note that the SDL_LoadWAV function does this same thing for you, but in a
  less messy way:

  ```c
  SDL_LoadWAV("sample.wav", &spec, &buf, &len);
  ```

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_free
  sa: SDL_LoadWAV

  </details>

  **C implementation:** [SDL_wave.c:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_wave.c&lang=en#line-2088)

  Source: [SDL_audio.h:2164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2164) · [SDL_audio.h:2242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1d97068500936de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_LoadWAV_IO](https://wiki.libsdl.org/SDL3/SDL_LoadWAV_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1131)

  Load a WAV file from disk or memory.

  **Call shape [`cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1131):**

  ```lm2
  audio\cute_sound\cs_load_wav(input_path input_err)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Supported WAV formats:
  - PCM 8-bit unsigned
  - PCM 16-bit signed
  - PCM 24-bit signed
  - PCM 32-bit signed
  - IEEE float 32-bit
  - IEEE float 64-bit

  Only mono and stereo channel configurations are supported.

  </details>

  **Implementation in header:** [cute_sound.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1573)

  Source: [cute_sound.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L226) · [cute_sound.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_0e9a258fd43788d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1256)

  Provides the ability to use cs_load_wav with an SDL_RWops object.

  **Call shape [`cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1256):**

  ```lm2
  audio\cute_sound\cs_load_wav_rw(input_context input_err)
  ```

  **Implementation in header:** [cute_sound.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1783)

  Source: [cute_sound.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L255) · [cute_sound.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1bd191ee30ad090b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1153)

  **Call shape [`cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1153):**

  ```lm2
  audio\cute_sound\cs_read_mem_wav(input_memory input_size input_err)
  ```

  **Implementation in header:** [cute_sound.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1592)

  Source: [cute_sound.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_f27bdb9f5215efae).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_cute_sound_wav"></a>
  **Load a WAV source without an audio device**

  Read an in-memory WAV containing four mono samples. Loading a source separately from playback lets an application prepare audio in advance.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/bundles_extra_cute_sound.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsCuteSoundWav:
      return: int
      run:
          audio\cute_sound\cs_error_t: error
          @audio\cute_sound\cs_audio_source_t: source audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] length(SystemsFixtures\wav) @error)
          Standard\assert(source != 0 && error = CuteSoundNative\CUTE_SOUND_ERROR_NONE())
          Standard\assert(audio\cute_sound\cs_get_sample_rate(source) = 8000 && audio\cute_sound\cs_get_channel_count(source) = 1)
          Standard\assert(audio\cute_sound\cs_get_sample_count(source) = 4)
          audio\cute_sound\cs_free_audio_source(source)
          Standard\assert(audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] 8 @error) = 0)
          Standard\assert(error = CuteSoundNative\CUTE_SOUND_ERROR_THE_FILE_IS_NOT_A_WAV_FILE())
          Standard\puts("cute_sound source: 8000 Hz, mono, 4 samples")
          return: 0
  ```

  The source reports 8000 Hz, one channel and four samples. A truncated header is rejected; release the valid source without starting a device.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.lm3&lang=en&ref=main#line-1)

- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3328)

  **Call shape [`drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3328):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8332)

  Source: [dr_wav.h:1302](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f5fcd4760cf15ddf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)

- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3352)

  Opens and reads an entire wav file in a single operation.

  **Call shape [`drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3352):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

  </details>

  **Implementation in header:** [dr_wav.h:8311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8311)

  Source: [dr_wav.h:1296](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1296) · [dr_wav.h:1301](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_77ff4621b798a080).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)

- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3305)

  **Call shape [`drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3305):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8353)

  Source: [dr_wav.h:1303](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_167eb6d7fe93afa5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)

- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3170)

  **Call shape [`drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3170):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8396)

  Source: [dr_wav.h:1311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f35251402823d34b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_file_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)

- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3281)

  **Call shape [`drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3281):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8461)

  Source: [dr_wav.h:1314](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ca17a62c788ce4c2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_file_and_read_pcm_frames_f32_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)

- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3153)

  Opens and decodes an entire wav file in a single operation.

  **Call shape [`drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3153):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

  </details>

  **Implementation in header:** [dr_wav.h:8375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8375)

  Source: [dr_wav.h:1305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1305) · [dr_wav.h:1310](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_74821280f041fba7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_file_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)

- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3264)

  **Call shape [`drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3264):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8440)

  Source: [dr_wav.h:1313](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_c1af2b5ae0c356ca).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_file_and_read_pcm_frames_s16_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)

- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3135)

  **Call shape [`drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3135):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8417)

  Source: [dr_wav.h:1312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6052c3db8740cc7b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_file_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)

- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3247)

  **Call shape [`drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3247):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8482)

  Source: [dr_wav.h:1315](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_eed503c64fe737a3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_file_and_read_pcm_frames_s32_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)

- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3210)

  **Call shape [`drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3210):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8526)

  Source: [dr_wav.h:1323](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0c84cea94cae767c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_memory_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)

- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3191)

  Opens and decodes an entire wav file from a block of memory in a single operation.

  **Call shape [`drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3191):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

  </details>

  **Implementation in header:** [dr_wav.h:8505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8505)

  Source: [dr_wav.h:1317](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1317) · [dr_wav.h:1322](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_117d7d0a27773e19).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_memory_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)

- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3229)

  **Call shape [`drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3229):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8547)

  Source: [dr_wav.h:1324](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_913fb1d9b85f4ca0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_open_memory_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)

- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3782)

  Reads up to the specified number of PCM frames from the WAV file.

  **Call shape [`drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3782):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The output data will be in the file's internal format, converted to native-endian byte order. Use
  drwav_read_pcm_frames_s16/f32/s32() to read data in a specific format.

  If the return value is less than <framesToRead> it means the end of the file has been reached or
  you have requested more PCM frames than can possibly fit in the output buffer.

  This function will only work when sample data is of a fixed size and uncompressed. If you are
  using a compressed format consider using drwav_read_raw() or drwav_read_pcm_frames_s16/s32/f32().

  pBufferOut can be NULL in which case a seek will be performed.

  </details>

  **Implementation in header:** [dr_wav.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6067)

  Source: [dr_wav.h:1072](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1072) · [dr_wav.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_3a67d69966095e3f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)

- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3789)

  **Call shape [`drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3789):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6051)

  Source: [dr_wav.h:1088](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ddb265b12d242270).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)

- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3869)

  Reads a chunk of audio data and converts it to IEEE 32-bit floating point samples.

  **Call shape [`drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3869):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of PCM frames actually read.

  If the return value is less than <framesToRead> it means the end of the file has been reached.

  </details>

  **Implementation in header:** [dr_wav.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7566)

  Source: [dr_wav.h:1165](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1165) · [dr_wav.h:1174](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_22fbebefbef5e9eb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)

- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L3876)

  **Call shape [`drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L3876):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7614)

  Source: [dr_wav.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_12f5ed0e72f48cf0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_f32be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)

- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L3883)

  **Call shape [`drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L3883):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7604)

  Source: [dr_wav.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_90046c70917c294d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_f32le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)

- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3796)

  **Call shape [`drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3796):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:6009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6009)

  Source: [dr_wav.h:1087](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_85c25c75e85248bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)

- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3811)

  Reads a chunk of audio data and converts it to signed 16-bit PCM samples.

  **Call shape [`drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3811):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of PCM frames actually read.

  If the return value is less than <framesToRead> it means the end of the file has been reached.

  </details>

  **Implementation in header:** [dr_wav.h:7121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7121)

  Source: [dr_wav.h:1130](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1130) · [dr_wav.h:1139](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_320367d21209cd34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)

- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L3818)

  **Call shape [`drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L3818):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7173)

  Source: [dr_wav.h:1141](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_eea3e89123a29b8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_s16be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)

- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L3825)

  **Call shape [`drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L3825):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7163)

  Source: [dr_wav.h:1140](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6fd5eea3255302be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_s16le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)

- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3840)

  Reads a chunk of audio data and converts it to signed 32-bit PCM samples.

  **Call shape [`drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3840):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of PCM frames actually read.

  If the return value is less than <framesToRead> it means the end of the file has been reached.

  </details>

  **Implementation in header:** [dr_wav.h:8005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8005)

  Source: [dr_wav.h:1200](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1200) · [dr_wav.h:1209](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9752ad971985c899).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)

- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L3847)

  **Call shape [`drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L3847):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:8053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8053)

  Source: [dr_wav.h:1211](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_db39b5f2ce2827fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_s32be](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)

- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L3854)

  **Call shape [`drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L3854):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8043)

  Source: [dr_wav.h:1210](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6fe3860e12a2027f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_pcm_frames_s32le](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)

- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4242)

  Reads raw audio data.

  **Call shape [`drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4242):**

  ```lm2
  audio\dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the lowest level function for reading audio data. It simply reads the given number of
  bytes of the raw internal sample data.

  Consider using drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() or drwav_read_pcm_frames_f32() for
  reading sample data in a consistent format.

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of bytes actually read.

  </details>

  **Implementation in header:** [dr_wav.h:5943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5943)

  Source: [dr_wav.h:1057](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1057) · [dr_wav.h:1070](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9fc407beecafe0c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_read_raw](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070)

<a id="family-audio-ogg"></a>
### Ogg data

| Arguments | Meaning and use |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Ogg source: file, SDL stream or `memory` buffer of `size` bytes. |
| `err` | Destination for an error message; a successful call returns loaded audio data. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1124)

  If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

  **Call shape [`cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1124):**

  ```lm2
  audio\cute_sound\cs_load_ogg(input_path input_err)
  ```

  <a id="worked-capi_4ad2585d388c7fbc"></a>
  **LMX example · `cs_load_ogg`**

  Save the address returned by `cs_load_ogg` and check it before accessing the data.

  ```lm2
  @audio\cute_sound\cs_audio_source_t: address audio\cute_sound\cs_load_ogg(path err)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [cute_sound.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1872)

  Source: [cute_sound.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L243) · [cute_sound.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4ad2585d388c7fbc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1268)

  Provides the ability to use cs_load_ogg with an SDL_RWops object.

  **Call shape [`cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1268):**

  ```lm2
  audio\cute_sound\cs_load_ogg_rw(input_rw input_err)
  ```

  **Implementation in header:** [cute_sound.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1884)

  Source: [cute_sound.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L260) · [cute_sound.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_9b6f2eef056c4204).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1146)

  If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

  **Call shape [`cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1146):**

  ```lm2
  audio\cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
  ```

  **Implementation in header:** [cute_sound.h:1799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1799)

  Source: [cute_sound.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L1795) · [cute_sound.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_8168050afbc0dc42).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2156)

  Closes the given FLAC decoder.

  **Call shape [`drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2156):**

  ```lm2
  audio\dr_flac\drflac_close(input_pFlac)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFlac (in)
  The decoder to close.

  Remarks
  -------
  This will destroy the decoder object.

  See Also
  --------
  drflac_open()
  drflac_open_with_metadata()
  drflac_open_file()
  drflac_open_file_w()
  drflac_open_file_with_metadata()
  drflac_open_file_with_metadata_w()
  drflac_open_memory()
  drflac_open_memory_with_metadata()

  </details>

  **Implementation in header:** [dr_flac.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9587)

  Source: [dr_flac.h:877](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L877) · [dr_flac.h:903](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_fd74c21c47a41fe2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_close](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L903)

- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2021)

  Frees memory that was allocated internally by dr_flac.

  **Call shape [`drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2021):**

  ```lm2
  audio\dr_flac\drflac_free(input_p input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set pAllocationCallbacks to the same object that was passed to drflac_open_*_and_read_pcm_frames_*(). If you originally passed in NULL, pass in NULL for this.

  </details>

  **Implementation in header:** [dr_flac.h:12946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12946)

  Source: [dr_flac.h:1201](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1201) · [dr_flac.h:1206](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_b8ac4e94f7c1f22e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_free](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1206)

- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2036)

  Initializes a cuesheet track iterator. This can be used for iterating over the cuesheet tracks in a CUESHEET metadata block.

  **Call shape [`drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2036):**

  ```lm2
  audio\dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
  ```

  **Implementation in header:** [dr_flac.h:12999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12999)

  Source: [dr_flac.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1255) · [dr_flac.h:1259](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_9a30ab5a82f773fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_init_cuesheet_track_iterator](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1259)

- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2123)

  Initializes a vorbis comment iterator. This can be used for iterating over the vorbis comments in a VORBIS_COMMENT metadata block.

  **Call shape [`drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2123):**

  ```lm2
  audio\dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
  ```

  **Implementation in header:** [dr_flac.h:12958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12958)

  Source: [dr_flac.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1216) · [dr_flac.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_af1c823c0d985232).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_init_vorbis_comment_iterator](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1220)

- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2050)

  Goes to the next cuesheet track in the given iterator. If DRFLAC_FALSE is returned it means there are no more comments.

  **Call shape [`drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2050):**

  ```lm2
  audio\dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
  ```

  **Implementation in header:** [dr_flac.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-13009)

  Source: [dr_flac.h:1261](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1261) · [dr_flac.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_a992fafae4402adf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_next_cuesheet_track](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1262)

- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2137)

  Goes to the next vorbis comment in the given iterator. If null is returned it means there are no more comments. The returned string is NOT null terminated.

  **Call shape [`drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2137):**

  ```lm2
  audio\dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
  ```

  **Implementation in header:** [dr_flac.h:12968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12968)

  Source: [dr_flac.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1222) · [dr_flac.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f8b08c531ffee621).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_next_vorbis_comment](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1226)

- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1935)

  Opens a FLAC decoder.

  **Call shape [`drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1935):**

  ```lm2
  audio\dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  onRead (in)
  The function to call when data needs to be read from the client.

  onSeek (in)
  The function to call when the read position of the client data needs to move.

  onTell (in)
  The function to call when the read position of the client needs to be queried.

  pUserData (in, optional)
  A pointer to application defined data that will be passed to onRead and onSeek.

  pAllocationCallbacks (in, optional)
  A pointer to application defined callbacks for managing memory allocations.

  Return Value
  ------------
  Returns a pointer to an object representing the decoder.

  Remarks
  -------
  Close the decoder with `drflac_close()`.

  `pAllocationCallbacks` can be NULL in which case it will use `DRFLAC_MALLOC`, `DRFLAC_REALLOC` and `DRFLAC_FREE`.

  This function will automatically detect whether or not you are attempting to open a native or Ogg encapsulated FLAC, both of which should work seamlessly
  without any manual intervention. Ogg encapsulation also works with multiplexed streams which basically means it can play FLAC encoded audio tracks in videos.

  This is the lowest level function for opening a FLAC stream. You can also use `drflac_open_file()` and `drflac_open_memory()` to open the stream from a file or
  from a block of memory respectively.

  The STREAMINFO block must be present for this to succeed. Use `drflac_open_relaxed()` to open a FLAC stream where the header may not be present.

  Use `drflac_open_with_metadata()` if you need access to metadata.

  Seek Also
  ---------
  drflac_open_file()
  drflac_open_memory()
  drflac_open_with_metadata()
  drflac_close()

  </details>

  **Implementation in header:** [dr_flac.h:9569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9569)

  Source: [dr_flac.h:710](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L710) · [dr_flac.h:761](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_e55c01161d8af916).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L761)

- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2009)

  Same as drflac_open_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape [`drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2009):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12789)

  Source: [dr_flac.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1178) · [dr_flac.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1179)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_89b4dc8f781f88b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1179)

- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1960)

  Same as drflac_open_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape [`drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1960):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12767)

  Source: [dr_flac.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1175) · [dr_flac.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_1100b14cd28755b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1176)

- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1985)

  Opens a FLAC stream from the given callbacks and fully decodes it in a single operation. The return value is a pointer to the sample data as interleaved signed 32-bit PCM. The returned data must be freed with drflac_free().

  **Call shape [`drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1985):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can pass in custom memory allocation callbacks via the pAllocationCallbacks parameter. This can be NULL in which
  case it will use DRFLAC_MALLOC, DRFLAC_REALLOC and DRFLAC_FREE.

  Sometimes a FLAC file won't keep track of the total sample count. In this situation the function will continuously
  read samples into a dynamically sized buffer on the heap until no samples are left.

  Do not call this function on a broadcast type of stream (like internet radio streams and whatnot).

  </details>

  **Implementation in header:** [dr_flac.h:12745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12745)

  Source: [dr_flac.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1161) · [dr_flac.h:1173](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_d0eded0a34f584ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1173)

- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1664)

  Opens a FLAC decoder from the file at the given path.

  **Call shape [`drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1664):**

  ```lm2
  audio\dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFileName (in)
  The path of the file to open, either absolute or relative to the current directory.

  pAllocationCallbacks (in, optional)
  A pointer to application defined callbacks for managing memory allocations.

  Return Value
  ------------
  A pointer to an object representing the decoder.

  Remarks
  -------
  Close the decoder with drflac_close().

  Remarks
  -------
  This will hold a handle to the file until the decoder is closed with drflac_close(). Some platforms will restrict the number of files a process can have open
  at any given time, so keep this mind if you have many decoders open at the same time.

  See Also
  --------
  drflac_open_file_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Implementation in header:** [dr_flac.h:9364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9364)

  Source: [dr_flac.h:1014](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1014) · [dr_flac.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1049)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_541b7bb70ab5f213).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1049)

- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1719)

  Same as drflac_open_file_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape [`drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1719):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12856)

  Source: [dr_flac.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1188) · [dr_flac.h:1189](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_7aaf991770aa51a3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1189)

- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1683)

  Same as drflac_open_file_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape [`drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1683):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12834)

  Source: [dr_flac.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1185) · [dr_flac.h:1186](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1186)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_154eaa19d93be1fa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1186)

- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1701)

  Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a file.

  **Call shape [`drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1701):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12812)

  Source: [dr_flac.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1182) · [dr_flac.h:1183](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1183)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_494f31faa603ddb6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1183)

- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1845)

  **Call shape [`drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1845):**

  ```lm2
  audio\dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:9383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9383)

  Source: [dr_flac.h:1050](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_346e0280b5c335c6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1050)

- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1649)

  Opens a FLAC decoder from the file at the given path and notifies the caller of the metadata chunks (album art, etc.)

  **Call shape [`drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1649):**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFileName (in)
  The path of the file to open, either absolute or relative to the current directory.

  pAllocationCallbacks (in, optional)
  A pointer to application defined callbacks for managing memory allocations.

  onMeta (in)
  The callback to fire for each metadata block.

  pUserData (in)
  A pointer to the user data to pass to the metadata callback.

  pAllocationCallbacks (in)
  A pointer to application defined callbacks for managing memory allocations.

  Remarks
  -------
  Look at the documentation for drflac_open_with_metadata() for more information on how metadata is handled.

  See Also
  --------
  drflac_open_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Implementation in header:** [dr_flac.h:9402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9402)

  Source: [dr_flac.h:1052](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1052) · [dr_flac.h:1085](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1085)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c8ef8cb4e9b58217).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1085)

- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1833)

  **Call shape [`drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1833):**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9421)

  Source: [dr_flac.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_a1f14027539b1d43).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_file_with_metadata_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1086)

- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1756)

  Opens a FLAC decoder from a pre-allocated block of memory

  **Call shape [`drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1756):**

  ```lm2
  audio\dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pData (in)
  A pointer to the raw encoded FLAC data.

  dataSize (in)
  The size in bytes of `data`.

  pAllocationCallbacks (in)
  A pointer to application defined callbacks for managing memory allocations.

  Return Value
  ------------
  A pointer to an object representing the decoder.

  Remarks
  -------
  This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for the lifetime of the decoder.

  See Also
  --------
  drflac_open()
  drflac_close()

  </details>

  **Implementation in header:** [dr_flac.h:9505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9505)

  Source: [dr_flac.h:1089](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1089) · [dr_flac.h:1120](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_69054cdaa7adc713).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_memory](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1120)

  <a id="scenario-more_systems_flac_samples"></a>
  **Restore four FLAC samples**

  Decode a short in-memory FLAC containing mono audio at 8000 Hz. FLAC preserves integer audio samples losslessly.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsFlacSamples:
      return: int
      run:
          @audio\dr_flac\drflac: decoder audio\dr_flac\drflac_open_memory(@SystemsFixtures\flac[0] length(SystemsFixtures\flac) 0)
          Standard\assert(decoder != 0 && decoder\channels = 1 && decoder\sampleRate = 8000)
          [4]short: pcm
          Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 4 @pcm[0]) = 4)
          Standard\assert(pcm[0] = -1000 && pcm[1] = 0 && pcm[2] = 1000 && pcm[3] = 2000)
          Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 1 @pcm[0]) = 0)
          audio\dr_flac\drflac_close(decoder)
          Standard\puts("FLAC samples = -1000, 0, 1000, 2000")
          return: 0
  ```

  Reading returns −1000, 0, 1000 and 2000; the next read returns zero frames. Close the decoder after checking the end of stream.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.lm3&lang=en&ref=main#line-1)

- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1817)

  Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape [`drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1817):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12923)

  Source: [dr_flac.h:1198](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1198) · [dr_flac.h:1199](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_0aaa806ba95cd1a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_memory_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1199)

- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1777)

  Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape [`drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1777):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12901)

  Source: [dr_flac.h:1195](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1195) · [dr_flac.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_379b9e7fbd87a999).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_memory_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1196)

- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1797)

  Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a block of memory.

  **Call shape [`drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1797):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12879)

  Source: [dr_flac.h:1192](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1192) · [dr_flac.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_4675971f7bda25b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_memory_and_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1193)

- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1740)

  Opens a FLAC decoder from a pre-allocated block of memory and notifies the caller of the metadata chunks (album art, etc.)

  **Call shape [`drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1740):**

  ```lm2
  audio\dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pData (in)
  A pointer to the raw encoded FLAC data.

  dataSize (in)
  The size in bytes of `data`.

  onMeta (in)
  The callback to fire for each metadata block.

  pUserData (in)
  A pointer to the user data to pass to the metadata callback.

  pAllocationCallbacks (in)
  A pointer to application defined callbacks for managing memory allocations.

  Remarks
  -------
  Look at the documentation for drflac_open_with_metadata() for more information on how metadata is handled.

  See Also
  -------
  drflac_open_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Implementation in header:** [dr_flac.h:9536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9536)

  Source: [dr_flac.h:1122](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1122) · [dr_flac.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_5d7ff0d83c29226a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_memory_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1155)

- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1868)

  Opens a FLAC stream with relaxed validation of the header block.

  **Call shape [`drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1868):**

  ```lm2
  audio\dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  onRead (in)
  The function to call when data needs to be read from the client.

  onSeek (in)
  The function to call when the read position of the client data needs to move.

  onTell (in)
  The function to call when the read position of the client needs to be queried.

  container (in)
  Whether or not the FLAC stream is encapsulated using standard FLAC encapsulation or Ogg encapsulation.

  pUserData (in, optional)
  A pointer to application defined data that will be passed to onRead and onSeek.

  pAllocationCallbacks (in, optional)
  A pointer to application defined callbacks for managing memory allocations.

  Return Value
  ------------
  A pointer to an object representing the decoder.

  Remarks
  -------
  The same as drflac_open(), except attempts to open the stream even when a header block is not present.

  Because the header is not necessarily available, the caller must explicitly define the container (Native or Ogg). Do not set this to `drflac_container_unknown`
  as that is for internal use only.

  Opening in relaxed mode will continue reading data from onRead until it finds a valid frame. If a frame is never found it will continue forever. To abort,
  force your `onRead` callback to return 0, which dr_flac will use as an indicator that the end of the stream was found.

  Use `drflac_open_with_metadata_relaxed()` if you need access to metadata.

  </details>

  **Implementation in header:** [dr_flac.h:9573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9573)

  Source: [dr_flac.h:763](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L763) · [dr_flac.h:805](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c6d3b855e5f36436).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_relaxed](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L805)

- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1891)

  Opens a FLAC decoder and notifies the caller of the metadata chunks (album art, etc.).

  **Call shape [`drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1891):**

  ```lm2
  audio\dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  onRead (in)
  The function to call when data needs to be read from the client.

  onSeek (in)
  The function to call when the read position of the client data needs to move.

  onTell (in)
  The function to call when the read position of the client needs to be queried.

  onMeta (in)
  The function to call for every metadata block.

  pUserData (in, optional)
  A pointer to application defined data that will be passed to onRead, onSeek and onMeta.

  pAllocationCallbacks (in, optional)
  A pointer to application defined callbacks for managing memory allocations.

  Return Value
  ------------
  A pointer to an object representing the decoder.

  Remarks
  -------
  Close the decoder with `drflac_close()`.

  `pAllocationCallbacks` can be NULL in which case it will use `DRFLAC_MALLOC`, `DRFLAC_REALLOC` and `DRFLAC_FREE`.

  This is slower than `drflac_open()`, so avoid this one if you don't need metadata. Internally, this will allocate and free memory on the heap for every
  metadata block except for STREAMINFO and PADDING blocks.

  The caller is notified of the metadata via the `onMeta` callback. All metadata blocks will be handled before the function returns. This callback takes a
  pointer to a `drflac_metadata` object which is a union containing the data of all relevant metadata blocks. Use the `type` member to discriminate against
  the different metadata types.

  The STREAMINFO block must be present for this to succeed. Use `drflac_open_with_metadata_relaxed()` to open a FLAC stream where the header may not be present.

  Note that this will behave inconsistently with `drflac_open()` if the stream is an Ogg encapsulated stream and a metadata block is corrupted. This is due to
  the way the Ogg stream recovers from corrupted pages. When `drflac_open_with_metadata()` is being used, the open routine will try to read the contents of the
  metadata block, whereas `drflac_open()` will simply seek past it (for the sake of efficiency). This inconsistency can result in different samples being
  returned depending on whether or not the stream is being opened with metadata.

  Seek Also
  ---------
  drflac_open_file_with_metadata()
  drflac_open_memory_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Implementation in header:** [dr_flac.h:9578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9578)

  Source: [dr_flac.h:807](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L807) · [dr_flac.h:865](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L865)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_9705b14678078375).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L865)

- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1915)

  The same as drflac_open_with_metadata(), except attempts to open the stream even when a header block is not present.

  **Call shape [`drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1915):**

  ```lm2
  audio\dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See Also
  --------
  drflac_open_with_metadata()
  drflac_open_relaxed()

  </details>

  **Implementation in header:** [dr_flac.h:9582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9582)

  Source: [dr_flac.h:867](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L867) · [dr_flac.h:875](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_5c14b0e462217f26).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_open_with_metadata_relaxed](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L875)

- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2108)

  Reads sample data from the given FLAC decoder, output as interleaved 32-bit floating point PCM.

  **Call shape [`drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2108):**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFlac (in)
  The decoder.

  framesToRead (in)
  The number of PCM frames to read.

  pBufferOut (out, optional)
  A pointer to the buffer that will receive the decoded samples.

  Return Value
  ------------
  Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

  Remarks
  -------
  pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

  Note that this should be considered lossy due to the nature of floating point numbers not being able to exactly represent every possible number.

  </details>

  **Implementation in header:** [dr_flac.h:12530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12530)

  Source: [dr_flac.h:963](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L963) · [dr_flac.h:990](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_3be7058dbe806c2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L990)

- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2078)

  Reads sample data from the given FLAC decoder, output as interleaved signed 16-bit PCM.

  **Call shape [`drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2078):**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFlac (in)
  The decoder.

  framesToRead (in)
  The number of PCM frames to read.

  pBufferOut (out, optional)
  A pointer to the buffer that will receive the decoded samples.

  Return Value
  ------------
  Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

  Remarks
  -------
  pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

  Note that this is lossy for streams where the bits per sample is larger than 16.

  </details>

  **Implementation in header:** [dr_flac.h:11584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-11584)

  Source: [dr_flac.h:934](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L934) · [dr_flac.h:961](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_155ab251e562252f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L961)

- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2093)

  Reads sample data from the given FLAC decoder, output as interleaved signed 32-bit PCM.

  **Call shape [`drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2093):**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFlac (in)
  The decoder.

  framesToRead (in)
  The number of PCM frames to read.

  pBufferOut (out, optional)
  A pointer to the buffer that will receive the decoded samples.

  Return Value
  ------------
  Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

  Remarks
  -------
  pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

  </details>

  **Implementation in header:** [dr_flac.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-10610)

  Source: [dr_flac.h:906](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L906) · [dr_flac.h:931](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_693467a90ba19824).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_read_pcm_frames_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L931)

- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2063)

  Seeks to the PCM frame at the given index.

  **Call shape [`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2063):**

  ```lm2
  audio\dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pFlac (in)
  The decoder.

  pcmFrameIndex (in)
  The index of the PCM frame to seek to. See notes below.

  Return Value
  -------------
  `DRFLAC_TRUE` if successful; `DRFLAC_FALSE` otherwise.

  </details>

  **Implementation in header:** [dr_flac.h:12578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12578)

  Source: [dr_flac.h:992](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L992) · [dr_flac.h:1009](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1009)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f08afdc52770e901).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_seek_to_pcm_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1009)

- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2169)

  **Call shape [`drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2169):**

  ```lm2
  audio\dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [dr_flac.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1656)

  Source: [dr_flac.h:215](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_6c7fa1baa53efea3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_version](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L215)

- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2146)

  **Call shape [`drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2146):**

  ```lm2
  audio\dr_flac\drflac_version_string()
  ```

  <a id="worked-capi_c0e6c38a3e9ff2aa"></a>
  **LMX example · `drflac_version_string`**

  Save the address returned by `drflac_version_string` and check it before accessing the data.

  ```lm2
  const_char_ptr: address audio\dr_flac\drflac_version_string()
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [dr_flac.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1671)

  Source: [dr_flac.h:216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c0e6c38a3e9ff2aa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [Repository: dr_flac: drflac_version_string](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L216)

<a id="example-capi_f08afdc52770e901"></a>
#### LMX example · `drflac_seek_to_pcm_frame`

Open a seekable FLAC buffer and read one audio frame. Seek back to the start.

```lm2
RestartFlac:
    @audio\dr_flac\drflac: decoder
    return: audio\dr_flac\drflac_bool32
    run:
        audio\dr_flac\drflac_uint64: firstFrame 0
        return: audio\dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
```

A successful seek gives 1. The next read starts at frame 0. Keep the input buffer alive until the decoder closes.

[`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f08afdc52770e901) · [Reference inputs](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L77)

**Practical examples**

- [Restore four FLAC samples](../../docs/core_catalog/bindings/help/media_dr_flac.md#scenario-more_systems_flac_samples)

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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2658)

  Binds a seek table to the decoder.

  **Call shape [`drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2658):**

  ```lm2
  audio\dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does _not_ make a copy of pSeekPoints - it only references it. It is up to the application to ensure this
  remains valid while it is bound to the decoder.

  Use drmp3_calculate_seek_points() to calculate the seek points.

  </details>

  **Implementation in header:** [dr_mp3.h:4927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4927)

  Source: [dr_mp3.h:544](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L544) · [dr_mp3.h:552](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_ffb82c47e638cc0a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_bind_seek_table](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)

- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2716)

  Calculates the seekpoints based on PCM frames. This is slow.

  **Call shape [`drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2716):**

  ```lm2
  audio\dr_mp3\drmp3_calculate_seek_points(input_pMP3 input_pSeekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pSeekpoint count is a pointer to a uint32 containing the seekpoint count. On input it contains the desired count.
  On output it contains the actual count. The reason for this design is that the client may request too many
  seekpoints, in which case dr_mp3 will return a corrected count.

  Note that seektable seeking is not quite sample exact when the MP3 stream contains inconsistent sample rates.

  </details>

  **Implementation in header:** [dr_mp3.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4817)

  Source: [dr_mp3.h:533](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L533) · [dr_mp3.h:542](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_02b6cd57bf5d28c2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_calculate_seek_points](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)

- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2518)

  Frees any memory that was allocated by a public drmp3 API.

  **Call shape [`drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2518):**

  ```lm2
  audio\dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5159)

  Source: [dr_mp3.h:578](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L578) · [dr_mp3.h:581](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_dca02f86a9ac18f9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_free](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)

- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2732)

  Calculates the total number of MP3 and PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

  **Call shape [`drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2732):**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is equivalent to calling drmp3_get_mp3_frame_count() and drmp3_get_pcm_frame_count() except that it's more efficient.

  </details>

  **Implementation in header:** [dr_mp3.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4690)

  Source: [dr_mp3.h:525](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L525) · [dr_mp3.h:531](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_5b23779478a1ccfb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_get_mp3_and_pcm_frame_count](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)

- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2785)

  Calculates the total number of MP3 frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

  **Call shape [`drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2785):**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_frame_count(input_pMP3)
  ```

  <a id="worked-capi_3af2fcdadc405762"></a>
  **LMX example · `drmp3_get_mp3_frame_count`**

  Collect the inputs of `drmp3_get_mp3_frame_count` in one method description.

  ```lm2
  ReadDrmp3GetMp3FrameCount:
      @audio\dr_mp3\drmp3: pMP3
      return: audio\dr_mp3\drmp3_uint64
      run:
          return: audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3)
  ```

  Calling `run` yields a `drmp3_uint64` value that another method of the same input type can receive.

  **Implementation in header:** [dr_mp3.h:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4785)

  Source: [dr_mp3.h:519](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L519) · [dr_mp3.h:523](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3af2fcdadc405762).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_get_mp3_frame_count](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)

- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2793)

  Calculates the total number of PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Should be considered a hint. Unreliable for malformed streams. Runs in linear time. Returns 0 on error.

  **Call shape [`drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2793):**

  ```lm2
  audio\dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
  ```

  **Implementation in header:** [dr_mp3.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4751)

  Source: [dr_mp3.h:513](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L513) · [dr_mp3.h:517](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_d184673810071299).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_get_pcm_frame_count](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)

- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2643)

  Initializes an MP3 decoder.

  **Call shape [`drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2643):**

  ```lm2
  audio\dr_mp3\drmp3_init(input_pMP3 input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  onRead    [in]           The function to call when data needs to be read from the client.
  onSeek    [in]           The function to call when the read position of the client data needs to move.
  onTell    [in]           The function to call when the read position of the client data needs to be retrieved.
  pUserData [in, optional] A pointer to application defined data that will be passed to onRead and onSeek.

  Returns true if successful; false otherwise.

  Close the loader with drmp3_uninit().

  See also: drmp3_init_file(), drmp3_init_memory(), drmp3_uninit()

  </details>

  **Implementation in header:** [dr_mp3.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3463)

  Source: [dr_mp3.h:445](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L445) · [dr_mp3.h:459](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_e085bfdfad662f72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)

- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2551)

  **Call shape [`drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2551):**

  ```lm2
  audio\dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4237)

  Source: [dr_mp3.h:483](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_4e5b4cd0e49f2b71).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init_file](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)

- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2620)

  **Call shape [`drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2620):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4242)

  Source: [dr_mp3.h:484](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_e2badf4fd026a58a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init_file_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)

- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2537)

  Initializes an MP3 decoder from a file.

  **Call shape [`drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2537):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This holds the internal FILE object until drmp3_uninit() is called. Keep this in mind if you're caching drmp3
  objects because the operating system may restrict the number of file handles an application can have open at
  any given time.

  </details>

  **Implementation in header:** [dr_mp3.h:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4189)

  Source: [dr_mp3.h:473](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L473) · [dr_mp3.h:480](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3c59bd94c51fe71e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init_file_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)

- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2606)

  **Call shape [`drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2606):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4213)

  Source: [dr_mp3.h:481](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_f2e026c539af0c54).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init_file_with_metadata_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)

- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2588)

  **Call shape [`drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2588):**

  ```lm2
  audio\dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3573)

  Source: [dr_mp3.h:470](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_71510c3f6821670c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init_memory](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)

- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2572)

  Initializes an MP3 decoder from a block of memory.

  **Call shape [`drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2572):**

  ```lm2
  audio\dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
  the lifetime of the drmp3 object.

  The buffer should contain the contents of the entire MP3 file.

  </details>

  **Implementation in header:** [dr_mp3.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3538)

  Source: [dr_mp3.h:461](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L461) · [dr_mp3.h:469](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_dbbf5f7627f74072).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_init_memory_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)

- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2764)

  Allocates a block of memory on the heap.

  **Call shape [`drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2764):**

  ```lm2
  audio\dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5150)

  Source: [dr_mp3.h:573](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L573) · [dr_mp3.h:576](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_72b8288581f542a9).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_malloc](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)

- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2506)

  Opens an decodes an entire MP3 stream as a single operation.

  **Call shape [`drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2506):**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On output pConfig will receive the channel count and sample rate of the stream.

  Free the returned pointer with drmp3_free().

  </details>

  **Implementation in header:** [dr_mp3.h:5086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5086)

  Source: [dr_mp3.h:555](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L555) · [dr_mp3.h:562](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_a73287fd983ed9d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_open_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)

- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2484)

  **Call shape [`drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2484):**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5096)

  Source: [dr_mp3.h:563](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_467d2b60e547912c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_open_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)

- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2413)

  **Call shape [`drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2413):**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5129)

  Source: [dr_mp3.h:569](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3b890ca4e6169b3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_open_file_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)

- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2398)

  **Call shape [`drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2398):**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5139)

  Source: [dr_mp3.h:570](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_fb5ea65dcbaa74b6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_open_file_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)

- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2462)

  **Call shape [`drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2462):**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5107)

  Source: [dr_mp3.h:565](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_96123dd58c6e46f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_open_memory_and_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)

- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2445)

  **Call shape [`drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2445):**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5117)

  Source: [dr_mp3.h:566](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_6f5de296d84f8864).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_open_memory_and_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)

- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2701)

  Reads PCM frames as interleaved 32-bit IEEE floating point PCM.

  **Call shape [`drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2701):**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

  </details>

  **Implementation in header:** [dr_mp3.h:4404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4404)

  Source: [dr_mp3.h:492](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L492) · [dr_mp3.h:497](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_fceecda4040169b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_read_pcm_frames_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)

- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2686)

  Reads PCM frames as interleaved signed 16-bit integer PCM.

  **Call shape [`drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2686):**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

  </details>

  **Implementation in header:** [dr_mp3.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4441)

  Source: [dr_mp3.h:499](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L499) · [dr_mp3.h:504](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3ebdcf0c906fed1a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_read_pcm_frames_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)

- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2671)

  Seeks to a specific frame.

  **Call shape [`drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2671):**

  ```lm2
  audio\dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this is _not_ an MP3 frame, but rather a PCM frame.

  </details>

  **Implementation in header:** [dr_mp3.h:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4672)

  Source: [dr_mp3.h:506](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L506) · [dr_mp3.h:511](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_1b35f3dee35d54f1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_seek_to_pcm_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)

- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2802)

  Uninitializes an MP3 decoder.

  **Call shape [`drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2802):**

  ```lm2
  audio\dr_mp3\drmp3_uninit(input_pMP3)
  ```

  **Implementation in header:** [dr_mp3.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4248)

  Source: [dr_mp3.h:487](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L487) · [dr_mp3.h:490](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_a101fa4df106c49e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_uninit](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)

- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2816)

  End Inline

  **Call shape [`drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2816):**

  ```lm2
  audio\dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [dr_mp3.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-604)

  Source: [dr_mp3.h:238](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L238) · [dr_mp3.h:241](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_9d5683221e476793).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_version](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)

- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2773)

  **Call shape [`drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2773):**

  ```lm2
  audio\dr_mp3\drmp3_version_string()
  ```

  **Implementation in header:** [dr_mp3.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-619)

  Source: [dr_mp3.h:242](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_03e76879a2152b91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3_version_string](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)

- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2751)

  Reads a frame from a low level decoder.

  **Call shape [`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2751):**

  ```lm2
  audio\dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Implementation in header:** [dr_mp3.h:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2342)

  Source: [dr_mp3.h:308](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L308) · [dr_mp3.h:309](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_decf731eafcbadf0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3dec_decode_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)

- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2427)

  Helper for converting between f32 and s16.

  **Call shape [`drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2427):**

  ```lm2
  audio\dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Implementation in header:** [dr_mp3.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2440)

  Source: [dr_mp3.h:311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L311) · [dr_mp3.h:312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_bca8f284b0f812cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3dec_f32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)

  <a id="scenario-more_systems_mp3_pcm_quantize"></a>
  **Convert audio samples to 16-bit PCM**

  Convert floating samples from −1 to 1 into integer PCM samples. PCM stores each sample’s amplitude without compression.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3PcmQuantize:
      return: int
      run:
          []float: samples [-1.0, -0.5, 0.0, 0.5, 1.0]
          [5]short: pcm
          audio\dr_mp3\drmp3dec_f32_to_s16(@samples[0] @pcm[0] 5)
          Standard\assert(pcm[0] = -32768 && pcm[1] = -16384 && pcm[2] = 0)
          Standard\assert(pcm[3] = 16384 && pcm[4] = 32767)
          Standard\puts("PCM16 = -32768, -16384, 0, 16384, 32767")
          return: 0
  ```

  Zero stays zero, the endpoints become −32768 and 32767, and half-amplitude samples become −16384 and 16384.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.lm3&lang=en&ref=main#line-1)

- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2826)

  Initializes a low level decoder.

  **Call shape [`drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2826):**

  ```lm2
  audio\dr_mp3\drmp3dec_init(input_dec)
  ```

  **Implementation in header:** [dr_mp3.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2337)

  Source: [dr_mp3.h:305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L305) · [dr_mp3.h:306](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_bd4b77ae672c761d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: dr_mp3: drmp3dec_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)

- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L56671)

  Decodes one MPEG frame, first locating the next frame and skipping any leading garbage or ID3v2 tag.

  **Result:** number of PCM samples per channel, or 0 on error/EOF

  **Call shape [`mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L56671):**

  ```lm2
  audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Implementation in header:** [minimp3.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1802)

  Source: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_78e4e0e0ed659329).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_decode_frame](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)

- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L56418)

  stdio versions of file detect, load, iterate and stream

  **Call shape [`mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L56418):**

  ```lm2
  audio\minimp3\mp3dec_detect(input_file_name)
  ```

  **Implementation in header:** [minimp3_ex.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1429)

  Source: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b313b25441d4e1f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)

- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L56468)

  detect mp3/mpa format

  **Call shape [`mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L56468):**

  ```lm2
  audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
  ```

  **Implementation in header:** [minimp3_ex.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-285)

  Source: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_7e39e65659d399ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)

- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L56614)

  **Call shape [`mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L56614):**

  ```lm2
  audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
  ```

  **Implementation in header:** [minimp3_ex.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-290)

  Source: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b5821f136a1da6ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L56428)

  **Call shape [`mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L56428):**

  ```lm2
  audio\minimp3\mp3dec_detect_w(input_file_name)
  ```

  **Implementation in header:** [minimp3_ex.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1483)

  Source: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_4dc354e12a705be6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L56801)

  **Call shape [`mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L56801):**

  ```lm2
  audio\minimp3\mp3dec_ex_close(input_dec)
  ```

  **Implementation in header — source variants:** [minimp3_ex.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1466) · [minimp3_ex.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1519)

  Source: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_e09c6536df236407).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_close](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L56513)

  **Call shape [`mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L56513):**

  ```lm2
  audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1456)

  Source: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_52d2135103a491db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L56530)

  streaming decoder with seeking capability

  **Call shape [`mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L56530):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-737)

  Source: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_bbb82ed76de042e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)

- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L56572)

  **Call shape [`mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L56572):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1064)

  Source: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_56c1d346c362e5a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L56544)

  **Call shape [`mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L56544):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1510)

  Source: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_9bc6cfce8e6365db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L56558)

  **Call shape [`mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L56558):**

  ```lm2
  audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
  ```

  **Implementation in header:** [minimp3_ex.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1037)

  Source: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_d90207d202d0351e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_read](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L56588)

  **Call shape [`mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L56588):**

  ```lm2
  audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
  ```

  **Implementation in header:** [minimp3_ex.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-937)

  Source: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b27b07194f0c01b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_read_frame](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L56600)

  **Call shape [`mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L56600):**

  ```lm2
  audio\minimp3\mp3dec_ex_seek(input_dec input_position)
  ```

  **Implementation in header:** [minimp3_ex.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-781)

  Source: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_006e1e36ac88decf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_seek](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L56455)

  **Call shape [`mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L56455):**

  ```lm2
  audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Implementation in header:** [minimp3.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1899)

  Source: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_688dd86b048a6b71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_f32_to_s16](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L56810)

  **Call shape [`mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L56810):**

  ```lm2
  audio\minimp3\mp3dec_init(input_dec)
  ```

  **Implementation in header:** [minimp3.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1786)

  Source: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_826d8c880af3e96c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_init](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

  <a id="scenario-more_systems_mp3_silent_frame"></a>
  **Decode a silent MP3 frame**

  Construct an MPEG-1 Layer III frame at 44.1 kHz with zero audio data. Give the decoder one complete 417-byte frame.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3SilentFrame:
      return: int
      run:
          [417]uchar: frame
          Standard\memset(@frame[0] 0 417)
          frame[0] := 0xff
          frame[1] := 0xfb
          frame[2] := 0x90
          audio\minimp3\mp3dec_t: decoder
          audio\minimp3\mp3dec_frame_info_t: info
          [2304]short: pcm
          audio\minimp3\mp3dec_init(@decoder)
          int: samples audio\minimp3\mp3dec_decode_frame(@decoder @frame[0] 417 @pcm[0] @info)
          Standard\assert(samples = 1152 && info\channels = 2 && info\hz = 44100)
          Standard\assert(info\frame_bytes = 417)
          int: i 0
          while: i < samples * info\channels
              Standard\assert(pcm[i] = 0)
              i += 1
          Standard\puts("MP3: 1152 silent stereo samples at 44100 Hz")
          return: 0
  ```

  It returns 1152 samples per channel, all zero in PCM. The frame metadata reports two channels and a 44100 Hz sample rate.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.lm3&lang=en&ref=main#line-1)

- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L56442)

  **Call shape [`mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L56442):**

  ```lm2
  audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1447)

  Source: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_48960870eab676e3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L56485)

  iterate through frames

  **Call shape [`mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L56485):**

  ```lm2
  audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-557)

  Source: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_5c23372f0261e08c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)

- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L56632)

  **Call shape [`mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L56632):**

  ```lm2
  audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-597)

  Source: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_e2a7abe504114a0c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L56499)

  **Call shape [`mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L56499):**

  ```lm2
  audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1501)

  Source: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_49daa7512a1cc6a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L56650)

  **Call shape [`mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L56650):**

  ```lm2
  audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1438)

  Source: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_412788c6a4131acd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L56692)

  decode whole buffer block

  **Call shape [`mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L56692):**

  ```lm2
  audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-329)

  Source: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_d1c3fc89c8031670).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)

- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L56732)

  **Call shape [`mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L56732):**

  ```lm2
  audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-334)

  Source: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b387f78a758f511f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L56710)

  **Call shape [`mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L56710):**

  ```lm2
  audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1492)

  Source: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_09ef368158620a73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

<a id="example-capi_decf731eafcbadf0"></a>
#### LMX example · `drmp3dec_decode_frame`

After `drmp3dec_init`, supply 16 zero bytes. Reserve frame information and space for `DRMP3_MAX_SAMPLES_PER_FRAME` samples.

```lm2
ReadMp3Frame:
    @audio\dr_mp3\drmp3dec: decoder
    @audio\dr_mp3\const_drmp3_uint8: data
    @: samples
    @audio\dr_mp3\drmp3dec_frame_info: information
    return: int
    run:
        int: size 16
        return: audio\dr_mp3\drmp3dec_decode_frame(decoder data size samples information)
```

The input contains no audio frame. The result is 0, so there are no samples to read from the output.

[`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_decf731eafcbadf0) · [Reference inputs](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L68) · [Call check](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L91)

**Practical examples**

- [Convert audio samples to 16-bit PCM](../../docs/core_catalog/bindings/help/media_dr_mp3.md#scenario-more_systems_mp3_pcm_quantize)

<a id="example-capi_7e39e65659d399ff"></a>
#### LMX example · `mp3dec_detect_buf`

Probe a buffer of 16 zero bytes to identify its audio format.

```lm2
DetectMp3:
    const_uint8_t_ptr: bytes
    return: int
    run:
        size_t: length 16
        return: audio\minimp3\mp3dec_detect_buf(bytes length)
```

Result −4 means there is neither an ID3 tag nor an MP3 audio frame. The buffer cannot be accepted as an MP3 start.

[`mp3dec_detect_buf`](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_7e39e65659d399ff) · [Reference inputs](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L65)

**Practical examples**

- [Decode a silent MP3 frame](../../docs/core_catalog/bindings/help/media_minimp3.md#scenario-more_systems_mp3_silent_frame)

<a id="family-audio-buffer"></a>
### PCM buffers

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | PCM source and its current read position. |
| `pFramesOut`, `frameCount` | Output buffer, requested PCM frames and actual frames read. |
| `loop` | Allows reading to wrap to the buffer beginning at its end. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47023)

  **Call shape [`ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47023):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_read_pcm_frames(input_pAudioBuffer input_pFramesOut input_frameCount input_loop)
  ```

  <a id="worked-capi_521a9bfbad8a2922"></a>
  **LMX example · `ma_audio_buffer_read_pcm_frames`**

  Only 80 frames remain in a clip. Reserve space for 256 frames and disable looping.

  ```lm2
  ReadTail:
      @audio\miniaudio\ma_audio_buffer: clip
      @: output
      return: audio\miniaudio\ma_uint64
      run:
          audio\miniaudio\ma_uint64: requested 256
          audio\miniaudio\ma_bool32: loop 0
          return: audio\miniaudio\ma_audio_buffer_read_pcm_frames(clip output requested loop)
  ```

  The method returns 80. Fill the remainder separately, for example with silence.

  **Implementation in header:** [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60629)

  Source: [miniaudio.h:5950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5950) · [miniaudio.h:60629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L60629)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_521a9bfbad8a2922).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47077)

  **Call shape [`ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47077):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(input_pAudioBufferRef input_pFramesOut input_frameCount input_loop)
  ```

  **Implementation in header:** [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60294)

  Source: [miniaudio.h:5914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5914) · [miniaudio.h:60294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L60294)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_79fc9e7e632c09e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47597)

  Must support pFramesOut = NULL in which case a forward seek should be performed.

  **Call shape [`ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47597):**

  ```lm2
  audio\miniaudio\ma_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <a id="worked-capi_a52772972a3599e4"></a>
  **LMX example · `ma_data_source_read_pcm_frames`**

  Read 10 milliseconds at 48,000 Hz. Supply space for 480 frames in the source format and a count field.

  ```lm2
  ReadChunk:
      @audio\miniaudio\ma_data_source: source
      @: output
      @audio\miniaudio\ma_uint64: framesRead
      return: audio\miniaudio\ma_result
      run:
          audio\miniaudio\ma_uint64: requested 480
          return: audio\miniaudio\ma_data_source_read_pcm_frames(source output requested framesRead)
  ```

  A complete read reports 480. At the end of a clip inspect both status and the actual count.

  **Implementation in header:** [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59536)

  Source: [miniaudio.h:5876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5876) · [miniaudio.h:59536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L59536)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a52772972a3599e4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | PCM registration specifies manager, name, data, format, channels and sample rate in Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50513)

  **Call shape [`ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50513):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(input_pDataBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <a id="worked-capi_790295cf67e1abf5"></a>
  **LMX example · `ma_resource_manager_data_buffer_read_pcm_frames`**

  Read the first 128 frames of a loaded clip. Provide storage for every channel of each frame.

  ```lm2
  ReadIntro:
      @audio\miniaudio\ma_resource_manager_data_buffer: clip
      @: output
      @audio\miniaudio\ma_uint64: count
      return: audio\miniaudio\ma_result
      run:
          audio\miniaudio\ma_uint64: request 128
          return: audio\miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(clip output request count)
  ```

  On success count holds the frame count read. The next read starts at the new position.

  **Implementation in header:** [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71635)

  Source: [miniaudio.h:10579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10579) · [miniaudio.h:71635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L71635)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_790295cf67e1abf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50614)

  **Call shape [`ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50614):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72868)

  Source: [miniaudio.h:10610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10610) · [miniaudio.h:72868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L72868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b68ccfc5a649d700).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50715)

  **Call shape [`ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50715):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_read_pcm_frames(input_pDataStream input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72478)

  Source: [miniaudio.h:10594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10594) · [miniaudio.h:72478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L72478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_95f0b9656a4f556e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50223)

  Does not copy. Increments the reference count if already exists and returns MA_SUCCESS.

  **Call shape [`ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50223):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71974)

  Source: [miniaudio.h:10564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10564) · [miniaudio.h:71974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L71974)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ead7284cebdfbfae).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50373)

  **Call shape [`ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50373):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data_w(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71979)

  Source: [miniaudio.h:10565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10565) · [miniaudio.h:71979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L71979)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_50c0cff205c65dc1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
