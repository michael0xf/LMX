# Reading and decoding

Reading and decoding — the cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A decoder reads compressed bytes from memory, a file or read methods and writes PCM to an output buffer. The returned frame count gives the amount actually produced; the next read continues using the same decoder state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L918) | Load audio sources and schedule playback/mixing through owned engine objects. |
| dr_flac | [Help](../../docs/core_catalog/bindings/media_dr_flac.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_flac.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1522) | Decode FLAC from explicit streams or memory and seek in PCM frames rather than interleaved individual samples. |
| dr_mp3 | [Help](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_mp3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2314) | Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage. |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_wav.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3016) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| minimp3 | [Help](../../docs/core_catalog/bindings/media_minimp3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_minimp3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L56770) | Detect and decode MPEG audio from explicit memory buffers or streams. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L58765) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43248)

  **Call shape [`ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43248):**

  ```lm2
  audio\miniaudio\ma_decoding_backend_config_init(input_preferredFormat input_seekPointCount)
  ```

  **Implementation in header:** [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63087) · [LMX adapter: audio.lm2:43240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43240)

  Source: [miniaudio.h:9967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9967) · [LMX adapter: audio.lm2:43240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43240) · [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63087) · [LMX adapter: audio.lm2:43240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43240)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_96dc4eaa8fa25a04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L42986)

  **Call shape [`ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L42986):**

  ```lm2
  audio\miniaudio\ma_decode_file(input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Implementation in header:** [miniaudio.h:68015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68015) · [LMX adapter: audio.lm2:42973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42973)

  Source: [miniaudio.h:10120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10120) · [LMX adapter: audio.lm2:42973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42973) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10011) · [LMX adapter: audio.lm2:42973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42973)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_91b60f0ddd265fcb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52423)

  Helper for opening and decoding a file into a heap allocated block of memory. Free the returned pointer with ma_free(). On input, pConfig should be set to what you want. On output it will be set to what you got.

  **Call shape [`ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52423):**

  ```lm2
  audio\miniaudio\ma_decode_from_vfs(input_pVFS input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Implementation in header:** [miniaudio.h:67990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67990) · [LMX adapter: audio.lm2:52405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52405)

  Source: [miniaudio.h:10115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10115) · [LMX adapter: audio.lm2:52405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52405) · [miniaudio.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10119) · [LMX adapter: audio.lm2:52405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52405)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a348ed08f04d9605).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L43095)

  **Call shape [`ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L43095):**

  ```lm2
  audio\miniaudio\ma_decode_memory(input_pData input_dataSize input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Implementation in header:** [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68020) · [LMX adapter: audio.lm2:43080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43080)

  Source: [miniaudio.h:10121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10121) · [LMX adapter: audio.lm2:43080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43080) · [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68020) · [LMX adapter: audio.lm2:43080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43080)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f5901d21eedef23b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43335)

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

  **Call shape [`ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43335):**

  ```lm2
  audio\miniaudio\ma_decoder_config_init(input_outputFormat input_outputChannels input_outputSampleRate)
  ```

  **Implementation in header:** [miniaudio.h:63099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63099) · [LMX adapter: audio.lm2:43327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43327)

  Source: [miniaudio.h:10049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10049) · [LMX adapter: audio.lm2:43327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43327) · [simple_mixing.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_mixing.c&lang=en#line-129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_20b67e7955ddb3b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52801)

  **Call shape [`ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52801):**

  ```lm2
  audio\miniaudio\ma_decoder_config_init_default()
  ```

  **Implementation in header:** [miniaudio.h:63114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-63114) · [LMX adapter: audio.lm2:52796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52796)

  Source: [miniaudio.h:10050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10050) · [LMX adapter: audio.lm2:52796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52796)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46eb0b0aa08e46d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47784)

  Retrieves the number of frames that can be read before reaching the end.

  **Call shape [`ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47784):**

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

  **Implementation in header:** [miniaudio.h:67881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67881) · [LMX adapter: audio.lm2:47775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47775)

  Source: [miniaudio.h:10104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10104) · [LMX adapter: audio.lm2:47775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47775) · [miniaudio.h:10113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10113) · [LMX adapter: audio.lm2:47775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47775)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8f2313698877c114).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47797)

  Retrieves the current position of the read cursor in PCM frames.

  **Call shape [`ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47797):**

  ```lm2
  audio\miniaudio\ma_decoder_get_cursor_in_pcm_frames(input_pDecoder input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:67825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67825) · [LMX adapter: audio.lm2:47788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47788)

  Source: [miniaudio.h:10083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10083) · [LMX adapter: audio.lm2:47788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47788) · [miniaudio.h:10086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10086) · [LMX adapter: audio.lm2:47788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47788)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f91692c53f2c7b62).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47770)

  Retrieves the decoder's output data format.

  **Call shape [`ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47770):**

  ```lm2
  audio\miniaudio\ma_decoder_get_data_format(input_pDecoder input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:67800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67800) · [LMX adapter: audio.lm2:47754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47754)

  Source: [miniaudio.h:10078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10078) · [LMX adapter: audio.lm2:47754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47754) · [miniaudio.h:10081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10081) · [LMX adapter: audio.lm2:47754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47754)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_05d1a92e63d6736c).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47810)

  Retrieves the length of the decoder in PCM frames.

  **Call shape [`ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47810):**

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

  **Implementation in header:** [miniaudio.h:67842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67842) · [LMX adapter: audio.lm2:47801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47801)

  Source: [miniaudio.h:10088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10088) · [LMX adapter: audio.lm2:47801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47801) · [miniaudio.h:10102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10102) · [LMX adapter: audio.lm2:47801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47801)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6ef15ef3ff2a9e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43162)

  **Call shape [`ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43162):**

  ```lm2
  audio\miniaudio\ma_decoder_init(input_onRead input_onSeek input_pUserData input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-66581) · [LMX adapter: audio.lm2:43146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43146)

  Source: [miniaudio.h:10052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10052) · [LMX adapter: audio.lm2:43146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43146) · [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-66581) · [LMX adapter: audio.lm2:43146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43146)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ba8b20bfd0e7977).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L42939)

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

  **Call shape [`ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L42939):**

  ```lm2
  audio\miniaudio\ma_decoder_init_file(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67295) · [LMX adapter: audio.lm2:42927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42927)

  Source: [miniaudio.h:10056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10056) · [LMX adapter: audio.lm2:42927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42927) · [simple_playback.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback.c&lang=en#line-41)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1cecd47770daf344).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43112)

  **Call shape [`ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43112):**

  ```lm2
  audio\miniaudio\ma_decoder_init_file_w(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67437) · [LMX adapter: audio.lm2:43100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43100)

  Source: [miniaudio.h:10057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10057) · [LMX adapter: audio.lm2:43100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43100) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10011) · [LMX adapter: audio.lm2:43100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43100)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab434cf2dc14a3ff).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L43075)

  **Call shape [`ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L43075):**

  ```lm2
  audio\miniaudio\ma_decoder_init_memory(input_pData input_dataSize input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-66700) · [LMX adapter: audio.lm2:43061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43061)

  Source: [miniaudio.h:10053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10053) · [LMX adapter: audio.lm2:43061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43061) · [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-66700) · [LMX adapter: audio.lm2:43061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43061)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0581f1c5e110282b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52381)

  **Call shape [`ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52381):**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67045) · [LMX adapter: audio.lm2:52366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52366)

  Source: [miniaudio.h:10054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10054) · [LMX adapter: audio.lm2:52366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52366) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10011) · [LMX adapter: audio.lm2:52366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52366)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_899020f987b6a9a6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52481)

  **Call shape [`ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52481):**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67176) · [LMX adapter: audio.lm2:52466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52466)

  Source: [miniaudio.h:10055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10055) · [LMX adapter: audio.lm2:52466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52466) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10011) · [LMX adapter: audio.lm2:52466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52466)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_002ba43ed9701840).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47749)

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

  **Call shape [`ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47749):**

  ```lm2
  audio\miniaudio\ma_decoder_read_pcm_frames(input_pDecoder input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is not thread safe without your own synchronization.

  </details>

  **Implementation in header:** [miniaudio.h:67590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67590) · [LMX adapter: audio.lm2:47732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47732)

  Source: [miniaudio.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10064) · [LMX adapter: audio.lm2:47732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47732) · [miniaudio.h:10069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10069) · [LMX adapter: audio.lm2:47732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47732)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b17b92db3bb2d1d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47727)

  Seeks to a PCM frame based on its absolute index.

  **Call shape [`ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47727):**

  ```lm2
  audio\miniaudio\ma_decoder_seek_to_pcm_frame(input_pDecoder input_frameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is not thread safe without your own synchronization.

  </details>

  **Implementation in header:** [miniaudio.h:67758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67758) · [LMX adapter: audio.lm2:47718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47718)

  Source: [miniaudio.h:10071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10071) · [LMX adapter: audio.lm2:47718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47718) · [miniaudio.h:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10076) · [LMX adapter: audio.lm2:47718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47718)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a10f3dcaf3f9b603).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54203)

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

  **Call shape [`ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54203):**

  ```lm2
  audio\miniaudio\ma_decoder_uninit(input_pDecoder)
  ```

  **Implementation in header:** [miniaudio.h:67563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-67563) · [LMX adapter: audio.lm2:54196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54196)

  Source: [miniaudio.h:10059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10059) · [LMX adapter: audio.lm2:54196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54196) · [miniaudio.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10062) · [LMX adapter: audio.lm2:54196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54196)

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

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L59165)

  Loads a WAV from a file path.

  **Result:** true on success. `audio_buf` will be filled with a pointer to an
  allocated buffer containing the audio data, and `audio_len` is
  filled with the length of that audio buffer in bytes.

  This function returns false if the .WAV file cannot be opened,
  uses an unknown data format, or is corrupt; call SDL_GetError()
  for more information.

  When the application is done with the data returned in
  `audio_buf`, it should call SDL_free() to dispose of it.

  **Call shape [`SDL_LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L59165):**

  ```lm2
  audio\sdl\LoadWAV(input_path input_spec input_audio_buf input_audio_len)
  ```

  <a id="worked-capi_0c91dc97821361fb"></a>
  **LMX example · `SDL_LoadWAV`**

  Open a WAV chime. Supply a C filename, a format record, a null audio pointer slot and a byte count field.

  ```lm2
  LoadChime:
      const: @char: filename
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

  Source: [SDL_audio.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2244) · [LMX adapter: audio.lm2:59147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59147) · [SDL_audio.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2278) · [LMX adapter: audio.lm2:59147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c91dc97821361fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_LoadWAV](https://wiki.libsdl.org/SDL3/SDL_LoadWAV) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L59405)

  Load the audio data of a WAVE file into memory.

  **Result:** true on success. `audio_buf` will be filled with a pointer to an
  allocated buffer containing the audio data, and `audio_len` is
  filled with the length of that audio buffer in bytes.

  This function returns false if the .WAV file cannot be opened,
  uses an unknown data format, or is corrupt; call SDL_GetError()
  for more information.

  When the application is done with the data returned in
  `audio_buf`, it should call SDL_free() to dispose of it.

  **Call shape [`SDL_LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L59405):**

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

  Source: [SDL_audio.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2164) · [LMX adapter: audio.lm2:59385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59385) · [SDL_audio.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2242) · [LMX adapter: audio.lm2:59385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1d97068500936de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_LoadWAV_IO](https://wiki.libsdl.org/SDL3/SDL_LoadWAV_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1156)

  Load a WAV file from disk or memory.

  **Call shape [`cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1156):**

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

  **Implementation in header:** [cute_sound.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1573) · [LMX adapter: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

  Source: [cute_sound.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-226) · [LMX adapter: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141) · [cute_sound.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-239) · [LMX adapter: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_0e9a258fd43788d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1288)

  Provides the ability to use cs_load_wav with an SDL_RWops object.

  **Call shape [`cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1288):**

  ```lm2
  audio\cute_sound\cs_load_wav_rw(input_context input_err)
  ```

  **Implementation in header:** [cute_sound.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1783) · [LMX adapter: audio.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1280)

  Source: [cute_sound.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-255) · [LMX adapter: audio.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1280) · [cute_sound.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-256) · [LMX adapter: audio.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1280)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1bd191ee30ad090b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1178)

  **Call shape [`cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1178):**

  ```lm2
  audio\cute_sound\cs_read_mem_wav(input_memory input_size input_err)
  ```

  **Implementation in header:** [cute_sound.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1592) · [LMX adapter: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

  Source: [cute_sound.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-240) · [LMX adapter: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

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
          @audio\cute_sound\cs_audio_source_t: source := audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] length(SystemsFixtures\wav) @error)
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

- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3469)

  **Call shape [`drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3469):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8332) · [LMX adapter: audio.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3448)

  Source: [dr_wav.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1302) · [LMX adapter: audio.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3448)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f5fcd4760cf15ddf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1302 (dr_wav: drwav_open_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1302) · [LMX adapter: audio.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3448)

- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3495)

  Opens and reads an entire wav file in a single operation.

  **Call shape [`drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3495):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

  </details>

  **Implementation in header:** [dr_wav.h:8311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8311) · [LMX adapter: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3473)

  Source: [dr_wav.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1296) · [LMX adapter: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3473) · [dr_wav.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1301) · [LMX adapter: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3473)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_77ff4621b798a080).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1301 (dr_wav: drwav_open_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1301) · [LMX adapter: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3473)

- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3444)

  **Call shape [`drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3444):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8353) · [LMX adapter: audio.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3423)

  Source: [dr_wav.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1303) · [LMX adapter: audio.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_167eb6d7fe93afa5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1303 (dr_wav: drwav_open_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1303) · [LMX adapter: audio.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3423)

- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3307)

  **Call shape [`drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3307):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8396) · [LMX adapter: audio.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3294)

  Source: [dr_wav.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1311) · [LMX adapter: audio.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3294)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f35251402823d34b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1311 (dr_wav: drwav_open_file_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1311) · [LMX adapter: audio.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3294)

- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3418)

  **Call shape [`drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3418):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8461) · [LMX adapter: audio.lm2:3405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3405)

  Source: [dr_wav.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1314) · [LMX adapter: audio.lm2:3405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3405)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ca17a62c788ce4c2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1314 (dr_wav: drwav_open_file_and_read_pcm_frames_f32_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1314) · [LMX adapter: audio.lm2:3405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3405)

- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3290)

  Opens and decodes an entire wav file in a single operation.

  **Call shape [`drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3290):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

  </details>

  **Implementation in header:** [dr_wav.h:8375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8375) · [LMX adapter: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3276)

  Source: [dr_wav.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1305) · [LMX adapter: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3276) · [dr_wav.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1310) · [LMX adapter: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3276)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_74821280f041fba7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1310 (dr_wav: drwav_open_file_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1310) · [LMX adapter: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3276)

- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3401)

  **Call shape [`drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3401):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8440) · [LMX adapter: audio.lm2:3388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3388)

  Source: [dr_wav.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1313) · [LMX adapter: audio.lm2:3388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3388)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_c1af2b5ae0c356ca).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1313 (dr_wav: drwav_open_file_and_read_pcm_frames_s16_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1313) · [LMX adapter: audio.lm2:3388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3388)

- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3272)

  **Call shape [`drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3272):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8417) · [LMX adapter: audio.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3259)

  Source: [dr_wav.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1312) · [LMX adapter: audio.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3259)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6052c3db8740cc7b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1312 (dr_wav: drwav_open_file_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1312) · [LMX adapter: audio.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3259)

- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3384)

  **Call shape [`drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3384):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8482) · [LMX adapter: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3371)

  Source: [dr_wav.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1315) · [LMX adapter: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3371)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_eed503c64fe737a3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1315 (dr_wav: drwav_open_file_and_read_pcm_frames_s32_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1315) · [LMX adapter: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3371)

- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3347)

  **Call shape [`drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3347):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8526) · [LMX adapter: audio.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3332)

  Source: [dr_wav.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1323) · [LMX adapter: audio.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3332)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0c84cea94cae767c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1323 (dr_wav: drwav_open_memory_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1323) · [LMX adapter: audio.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3332)

- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3328)

  Opens and decodes an entire wav file from a block of memory in a single operation.

  **Call shape [`drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3328):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

  </details>

  **Implementation in header:** [dr_wav.h:8505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8505) · [LMX adapter: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3312)

  Source: [dr_wav.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1317) · [LMX adapter: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3312) · [dr_wav.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1322) · [LMX adapter: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3312)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_117d7d0a27773e19).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1322 (dr_wav: drwav_open_memory_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1322) · [LMX adapter: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3312)

- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3366)

  **Call shape [`drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3366):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8547) · [LMX adapter: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3351)

  Source: [dr_wav.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1324) · [LMX adapter: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3351)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_913fb1d9b85f4ca0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1324 (dr_wav: drwav_open_memory_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1324) · [LMX adapter: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3351)

- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3983)

  Reads up to the specified number of PCM frames from the WAV file.

  **Call shape [`drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3983):**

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

  **Implementation in header:** [dr_wav.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6067) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

  Source: [dr_wav.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1072) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971) · [dr_wav.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1086) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_3a67d69966095e3f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1086 (dr_wav: drwav_read_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1086) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3992)

  **Call shape [`drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3992):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6051) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

  Source: [dr_wav.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1088) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ddb265b12d242270).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1088 (dr_wav: drwav_read_pcm_frames_be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1088) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L4088)

  Reads a chunk of audio data and converts it to IEEE 32-bit floating point samples.

  **Call shape [`drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L4088):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of PCM frames actually read.

  If the return value is less than <framesToRead> it means the end of the file has been reached.

  </details>

  **Implementation in header:** [dr_wav.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7566) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

  Source: [dr_wav.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1165) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076) · [dr_wav.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1174) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_22fbebefbef5e9eb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1174 (dr_wav: drwav_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1174) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L4097)

  **Call shape [`drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L4097):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7614) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

  Source: [dr_wav.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1176) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_12f5ed0e72f48cf0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1176 (dr_wav: drwav_read_pcm_frames_f32be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1176) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L4106)

  **Call shape [`drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L4106):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7604) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

  Source: [dr_wav.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1175) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_90046c70917c294d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1175 (dr_wav: drwav_read_pcm_frames_f32le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1175) · [LMX adapter: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4076)

- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L4001)

  **Call shape [`drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L4001):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:6009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6009) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

  Source: [dr_wav.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1087) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_85c25c75e85248bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1087 (dr_wav: drwav_read_pcm_frames_le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1087) · [LMX adapter: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3971)

- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018)

  Reads a chunk of audio data and converts it to signed 16-bit PCM samples.

  **Call shape [`drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of PCM frames actually read.

  If the return value is less than <framesToRead> it means the end of the file has been reached.

  </details>

  **Implementation in header:** [dr_wav.h:7121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7121) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

  Source: [dr_wav.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1130) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006) · [dr_wav.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1139) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_320367d21209cd34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1139 (dr_wav: drwav_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1139) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L4027)

  **Call shape [`drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L4027):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7173) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

  Source: [dr_wav.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1141) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_eea3e89123a29b8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1141 (dr_wav: drwav_read_pcm_frames_s16be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1141) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L4036)

  **Call shape [`drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L4036):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:7163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7163) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

  Source: [dr_wav.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1140) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6fd5eea3255302be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1140 (dr_wav: drwav_read_pcm_frames_s16le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1140) · [LMX adapter: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4006)

- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L4053)

  Reads a chunk of audio data and converts it to signed 32-bit PCM samples.

  **Call shape [`drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L4053):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pBufferOut can be NULL in which case a seek will be performed.

  Returns the number of PCM frames actually read.

  If the return value is less than <framesToRead> it means the end of the file has been reached.

  </details>

  **Implementation in header:** [dr_wav.h:8005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8005) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

  Source: [dr_wav.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1200) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041) · [dr_wav.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1209) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9752ad971985c899).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1209 (dr_wav: drwav_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1209) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L4062)

  **Call shape [`drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L4062):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:8053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8053) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

  Source: [dr_wav.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1211) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_db39b5f2ce2827fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1211 (dr_wav: drwav_read_pcm_frames_s32be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1211) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L4071)

  **Call shape [`drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L4071):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Implementation in header:** [dr_wav.h:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8043) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

  Source: [dr_wav.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1210) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6fe3860e12a2027f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1210 (dr_wav: drwav_read_pcm_frames_s32le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1210) · [LMX adapter: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4041)

- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4495)

  Reads raw audio data.

  **Call shape [`drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4495):**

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

  **Implementation in header:** [dr_wav.h:5943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5943) · [LMX adapter: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4484)

  Source: [dr_wav.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1057) · [LMX adapter: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4484) · [dr_wav.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1070) · [LMX adapter: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9fc407beecafe0c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1070 (dr_wav: drwav_read_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1070) · [LMX adapter: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4484)

<a id="family-audio-ogg"></a>
### Ogg data

| Arguments | Meaning and use |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Ogg source: file, SDL stream or `memory` buffer of `size` bytes. |
| `err` | Destination for an error message; a successful call returns loaded audio data. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1149)

  If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

  **Call shape [`cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1149):**

  ```lm2
  audio\cute_sound\cs_load_ogg(input_path input_err)
  ```

  <a id="worked-capi_4ad2585d388c7fbc"></a>
  **LMX example · `cs_load_ogg`**

  Save the address returned by `cs_load_ogg` and check it before accessing the data.

  ```lm2
  @audio\cute_sound\cs_audio_source_t: address := audio\cute_sound\cs_load_ogg(path err)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [cute_sound.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1872) · [LMX adapter: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

  Source: [cute_sound.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-243) · [LMX adapter: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141) · [cute_sound.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-247) · [LMX adapter: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4ad2585d388c7fbc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1300)

  Provides the ability to use cs_load_ogg with an SDL_RWops object.

  **Call shape [`cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1300):**

  ```lm2
  audio\cute_sound\cs_load_ogg_rw(input_rw input_err)
  ```

  **Implementation in header:** [cute_sound.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1884) · [LMX adapter: audio.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1292)

  Source: [cute_sound.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-260) · [LMX adapter: audio.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1292) · [cute_sound.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-261) · [LMX adapter: audio.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1292)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_9b6f2eef056c4204).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1171)

  If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

  **Call shape [`cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1171):**

  ```lm2
  audio\cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
  ```

  **Implementation in header:** [cute_sound.h:1799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1799) · [LMX adapter: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

  Source: [cute_sound.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1795) · [LMX adapter: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161) · [cute_sound.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-248) · [LMX adapter: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2238)

  Closes the given FLAC decoder.

  **Call shape [`drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2238):**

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

  **Implementation in header:** [dr_flac.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9587) · [LMX adapter: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233)

  Source: [dr_flac.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-877) · [LMX adapter: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233) · [dr_flac.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-903) · [LMX adapter: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_fd74c21c47a41fe2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:903 (dr_flac: drflac_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-903) · [LMX adapter: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233)

- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2097)

  Frees memory that was allocated internally by dr_flac.

  **Call shape [`drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2097):**

  ```lm2
  audio\dr_flac\drflac_free(input_p input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set pAllocationCallbacks to the same object that was passed to drflac_open_*_and_read_pcm_frames_*(). If you originally passed in NULL, pass in NULL for this.

  </details>

  **Implementation in header:** [dr_flac.h:12946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12946) · [LMX adapter: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089)

  Source: [dr_flac.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1201) · [LMX adapter: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089) · [dr_flac.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1206) · [LMX adapter: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_b8ac4e94f7c1f22e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1206 (dr_flac: drflac_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1206) · [LMX adapter: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089)

- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2113)

  Initializes a cuesheet track iterator. This can be used for iterating over the cuesheet tracks in a CUESHEET metadata block.

  **Call shape [`drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2113):**

  ```lm2
  audio\dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
  ```

  **Implementation in header:** [dr_flac.h:12999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12999) · [LMX adapter: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102)

  Source: [dr_flac.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1255) · [LMX adapter: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102) · [dr_flac.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1259) · [LMX adapter: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_9a30ab5a82f773fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1259 (dr_flac: drflac_init_cuesheet_track_iterator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1259) · [LMX adapter: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102)

- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2203)

  Initializes a vorbis comment iterator. This can be used for iterating over the vorbis comments in a VORBIS_COMMENT metadata block.

  **Call shape [`drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2203):**

  ```lm2
  audio\dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
  ```

  **Implementation in header:** [dr_flac.h:12958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12958) · [LMX adapter: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192)

  Source: [dr_flac.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1216) · [LMX adapter: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192) · [dr_flac.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1220) · [LMX adapter: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_af1c823c0d985232).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1220 (dr_flac: drflac_init_vorbis_comment_iterator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1220) · [LMX adapter: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192)

- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2129)

  Goes to the next cuesheet track in the given iterator. If DRFLAC_FALSE is returned it means there are no more comments.

  **Call shape [`drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2129):**

  ```lm2
  audio\dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
  ```

  **Implementation in header:** [dr_flac.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-13009) · [LMX adapter: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118)

  Source: [dr_flac.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1261) · [LMX adapter: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118) · [dr_flac.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1262) · [LMX adapter: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_a992fafae4402adf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1262 (dr_flac: drflac_next_cuesheet_track)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1262) · [LMX adapter: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118)

- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2219)

  Goes to the next vorbis comment in the given iterator. If null is returned it means there are no more comments. The returned string is NOT null terminated.

  **Call shape [`drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2219):**

  ```lm2
  audio\dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
  ```

  **Implementation in header:** [dr_flac.h:12968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12968) · [LMX adapter: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208)

  Source: [dr_flac.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1222) · [LMX adapter: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208) · [dr_flac.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1226) · [LMX adapter: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f8b08c531ffee621).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1226 (dr_flac: drflac_next_vorbis_comment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1226) · [LMX adapter: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208)

- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L2010)

  Opens a FLAC decoder.

  **Call shape [`drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L2010):**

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

  **Implementation in header:** [dr_flac.h:9569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9569) · [LMX adapter: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995)

  Source: [dr_flac.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-710) · [LMX adapter: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-761) · [LMX adapter: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_e55c01161d8af916).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:761 (dr_flac: drflac_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-761) · [LMX adapter: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995)

- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2084)

  Same as drflac_open_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape [`drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2084):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12789) · [LMX adapter: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064)

  Source: [dr_flac.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1178) · [LMX adapter: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064) · [dr_flac.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1179) · [LMX adapter: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_89b4dc8f781f88b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1179 (dr_flac: drflac_open_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1179) · [LMX adapter: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064)

- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2035)

  Same as drflac_open_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape [`drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2035):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12767) · [LMX adapter: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015)

  Source: [dr_flac.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1175) · [LMX adapter: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015) · [dr_flac.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1176) · [LMX adapter: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_1100b14cd28755b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1176 (dr_flac: drflac_open_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1176) · [LMX adapter: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015)

- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2060)

  Opens a FLAC stream from the given callbacks and fully decodes it in a single operation. The return value is a pointer to the sample data as interleaved signed 32-bit PCM. The returned data must be freed with drflac_free().

  **Call shape [`drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2060):**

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

  **Implementation in header:** [dr_flac.h:12745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12745) · [LMX adapter: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039)

  Source: [dr_flac.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1161) · [LMX adapter: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039) · [dr_flac.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1173) · [LMX adapter: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_d0eded0a34f584ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1173 (dr_flac: drflac_open_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1173) · [LMX adapter: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039)

- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1735)

  Opens a FLAC decoder from the file at the given path.

  **Call shape [`drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1735):**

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

  **Implementation in header:** [dr_flac.h:9364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9364) · [LMX adapter: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725)

  Source: [dr_flac.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1014) · [LMX adapter: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725) · [dr_flac.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1049) · [LMX adapter: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_541b7bb70ab5f213).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1049 (dr_flac: drflac_open_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1049) · [LMX adapter: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725)

- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1790)

  Same as drflac_open_file_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape [`drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1790):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12856) · [LMX adapter: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776)

  Source: [dr_flac.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1188) · [LMX adapter: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776) · [dr_flac.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1189) · [LMX adapter: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_7aaf991770aa51a3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1189 (dr_flac: drflac_open_file_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1189) · [LMX adapter: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776)

- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1754)

  Same as drflac_open_file_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape [`drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1754):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12834) · [LMX adapter: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740)

  Source: [dr_flac.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1185) · [LMX adapter: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740) · [dr_flac.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1186) · [LMX adapter: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_154eaa19d93be1fa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1186 (dr_flac: drflac_open_file_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1186) · [LMX adapter: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740)

- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1772)

  Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a file.

  **Call shape [`drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1772):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12812) · [LMX adapter: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758)

  Source: [dr_flac.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1182) · [LMX adapter: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758) · [dr_flac.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1183) · [LMX adapter: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_494f31faa603ddb6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1183 (dr_flac: drflac_open_file_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1183) · [LMX adapter: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758)

- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1918)

  **Call shape [`drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1918):**

  ```lm2
  audio\dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:9383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9383) · [LMX adapter: audio.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1910)

  Source: [dr_flac.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1050) · [LMX adapter: audio.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1910)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_346e0280b5c335c6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1050 (dr_flac: drflac_open_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1050) · [LMX adapter: audio.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1910)

- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1720)

  Opens a FLAC decoder from the file at the given path and notifies the caller of the metadata chunks (album art, etc.)

  **Call shape [`drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1720):**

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

  **Implementation in header:** [dr_flac.h:9402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9402) · [LMX adapter: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705)

  Source: [dr_flac.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1052) · [LMX adapter: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705) · [dr_flac.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1085) · [LMX adapter: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c8ef8cb4e9b58217).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1085 (dr_flac: drflac_open_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1085) · [LMX adapter: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705)

- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1905)

  **Call shape [`drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1905):**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9421) · [LMX adapter: audio.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1893)

  Source: [dr_flac.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1086) · [LMX adapter: audio.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1893)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_a1f14027539b1d43).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1086 (dr_flac: drflac_open_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1086) · [LMX adapter: audio.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1893)

- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1827)

  Opens a FLAC decoder from a pre-allocated block of memory

  **Call shape [`drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1827):**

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

  **Implementation in header:** [dr_flac.h:9505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9505) · [LMX adapter: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816)

  Source: [dr_flac.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1089) · [LMX adapter: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816) · [dr_flac.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1120) · [LMX adapter: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_69054cdaa7adc713).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1120 (dr_flac: drflac_open_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1120) · [LMX adapter: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816)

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
          @audio\dr_flac\drflac: decoder := audio\dr_flac\drflac_open_memory(@SystemsFixtures\flac[0] length(SystemsFixtures\flac) 0)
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

- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1888)

  Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

  **Call shape [`drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1888):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12923) · [LMX adapter: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872)

  Source: [dr_flac.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1198) · [LMX adapter: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872) · [dr_flac.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1199) · [LMX adapter: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_0aaa806ba95cd1a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1199 (dr_flac: drflac_open_memory_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1199) · [LMX adapter: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872)

- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1848)

  Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

  **Call shape [`drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1848):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12901) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832)

  Source: [dr_flac.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1195) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832) · [dr_flac.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1196) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_379b9e7fbd87a999).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1196 (dr_flac: drflac_open_memory_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1196) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832)

- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1868)

  Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a block of memory.

  **Call shape [`drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1868):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_flac.h:12879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12879) · [LMX adapter: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852)

  Source: [dr_flac.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1192) · [LMX adapter: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852) · [dr_flac.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1193) · [LMX adapter: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_4675971f7bda25b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1193 (dr_flac: drflac_open_memory_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1193) · [LMX adapter: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852)

- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1811)

  Opens a FLAC decoder from a pre-allocated block of memory and notifies the caller of the metadata chunks (album art, etc.)

  **Call shape [`drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1811):**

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

  **Implementation in header:** [dr_flac.h:9536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9536) · [LMX adapter: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795)

  Source: [dr_flac.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1122) · [LMX adapter: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1155) · [LMX adapter: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_5d7ff0d83c29226a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1155 (dr_flac: drflac_open_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1155) · [LMX adapter: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795)

- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1941)

  Opens a FLAC stream with relaxed validation of the header block.

  **Call shape [`drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1941):**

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

  **Implementation in header:** [dr_flac.h:9573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9573) · [LMX adapter: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923)

  Source: [dr_flac.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-763) · [LMX adapter: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-805) · [LMX adapter: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c6d3b855e5f36436).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:805 (dr_flac: drflac_open_relaxed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-805) · [LMX adapter: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923)

- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1964)

  Opens a FLAC decoder and notifies the caller of the metadata chunks (album art, etc.).

  **Call shape [`drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1964):**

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

  **Implementation in header:** [dr_flac.h:9578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9578) · [LMX adapter: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946)

  Source: [dr_flac.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-807) · [LMX adapter: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-865) · [LMX adapter: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_9705b14678078375).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:865 (dr_flac: drflac_open_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-865) · [LMX adapter: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946)

- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1990)

  The same as drflac_open_with_metadata(), except attempts to open the stream even when a header block is not present.

  **Call shape [`drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1990):**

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

  **Implementation in header:** [dr_flac.h:9582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9582) · [LMX adapter: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969)

  Source: [dr_flac.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-867) · [LMX adapter: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969) · [dr_flac.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-875) · [LMX adapter: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_5c14b0e462217f26).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:875 (dr_flac: drflac_open_with_metadata_relaxed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-875) · [LMX adapter: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969)

- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2187)

  Reads sample data from the given FLAC decoder, output as interleaved 32-bit floating point PCM.

  **Call shape [`drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2187):**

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

  **Implementation in header:** [dr_flac.h:12530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12530) · [LMX adapter: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177)

  Source: [dr_flac.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-963) · [LMX adapter: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177) · [dr_flac.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-990) · [LMX adapter: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_3be7058dbe806c2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:990 (dr_flac: drflac_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-990) · [LMX adapter: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177)

- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2157)

  Reads sample data from the given FLAC decoder, output as interleaved signed 16-bit PCM.

  **Call shape [`drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2157):**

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

  **Implementation in header:** [dr_flac.h:11584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-11584) · [LMX adapter: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147)

  Source: [dr_flac.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-934) · [LMX adapter: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147) · [dr_flac.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-961) · [LMX adapter: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_155ab251e562252f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:961 (dr_flac: drflac_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-961) · [LMX adapter: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147)

- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2172)

  Reads sample data from the given FLAC decoder, output as interleaved signed 32-bit PCM.

  **Call shape [`drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2172):**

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

  **Implementation in header:** [dr_flac.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-10610) · [LMX adapter: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162)

  Source: [dr_flac.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-906) · [LMX adapter: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162) · [dr_flac.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-931) · [LMX adapter: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_693467a90ba19824).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:931 (dr_flac: drflac_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-931) · [LMX adapter: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162)

- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2142)

  Seeks to the PCM frame at the given index.

  **Call shape [`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2142):**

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

  **Implementation in header:** [dr_flac.h:12578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12578) · [LMX adapter: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134)

  Source: [dr_flac.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-992) · [LMX adapter: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134) · [dr_flac.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1009) · [LMX adapter: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f08afdc52770e901).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1009 (dr_flac: drflac_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1009) · [LMX adapter: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134)

- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2249)

  **Call shape [`drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2249):**

  ```lm2
  audio\dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [dr_flac.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1656) · [LMX adapter: audio.lm2:2243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2243)

  Source: [dr_flac.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-215) · [LMX adapter: audio.lm2:2243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2243)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_6c7fa1baa53efea3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:215 (dr_flac: drflac_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-215) · [LMX adapter: audio.lm2:2243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2243)

- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2228)

  **Call shape [`drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2228):**

  ```lm2
  audio\dr_flac\drflac_version_string()
  ```

  <a id="worked-capi_c0e6c38a3e9ff2aa"></a>
  **LMX example · `drflac_version_string`**

  Save the address returned by `drflac_version_string` and check it before accessing the data.

  ```lm2
  const: @char: address := audio\dr_flac\drflac_version_string()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [dr_flac.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1671) · [LMX adapter: audio.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2223)

  Source: [dr_flac.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-216) · [LMX adapter: audio.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2223)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_c0e6c38a3e9ff2aa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:216 (dr_flac: drflac_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-216) · [LMX adapter: audio.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2223)

<a id="example-capi_f08afdc52770e901"></a>
#### LMX example · `drflac_seek_to_pcm_frame`

Open a seekable FLAC buffer and read one audio frame. Seek back to the start.

```lm2
RestartFlac:
    @audio\dr_flac\drflac: decoder
    return: audio\dr_flac\drflac_bool32
    run:
        audio\dr_flac\drflac_uint64: firstFrame := 0
        return: audio\dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
```

A successful seek gives 1. The next read starts at frame 0. Keep the input buffer alive until the decoder closes.

[`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/help/media_dr_flac.md#method-capi_f08afdc52770e901) · [Reference inputs](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L64) · [Call check](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L86)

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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2783)

  Binds a seek table to the decoder.

  **Call shape [`drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2783):**

  ```lm2
  audio\dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does _not_ make a copy of pSeekPoints - it only references it. It is up to the application to ensure this
  remains valid while it is bound to the decoder.

  Use drmp3_calculate_seek_points() to calculate the seek points.

  </details>

  **Implementation in header:** [dr_mp3.h:4927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4927) · [LMX adapter: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772)

  Source: [dr_mp3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-544) · [LMX adapter: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772) · [dr_mp3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-552) · [LMX adapter: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_ffb82c47e638cc0a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:552 (dr_mp3: drmp3_bind_seek_table)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-552) · [LMX adapter: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772)

- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2846)

  Calculates the seekpoints based on PCM frames. This is slow.

  **Call shape [`drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2846):**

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

  **Implementation in header:** [dr_mp3.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4817) · [LMX adapter: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834)

  Source: [dr_mp3.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-533) · [LMX adapter: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834) · [dr_mp3.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-542) · [LMX adapter: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_02b6cd57bf5d28c2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:542 (dr_mp3: drmp3_calculate_seek_points)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-542) · [LMX adapter: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834)

- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2635)

  Frees any memory that was allocated by a public drmp3 API.

  **Call shape [`drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2635):**

  ```lm2
  audio\dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5159) · [LMX adapter: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627)

  Source: [dr_mp3.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-578) · [LMX adapter: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627) · [dr_mp3.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-581) · [LMX adapter: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_dca02f86a9ac18f9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:581 (dr_mp3: drmp3_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-581) · [LMX adapter: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627)

- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2861)

  Calculates the total number of MP3 and PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

  **Call shape [`drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2861):**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is equivalent to calling drmp3_get_mp3_frame_count() and drmp3_get_pcm_frame_count() except that it's more efficient.

  </details>

  **Implementation in header:** [dr_mp3.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4690) · [LMX adapter: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851)

  Source: [dr_mp3.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-525) · [LMX adapter: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851) · [dr_mp3.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-531) · [LMX adapter: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_5b23779478a1ccfb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:531 (dr_mp3: drmp3_get_mp3_and_pcm_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-531) · [LMX adapter: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851)

- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2916)

  Calculates the total number of MP3 frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

  **Call shape [`drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2916):**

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

  **Implementation in header:** [dr_mp3.h:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4785) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

  Source: [dr_mp3.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-519) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909) · [dr_mp3.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-523) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3af2fcdadc405762).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:523 (dr_mp3: drmp3_get_mp3_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-523) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2924)

  Calculates the total number of PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Should be considered a hint. Unreliable for malformed streams. Runs in linear time. Returns 0 on error.

  **Call shape [`drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2924):**

  ```lm2
  audio\dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
  ```

  **Implementation in header:** [dr_mp3.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4751) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

  Source: [dr_mp3.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-513) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909) · [dr_mp3.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-517) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_d184673810071299).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:517 (dr_mp3: drmp3_get_pcm_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-517) · [LMX adapter: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2767)

  Initializes an MP3 decoder.

  **Call shape [`drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2767):**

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

  **Implementation in header:** [dr_mp3.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3463) · [LMX adapter: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748)

  Source: [dr_mp3.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-445) · [LMX adapter: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748) · [dr_mp3.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-459) · [LMX adapter: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_e085bfdfad662f72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:459 (dr_mp3: drmp3_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-459) · [LMX adapter: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748)

- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2670)

  **Call shape [`drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2670):**

  ```lm2
  audio\dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4237) · [LMX adapter: audio.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2660)

  Source: [dr_mp3.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-483) · [LMX adapter: audio.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2660)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_4e5b4cd0e49f2b71).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:483 (dr_mp3: drmp3_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-483) · [LMX adapter: audio.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2660)

- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2743)

  **Call shape [`drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2743):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4242) · [LMX adapter: audio.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2733)

  Source: [dr_mp3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-484) · [LMX adapter: audio.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2733)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_e2badf4fd026a58a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:484 (dr_mp3: drmp3_init_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-484) · [LMX adapter: audio.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2733)

- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2655)

  Initializes an MP3 decoder from a file.

  **Call shape [`drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2655):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This holds the internal FILE object until drmp3_uninit() is called. Keep this in mind if you're caching drmp3
  objects because the operating system may restrict the number of file handles an application can have open at
  any given time.

  </details>

  **Implementation in header:** [dr_mp3.h:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4189) · [LMX adapter: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640)

  Source: [dr_mp3.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-473) · [LMX adapter: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640) · [dr_mp3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-480) · [LMX adapter: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3c59bd94c51fe71e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:480 (dr_mp3: drmp3_init_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-480) · [LMX adapter: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640)

- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2728)

  **Call shape [`drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2728):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4213) · [LMX adapter: audio.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2714)

  Source: [dr_mp3.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-481) · [LMX adapter: audio.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2714)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_f2e026c539af0c54).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:481 (dr_mp3: drmp3_init_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-481) · [LMX adapter: audio.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2714)

- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2709)

  **Call shape [`drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2709):**

  ```lm2
  audio\dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3573) · [LMX adapter: audio.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2697)

  Source: [dr_mp3.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-470) · [LMX adapter: audio.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_71510c3f6821670c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:470 (dr_mp3: drmp3_init_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-470) · [LMX adapter: audio.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2697)

- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2692)

  Initializes an MP3 decoder from a block of memory.

  **Call shape [`drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2692):**

  ```lm2
  audio\dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
  the lifetime of the drmp3 object.

  The buffer should contain the contents of the entire MP3 file.

  </details>

  **Implementation in header:** [dr_mp3.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3538) · [LMX adapter: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675)

  Source: [dr_mp3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-461) · [LMX adapter: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675) · [dr_mp3.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-469) · [LMX adapter: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_dbbf5f7627f74072).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:469 (dr_mp3: drmp3_init_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-469) · [LMX adapter: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675)

- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2895)

  Allocates a block of memory on the heap.

  **Call shape [`drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2895):**

  ```lm2
  audio\dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5150) · [LMX adapter: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886)

  Source: [dr_mp3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-573) · [LMX adapter: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886) · [dr_mp3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-576) · [LMX adapter: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_72b8288581f542a9).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:576 (dr_mp3: drmp3_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-576) · [LMX adapter: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886)

- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2622)

  Opens an decodes an entire MP3 stream as a single operation.

  **Call shape [`drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2622):**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On output pConfig will receive the channel count and sample rate of the stream.

  Free the returned pointer with drmp3_free().

  </details>

  **Implementation in header:** [dr_mp3.h:5086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5086) · [LMX adapter: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603)

  Source: [dr_mp3.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-555) · [LMX adapter: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603) · [dr_mp3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-562) · [LMX adapter: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_a73287fd983ed9d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:562 (dr_mp3: drmp3_open_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-562) · [LMX adapter: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603)

- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2599)

  **Call shape [`drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2599):**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5096) · [LMX adapter: audio.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2581)

  Source: [dr_mp3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-563) · [LMX adapter: audio.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2581)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_467d2b60e547912c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:563 (dr_mp3: drmp3_open_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-563) · [LMX adapter: audio.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2581)

- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2525)

  **Call shape [`drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2525):**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5129) · [LMX adapter: audio.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2513)

  Source: [dr_mp3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-569) · [LMX adapter: audio.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2513)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3b890ca4e6169b3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:569 (dr_mp3: drmp3_open_file_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-569) · [LMX adapter: audio.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2513)

- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2509)

  **Call shape [`drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2509):**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5139) · [LMX adapter: audio.lm2:2497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2497)

  Source: [dr_mp3.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-570) · [LMX adapter: audio.lm2:2497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2497)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_fb5ea65dcbaa74b6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:570 (dr_mp3: drmp3_open_file_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-570) · [LMX adapter: audio.lm2:2497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2497)

- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2576)

  **Call shape [`drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2576):**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5107) · [LMX adapter: audio.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2562)

  Source: [dr_mp3.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-565) · [LMX adapter: audio.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2562)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_96123dd58c6e46f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:565 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-565) · [LMX adapter: audio.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2562)

- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2558)

  **Call shape [`drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2558):**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_mp3.h:5117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5117) · [LMX adapter: audio.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2544)

  Source: [dr_mp3.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-566) · [LMX adapter: audio.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2544)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_6f5de296d84f8864).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:566 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-566) · [LMX adapter: audio.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2544)

- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2829)

  Reads PCM frames as interleaved 32-bit IEEE floating point PCM.

  **Call shape [`drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2829):**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

  </details>

  **Implementation in header:** [dr_mp3.h:4404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4404) · [LMX adapter: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818)

  Source: [dr_mp3.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-492) · [LMX adapter: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818) · [dr_mp3.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-497) · [LMX adapter: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_fceecda4040169b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:497 (dr_mp3: drmp3_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-497) · [LMX adapter: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818)

- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2813)

  Reads PCM frames as interleaved signed 16-bit integer PCM.

  **Call shape [`drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2813):**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

  </details>

  **Implementation in header:** [dr_mp3.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4441) · [LMX adapter: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802)

  Source: [dr_mp3.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-499) · [LMX adapter: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802) · [dr_mp3.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-504) · [LMX adapter: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_3ebdcf0c906fed1a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:504 (dr_mp3: drmp3_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-504) · [LMX adapter: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802)

- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2797)

  Seeks to a specific frame.

  **Call shape [`drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2797):**

  ```lm2
  audio\dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this is _not_ an MP3 frame, but rather a PCM frame.

  </details>

  **Implementation in header:** [dr_mp3.h:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4672) · [LMX adapter: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788)

  Source: [dr_mp3.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-506) · [LMX adapter: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788) · [dr_mp3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-511) · [LMX adapter: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_1b35f3dee35d54f1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:511 (dr_mp3: drmp3_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-511) · [LMX adapter: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788)

- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2933)

  Uninitializes an MP3 decoder.

  **Call shape [`drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2933):**

  ```lm2
  audio\dr_mp3\drmp3_uninit(input_pMP3)
  ```

  **Implementation in header:** [dr_mp3.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4248) · [LMX adapter: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928)

  Source: [dr_mp3.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-487) · [LMX adapter: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928) · [dr_mp3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-490) · [LMX adapter: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_a101fa4df106c49e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:490 (dr_mp3: drmp3_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-490) · [LMX adapter: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928)

- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2945)

  End Inline

  **Call shape [`drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2945):**

  ```lm2
  audio\dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [dr_mp3.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-604) · [LMX adapter: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938)

  Source: [dr_mp3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-238) · [LMX adapter: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938) · [dr_mp3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-241) · [LMX adapter: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_9d5683221e476793).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:241 (dr_mp3: drmp3_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-241) · [LMX adapter: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938)

- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2904)

  **Call shape [`drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2904):**

  ```lm2
  audio\dr_mp3\drmp3_version_string()
  ```

  **Implementation in header:** [dr_mp3.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-619) · [LMX adapter: audio.lm2:2899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2899)

  Source: [dr_mp3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-242) · [LMX adapter: audio.lm2:2899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2899)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_03e76879a2152b91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:242 (dr_mp3: drmp3_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-242) · [LMX adapter: audio.lm2:2899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2899)

- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2881)

  Reads a frame from a low level decoder.

  **Call shape [`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2881):**

  ```lm2
  audio\dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Implementation in header:** [dr_mp3.h:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2342) · [LMX adapter: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866)

  Source: [dr_mp3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-308) · [LMX adapter: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866) · [dr_mp3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-309) · [LMX adapter: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_decf731eafcbadf0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:309 (dr_mp3: drmp3dec_decode_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-309) · [LMX adapter: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866)

- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2539)

  Helper for converting between f32 and s16.

  **Call shape [`drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2539):**

  ```lm2
  audio\dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Implementation in header:** [dr_mp3.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2440) · [LMX adapter: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530)

  Source: [dr_mp3.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-311) · [LMX adapter: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530) · [dr_mp3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-312) · [LMX adapter: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_bca8f284b0f812cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:312 (dr_mp3: drmp3dec_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-312) · [LMX adapter: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530)

  <a id="scenario-more_systems_mp3_pcm_quantize"></a>
  **Convert audio samples to 16-bit PCM**

  Convert floating samples from −1 to 1 into integer PCM samples. PCM stores each sample’s amplitude without compression.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3PcmQuantize:
      return: int
      run:
          []float: samples := [-1.0, -0.5, 0.0, 0.5, 1.0]
          [5]short: pcm
          audio\dr_mp3\drmp3dec_f32_to_s16(@samples[0] @pcm[0] 5)
          Standard\assert(pcm[0] = -32768 && pcm[1] = -16384 && pcm[2] = 0)
          Standard\assert(pcm[3] = 16384 && pcm[4] = 32767)
          Standard\puts("PCM16 = -32768, -16384, 0, 16384, 32767")
          return: 0
  ```

  Zero stays zero, the endpoints become −32768 and 32767, and half-amplitude samples become −16384 and 16384.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.lm3&lang=en&ref=main#line-1)

- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2955)

  Initializes a low level decoder.

  **Call shape [`drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2955):**

  ```lm2
  audio\dr_mp3\drmp3dec_init(input_dec)
  ```

  **Implementation in header:** [dr_mp3.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2337) · [LMX adapter: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950)

  Source: [dr_mp3.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-305) · [LMX adapter: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950) · [dr_mp3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-306) · [LMX adapter: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_bd4b77ae672c761d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:306 (dr_mp3: drmp3dec_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-306) · [LMX adapter: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950)

- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L57078)

  Decodes one MPEG frame, first locating the next frame and skipping any leading garbage or ID3v2 tag.

  **Result:** number of PCM samples per channel, or 0 on error/EOF

  **Call shape [`mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L57078):**

  ```lm2
  audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Implementation in header:** [minimp3.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1802) · [LMX adapter: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57062)

  Source: [minimp3.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1791) · [LMX adapter: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57062) · [minimp3.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-36) · [LMX adapter: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57062)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_78e4e0e0ed659329).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3.h:36 (minimp3: mp3dec_decode_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-36) · [LMX adapter: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57062)

- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L56803)

  stdio versions of file detect, load, iterate and stream

  **Call shape [`mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L56803):**

  ```lm2
  audio\minimp3\mp3dec_detect(input_file_name)
  ```

  **Implementation in header:** [minimp3_ex.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1429) · [LMX adapter: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56797)

  Source: [minimp3_ex.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-128) · [LMX adapter: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56797) · [minimp3_ex.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-129) · [LMX adapter: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56797)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b313b25441d4e1f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:129 (minimp3: mp3dec_detect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-129) · [LMX adapter: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56797)

- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L56854)

  detect mp3/mpa format

  **Call shape [`mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L56854):**

  ```lm2
  audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
  ```

  **Implementation in header:** [minimp3_ex.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-285) · [LMX adapter: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56846)

  Source: [minimp3_ex.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-111) · [LMX adapter: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56846) · [minimp3_ex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-112) · [LMX adapter: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56846)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_7e39e65659d399ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:112 (minimp3: mp3dec_detect_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-112) · [LMX adapter: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56846)

- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L57018)

  **Call shape [`mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L57018):**

  ```lm2
  audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
  ```

  **Implementation in header:** [minimp3_ex.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-290) · [LMX adapter: audio.lm2:57009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57009)

  Source: [minimp3_ex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-113) · [LMX adapter: audio.lm2:57009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57009)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b5821f136a1da6ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:113 (minimp3: mp3dec_detect_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-113) · [LMX adapter: audio.lm2:57009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57009)

- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L56813)

  **Call shape [`mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L56813):**

  ```lm2
  audio\minimp3\mp3dec_detect_w(input_file_name)
  ```

  **Implementation in header:** [minimp3_ex.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1483) · [LMX adapter: audio.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56808)

  Source: [minimp3_ex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-134) · [LMX adapter: audio.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56808)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_4dc354e12a705be6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:134 (minimp3: mp3dec_detect_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-134) · [LMX adapter: audio.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56808)

- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L57227)

  **Call shape [`mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L57227):**

  ```lm2
  audio\minimp3\mp3dec_ex_close(input_dec)
  ```

  **Implementation in header — source variants:** [minimp3_ex.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1466) · [LMX adapter: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57222) · [minimp3_ex.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1519) · [LMX adapter: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57222)

  Source: [minimp3_ex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-123) · [LMX adapter: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57222)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_e09c6536df236407).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:123 (minimp3: mp3dec_ex_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-123) · [LMX adapter: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57222)

- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L56903)

  **Call shape [`mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L56903):**

  ```lm2
  audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1456) · [LMX adapter: audio.lm2:56892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56892)

  Source: [minimp3_ex.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-132) · [LMX adapter: audio.lm2:56892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56892)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_52d2135103a491db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:132 (minimp3: mp3dec_ex_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-132) · [LMX adapter: audio.lm2:56892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56892)

- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L56922)

  streaming decoder with seeking capability

  **Call shape [`mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L56922):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-737) · [LMX adapter: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56908)

  Source: [minimp3_ex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-120) · [LMX adapter: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56908) · [minimp3_ex.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-121) · [LMX adapter: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56908)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_bbb82ed76de042e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:121 (minimp3: mp3dec_ex_open_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-121) · [LMX adapter: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56908)

- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L56970)

  **Call shape [`mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L56970):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1064) · [LMX adapter: audio.lm2:56959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56959)

  Source: [minimp3_ex.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-122) · [LMX adapter: audio.lm2:56959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56959)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_56c1d346c362e5a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:122 (minimp3: mp3dec_ex_open_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-122) · [LMX adapter: audio.lm2:56959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56959)

- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L56938)

  **Call shape [`mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L56938):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
  ```

  **Implementation in header:** [minimp3_ex.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1510) · [LMX adapter: audio.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56927)

  Source: [minimp3_ex.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-137) · [LMX adapter: audio.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_9bc6cfce8e6365db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:137 (minimp3: mp3dec_ex_open_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-137) · [LMX adapter: audio.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56927)

- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L56954)

  **Call shape [`mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L56954):**

  ```lm2
  audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
  ```

  **Implementation in header:** [minimp3_ex.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1037) · [LMX adapter: audio.lm2:56943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56943)

  Source: [minimp3_ex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-126) · [LMX adapter: audio.lm2:56943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56943)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_d90207d202d0351e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:126 (minimp3: mp3dec_ex_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-126) · [LMX adapter: audio.lm2:56943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56943)

- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L56990)

  **Call shape [`mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L56990):**

  ```lm2
  audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
  ```

  **Implementation in header:** [minimp3_ex.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-937) · [LMX adapter: audio.lm2:56975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56975)

  Source: [minimp3_ex.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-125) · [LMX adapter: audio.lm2:56975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56975)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b27b07194f0c01b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:125 (minimp3: mp3dec_ex_read_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-125) · [LMX adapter: audio.lm2:56975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56975)

- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L57004)

  **Call shape [`mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L57004):**

  ```lm2
  audio\minimp3\mp3dec_ex_seek(input_dec input_position)
  ```

  **Implementation in header:** [minimp3_ex.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-781) · [LMX adapter: audio.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56995)

  Source: [minimp3_ex.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-124) · [LMX adapter: audio.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56995)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_006e1e36ac88decf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:124 (minimp3: mp3dec_ex_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-124) · [LMX adapter: audio.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56995)

- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L56841)

  **Call shape [`mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L56841):**

  ```lm2
  audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Implementation in header:** [minimp3.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1899) · [LMX adapter: audio.lm2:56833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56833)

  Source: [minimp3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-34) · [LMX adapter: audio.lm2:56833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56833)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_688dd86b048a6b71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3.h:34 (minimp3: mp3dec_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-34) · [LMX adapter: audio.lm2:56833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56833)

- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L57236)

  **Call shape [`mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L57236):**

  ```lm2
  audio\minimp3\mp3dec_init(input_dec)
  ```

  **Implementation in header:** [minimp3.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1786) · [LMX adapter: audio.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57232)

  Source: [minimp3.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-29) · [LMX adapter: audio.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57232)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_826d8c880af3e96c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3.h:29 (minimp3: mp3dec_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-29) · [LMX adapter: audio.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57232)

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
          int: samples := audio\minimp3\mp3dec_decode_frame(@decoder @frame[0] 417 @pcm[0] @info)
          Standard\assert(samples = 1152 && info\channels = 2 && info\hz = 44100)
          Standard\assert(info\frame_bytes = 417)
          int: i := 0
          while: i < samples * info\channels
              Standard\assert(pcm[i] = 0)
              i += 1
          Standard\puts("MP3: 1152 silent stereo samples at 44100 Hz")
          return: 0
  ```

  It returns 1152 samples per channel, all zero in PCM. The frame metadata reports two channels and a 44100 Hz sample rate.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.lm3&lang=en&ref=main#line-1)

- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L56828)

  **Call shape [`mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L56828):**

  ```lm2
  audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1447) · [LMX adapter: audio.lm2:56818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56818)

  Source: [minimp3_ex.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-131) · [LMX adapter: audio.lm2:56818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_48960870eab676e3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:131 (minimp3: mp3dec_iterate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-131) · [LMX adapter: audio.lm2:56818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56818)

- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L56872)

  iterate through frames

  **Call shape [`mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L56872):**

  ```lm2
  audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-557) · [LMX adapter: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56859)

  Source: [minimp3_ex.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-117) · [LMX adapter: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56859) · [minimp3_ex.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-118) · [LMX adapter: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56859)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_5c23372f0261e08c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:118 (minimp3: mp3dec_iterate_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-118) · [LMX adapter: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56859)

- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L57037)

  **Call shape [`mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L57037):**

  ```lm2
  audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-597) · [LMX adapter: audio.lm2:57023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57023)

  Source: [minimp3_ex.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-119) · [LMX adapter: audio.lm2:57023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_e2a7abe504114a0c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:119 (minimp3: mp3dec_iterate_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-119) · [LMX adapter: audio.lm2:57023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57023)

- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L56887)

  **Call shape [`mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L56887):**

  ```lm2
  audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1501) · [LMX adapter: audio.lm2:56877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56877)

  Source: [minimp3_ex.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-136) · [LMX adapter: audio.lm2:56877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_49daa7512a1cc6a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:136 (minimp3: mp3dec_iterate_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-136) · [LMX adapter: audio.lm2:56877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56877)

- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L57057)

  **Call shape [`mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L57057):**

  ```lm2
  audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1438) · [LMX adapter: audio.lm2:57042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57042)

  Source: [minimp3_ex.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-130) · [LMX adapter: audio.lm2:57042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57042)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_412788c6a4131acd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:130 (minimp3: mp3dec_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-130) · [LMX adapter: audio.lm2:57042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57042)

- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L57101)

  decode whole buffer block

  **Call shape [`mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L57101):**

  ```lm2
  audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-329) · [LMX adapter: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57083)

  Source: [minimp3_ex.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-114) · [LMX adapter: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57083) · [minimp3_ex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-115) · [LMX adapter: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57083)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_d1c3fc89c8031670).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:115 (minimp3: mp3dec_load_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-115) · [LMX adapter: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57083)

- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L57145)

  **Call shape [`mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L57145):**

  ```lm2
  audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-334) · [LMX adapter: audio.lm2:57126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57126)

  Source: [minimp3_ex.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-116) · [LMX adapter: audio.lm2:57126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57126)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_b387f78a758f511f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:116 (minimp3: mp3dec_load_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-116) · [LMX adapter: audio.lm2:57126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57126)

- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L57121)

  **Call shape [`mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L57121):**

  ```lm2
  audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Implementation in header:** [minimp3_ex.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1492) · [LMX adapter: audio.lm2:57106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57106)

  Source: [minimp3_ex.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-135) · [LMX adapter: audio.lm2:57106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57106)

  [Full method reference](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_09ef368158620a73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:135 (minimp3: mp3dec_load_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-135) · [LMX adapter: audio.lm2:57106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57106)

<a id="example-capi_decf731eafcbadf0"></a>
#### LMX example · `drmp3dec_decode_frame`

After `drmp3dec_init`, supply 16 zero bytes. Reserve frame information and space for `DRMP3_MAX_SAMPLES_PER_FRAME` samples.

```lm2
ReadMp3Frame:
    @audio\dr_mp3\drmp3dec: decoder
    const: @audio\dr_mp3\drmp3_uint8: data
    @: samples
    @audio\dr_mp3\drmp3dec_frame_info: information
    return: int
    run:
        int: size := 16
        return: audio\dr_mp3\drmp3dec_decode_frame(decoder data size samples information)
```

The input contains no audio frame. The result is 0, so there are no samples to read from the output.

[`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/help/media_dr_mp3.md#method-capi_decf731eafcbadf0) · [Reference inputs](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L78) · [Call check](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L103)

**Practical examples**

- [Convert audio samples to 16-bit PCM](../../docs/core_catalog/bindings/help/media_dr_mp3.md#scenario-more_systems_mp3_pcm_quantize)

<a id="example-capi_7e39e65659d399ff"></a>
#### LMX example · `mp3dec_detect_buf`

Probe a buffer of 16 zero bytes to identify its audio format.

```lm2
DetectMp3:
    const: @uint8_t: bytes
    return: int
    run:
        size_t: length := 16
        return: audio\minimp3\mp3dec_detect_buf(bytes length)
```

Result −4 means there is neither an ID3 tag nor an MP3 audio frame. The buffer cannot be accepted as an MP3 start.

[`mp3dec_detect_buf`](../../docs/core_catalog/bindings/help/media_minimp3.md#method-capi_7e39e65659d399ff) · [Reference inputs](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L58) · [Call check](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L73)

**Practical examples**

- [Decode a silent MP3 frame](../../docs/core_catalog/bindings/help/media_minimp3.md#scenario-more_systems_mp3_silent_frame)

<a id="family-audio-buffer"></a>
### PCM buffers

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | PCM source and its current read position. |
| `pFramesOut`, `frameCount` | Output buffer, requested PCM frames and actual frames read. |
| `loop` | Allows reading to wrap to the buffer beginning at its end. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47039)

  **Call shape [`ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47039):**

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
          audio\miniaudio\ma_uint64: requested := 256
          audio\miniaudio\ma_bool32: loop := 0
          return: audio\miniaudio\ma_audio_buffer_read_pcm_frames(clip output requested loop)
  ```

  The method returns 80. Fill the remainder separately, for example with silence.

  **Implementation in header:** [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60629) · [LMX adapter: audio.lm2:47025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47025)

  Source: [miniaudio.h:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5950) · [LMX adapter: audio.lm2:47025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47025) · [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60629) · [LMX adapter: audio.lm2:47025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47025)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_521a9bfbad8a2922).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47099)

  **Call shape [`ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47099):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(input_pAudioBufferRef input_pFramesOut input_frameCount input_loop)
  ```

  **Implementation in header:** [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60294) · [LMX adapter: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47085)

  Source: [miniaudio.h:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5914) · [LMX adapter: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47085) · [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60294) · [LMX adapter: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47085)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_79fc9e7e632c09e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47642)

  Must support pFramesOut = NULL in which case a forward seek should be performed.

  **Call shape [`ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47642):**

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
          audio\miniaudio\ma_uint64: requested := 480
          return: audio\miniaudio\ma_data_source_read_pcm_frames(source output requested framesRead)
  ```

  A complete read reports 480. At the end of a clip inspect both status and the actual count.

  **Implementation in header:** [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59536) · [LMX adapter: audio.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47627)

  Source: [miniaudio.h:5876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5876) · [LMX adapter: audio.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47627) · [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59536) · [LMX adapter: audio.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47627)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a52772972a3599e4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | PCM source and its current read position. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM frames and actual frames read. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | PCM registration specifies manager, name, data, format, channels and sample rate in Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50750)

  **Call shape [`ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50750):**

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
          audio\miniaudio\ma_uint64: request := 128
          return: audio\miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(clip output request count)
  ```

  On success count holds the frame count read. The next read starts at the new position.

  **Implementation in header:** [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71635) · [LMX adapter: audio.lm2:50736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50736)

  Source: [miniaudio.h:10579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10579) · [LMX adapter: audio.lm2:50736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50736) · [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71635) · [LMX adapter: audio.lm2:50736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50736)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_790295cf67e1abf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50852)

  **Call shape [`ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50852):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72868) · [LMX adapter: audio.lm2:50838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50838)

  Source: [miniaudio.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10610) · [LMX adapter: audio.lm2:50838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50838) · [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72868) · [LMX adapter: audio.lm2:50838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50838)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b68ccfc5a649d700).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50954)

  **Call shape [`ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50954):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_read_pcm_frames(input_pDataStream input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72478) · [LMX adapter: audio.lm2:50940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50940)

  Source: [miniaudio.h:10594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10594) · [LMX adapter: audio.lm2:50940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50940) · [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72478) · [LMX adapter: audio.lm2:50940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50940)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_95f0b9656a4f556e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50444)

  Does not copy. Increments the reference count if already exists and returns MA_SUCCESS.

  **Call shape [`ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50444):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71974) · [LMX adapter: audio.lm2:50424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50424)

  Source: [miniaudio.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10564) · [LMX adapter: audio.lm2:50424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50424) · [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71974) · [LMX adapter: audio.lm2:50424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50424)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ead7284cebdfbfae).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50601)

  **Call shape [`ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50601):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data_w(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71979) · [LMX adapter: audio.lm2:50582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50582)

  Source: [miniaudio.h:10565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10565) · [LMX adapter: audio.lm2:50582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50582) · [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71979) · [LMX adapter: audio.lm2:50582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50582)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_50c0cff205c65dc1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
