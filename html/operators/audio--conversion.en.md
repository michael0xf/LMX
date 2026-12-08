# Sample formats and channels

Sample formats and channels — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Format conversion changes sample representation; channel conversion changes channel count or order. A general data converter combines these steps with resampling and reports the numbers of input and output frames processed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L58342) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-conversion"></a>
## Sample formats and channels


<a id="family-audio-convert"></a>
### Sample format

| Arguments | Meaning and use |
| --- | --- |
| `pFramesIn`, `pFramesOut`, `pIn`, `pOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `format`, `formatIn`, `formatOut`, `channels`, `channelsIn`, `channelsOut`, `sampleRateIn`, `sampleRateOut` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `count`, `frameCount`, `frameCountIn`, `frameCountOut`, `offsetInFrames` | `count` in sample-format conversion counts individual samples; `Frames` parameters and `frameCount` count PCM frames. |
| `ditherMode` | Dithering mode when reducing bit depth. |
| `pConverter`, `pConfig` | Converter state and input/output format settings. |

- [`audio\ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L59024)

  Convert some audio data of one format to another format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L59024):**

  ```lm2
  audio\sdl\ConvertAudioSamples(input_src_spec input_src_data input_src_len input_dst_spec input_dst_data input_dst_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_audiocvt.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1541)

  Source: [SDL_audio.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2316) · [SDL_audio.h:2344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cb12c8871cecc3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_ConvertAudioSamples](https://wiki.libsdl.org/SDL3/SDL_ConvertAudioSamples) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L58444)

  Get the human readable name of an audio format.

  **Result:** the human readable name of the specified audio format or
  "SDL_AUDIO_UNKNOWN" if the format isn't recognized.

  **Call shape [`SDL_GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L58444):**

  ```lm2
  audio\sdl\GetAudioFormatName(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_audio.c:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2373)

  Source: [SDL_audio.h:2346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2346) · [SDL_audio.h:2357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2357)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86a51f523f2d286f).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioFormatName](https://wiki.libsdl.org/SDL3/SDL_GetAudioFormatName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L58455)

  Get the appropriate memset value for silencing an audio format.

  **Result:** a byte value that can be passed to memset.

  **Call shape [`SDL_GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L58455):**

  ```lm2
  audio\sdl\GetSilenceValueForFormat(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_audio.c:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2392)

  Source: [SDL_audio.h:2359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2359) · [SDL_audio.h:2373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2373)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b7be9bd8d64f605).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSilenceValueForFormat](https://wiki.libsdl.org/SDL3/SDL_GetSilenceValueForFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L44601)

  High-level helper for doing a full format conversion in one go. Returns the number of output frames. Call this with pOut set to NULL to determine the required size of the output buffer. frameCountOut should be set to the capacity of pOut. If pOut is NULL, frameCountOut is ignored.

  **Call shape [`ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L44601):**

  ```lm2
  audio\miniaudio\ma_convert_frames(input_pOut input_frameCountOut input_formatOut input_channelsOut input_sampleRateOut input_pIn input_frameCountIn input_formatIn input_channelsIn input_sampleRateIn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58238)

  Source: [miniaudio.h:5818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5818) · [miniaudio.h:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5827)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e6f1206e72fb813).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L44508)

  **Call shape [`ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L44508):**

  ```lm2
  audio\miniaudio\ma_convert_frames_ex(input_pOut input_frameCountOut input_pIn input_frameCountIn input_pConfig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58248)

  Source: [miniaudio.h:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5828) · [miniaudio.h:58248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L58248)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2461eaba8175d5db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L44488)

  **Call shape [`ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L44488):**

  ```lm2
  audio\miniaudio\ma_convert_pcm_frames_format(input_pOut input_formatOut input_pIn input_formatIn input_frameCount input_channels input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47236)

  Source: [miniaudio.h:5693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5693) · [miniaudio.h:47236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47236)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_66b2a2671c7008d3).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43384)

  **Call shape [`ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43384):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init(input_formatIn input_formatOut input_channelsIn input_channelsOut input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56119)

  Source: [miniaudio.h:5615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5615) · [miniaudio.h:56119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L56119)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_126e7a85ec00ee8d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52494)

  **Call shape [`ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52494):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [miniaudio.h:56104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56104)

  Source: [miniaudio.h:5614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5614)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_22240a743103803e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45160)

  **Call shape [`ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45160):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_expected_output_frame_count(input_pConverter input_inputFrameCount input_pOutputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57206)

  Source: [miniaudio.h:5661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5661) · [miniaudio.h:57206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L57206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_391cd3982ecf5b43).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45145)

  **Call shape [`ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45145):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56260)

  Source: [miniaudio.h:5651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5651) · [miniaudio.h:5612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5612)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7e5e80db8fafa0ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45189)

  **Call shape [`ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45189):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57226)

  Source: [miniaudio.h:5662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5662) · [miniaudio.h:57226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L57226)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7b229c35ba1a0e9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L52657)

  **Call shape [`ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L52657):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_latency(input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57160)

  Source: [miniaudio.h:5658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5658) · [miniaudio.h:5649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5ff357022ae1027).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45197)

  **Call shape [`ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45197):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57241)

  Source: [miniaudio.h:5663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5663) · [miniaudio.h:57241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L57241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6e9b2d375109494).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L52663)

  **Call shape [`ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L52663):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_latency(input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57173)

  Source: [miniaudio.h:5659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5659) · [miniaudio.h:5649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_624b784615bcccef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45174)

  **Call shape [`ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45174):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_required_input_frame_count(input_pConverter input_outputFrameCount input_pInputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57186)

  Source: [miniaudio.h:5660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5660) · [miniaudio.h:57186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L57186)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dbdfafca42c1705a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L45131)

  **Call shape [`ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L45131):**

  ```lm2
  audio\miniaudio\ma_data_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56414)

  Source: [miniaudio.h:5653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5653) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b2614997da3a33f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45113)

  **Call shape [`ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45113):**

  ```lm2
  audio\miniaudio\ma_data_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56281)

  Source: [miniaudio.h:5652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5652) · [miniaudio.h:5612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5612)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_616003e9f91f8d0a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47400)

  **Call shape [`ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47400):**

  ```lm2
  audio\miniaudio\ma_data_converter_process_pcm_frames(input_pConverter input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57116)

  Source: [miniaudio.h:5655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5655) · [miniaudio.h:5649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cade5e71f4e6d5dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L53817)

  **Call shape [`ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L53817):**

  ```lm2
  audio\miniaudio\ma_data_converter_reset(input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57256)

  Source: [miniaudio.h:5664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5664) · [miniaudio.h:5649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_073638e002e969f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L47428)

  **Call shape [`ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L47428):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate(input_pConverter input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57134)

  Source: [miniaudio.h:5656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5656) · [miniaudio.h:5649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_71e067d40fedecd5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L47413)

  **Call shape [`ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L47413):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate_ratio(input_pConverter input_ratioInOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57147)

  Source: [miniaudio.h:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5657) · [miniaudio.h:5649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5649)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b8f4b59d5195812).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47441)

  **Call shape [`ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47441):**

  ```lm2
  audio\miniaudio\ma_data_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56444)

  Source: [miniaudio.h:5654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5654) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cc6fb9c99f70f7a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43914)

  Deinterleaves an interleaved buffer.

  **Call shape [`ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43914):**

  ```lm2
  audio\miniaudio\ma_deinterleave_pcm_frames(input_format input_channels input_frameCount input_pInterleavedPCMFrames input_ppDeinterleavedPCMFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47241)

  Source: [miniaudio.h:5695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5695) · [miniaudio.h:5698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5698)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_394b040aa097b11b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L43407)

  **Upstream usage excerpt:**

  ```c
      if (pDevice->capture.format != pDevice->playback.format || pDevice->capture.channels != pDevice->playback.channels) {
          return;
      }

      /* In this example the format and channel count are the same for both input and output which means we can just memcpy(). */
      MA_COPY_MEMORY(pOutput, pInput, frameCount * ma_get_bytes_per_frame(pDevice->capture.format, pDevice->capture.channels));
  }

  int main(int argc, char** argv)
  {
      ma_result result;
      ma_device_config deviceConfig;
      ma_device device;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройства ввода и вывода; возможна акустическая обратная связь.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L43407):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_frame(input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:6171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6171)

  Source: [miniaudio.h:6171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6171) · [simple_duplex.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_duplex.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9bc853bf24f69354).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L41927)

  Retrieves the size of a sample in bytes for the given format.

  **Call shape [`ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L41927):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_sample(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59307)

  Source: [miniaudio.h:6162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6162) · [miniaudio.h:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29630daf3106a875).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L41917)

  Retrieves a friendly name for a format.

  **Call shape [`ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L41917):**

  ```lm2
  audio\miniaudio\ma_get_format_name(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59284)

  Source: [miniaudio.h:6152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6152) · [miniaudio.h:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e95fcbaa4f92c409).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43877)

  Interleaves a group of deinterleaved buffers.

  **Call shape [`ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43877):**

  ```lm2
  audio\miniaudio\ma_interleave_pcm_frames(input_format input_channels input_frameCount input_ppDeinterleavedPCMFrames input_pInterleavedPCMFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47291)

  Source: [miniaudio.h:5700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5700) · [miniaudio.h:5703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5703)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb4349b5ce3dd0eb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L43225)

  **Call shape [`ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L43225):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:44810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44810)

  Source: [miniaudio.h:9791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9791) · [miniaudio.h:44810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L44810)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1d40ef3cec8eb76a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L43169)

  **Call shape [`ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L43169):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:9793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9793)

  Source: [miniaudio.h:9793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9793)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8ac8404dc2ec5fa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44553)

  Offsets a pointer by the specified number of PCM frames.

  **Call shape [`ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44553):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:44805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44805)

  Source: [miniaudio.h:9787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9787) · [miniaudio.h:9790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9790)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9638d8363d26d36a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L46950)

  **Call shape [`ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L46950):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:9792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9792)

  Source: [miniaudio.h:9792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9792)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9f6fb63d7d848b17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L44467)

  **Call shape [`ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L44467):**

  ```lm2
  audio\miniaudio\ma_pcm_convert(input_pOut input_formatOut input_pIn input_formatIn input_sampleCount input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47163)

  Source: [miniaudio.h:5692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5692) · [miniaudio.h:47163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47163)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cd2c6afe83b7a5f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44206)

  **Call shape [`ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44206):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46942)

  Source: [miniaudio.h:5689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5689) · [miniaudio.h:46942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46942)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e999a32ced34a2f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44214)

  **Call shape [`ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44214):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47011)

  Source: [miniaudio.h:5690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5690) · [miniaudio.h:47011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47011)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25c4a812a1db2cf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44222)

  **Call shape [`ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44222):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47076)

  Source: [miniaudio.h:5691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5691) · [miniaudio.h:47076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_933872d5a7abe0a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44230)

  **Call shape [`ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44230):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46620)

  Source: [miniaudio.h:5688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5688) · [miniaudio.h:46620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46620)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a886a39ffe12fc1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44238)

  **Call shape [`ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44238):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45844)

  Source: [miniaudio.h:5679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5679) · [miniaudio.h:45844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45844)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a3d66da510f6a014).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44246)

  **Call shape [`ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44246):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45728)

  Source: [miniaudio.h:5677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5677) · [miniaudio.h:45728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45728)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d35864aa3545c915).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44254)

  **Call shape [`ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44254):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45780)

  Source: [miniaudio.h:5678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5678) · [miniaudio.h:45780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45780)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8549e05bd79c906a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44262)

  **Call shape [`ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44262):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45667)

  Source: [miniaudio.h:5676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5676) · [miniaudio.h:45667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45667)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e500b7b12b867423).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44270)

  **Call shape [`ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44270):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46166)

  Source: [miniaudio.h:5683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5683) · [miniaudio.h:46166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46166)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8565d975f8d3b7b6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44278)

  **Call shape [`ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44278):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46042)

  Source: [miniaudio.h:5681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5681) · [miniaudio.h:46042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46042)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a20b2e857ed6301).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44286)

  **Call shape [`ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44286):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46102)

  Source: [miniaudio.h:5682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5682) · [miniaudio.h:46102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fc4dd45a62a4b8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44294)

  **Call shape [`ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44294):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45972)

  Source: [miniaudio.h:5680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5680) · [miniaudio.h:45972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45972)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fb7dd4ef2ca19af7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44302)

  **Call shape [`ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44302):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46497)

  Source: [miniaudio.h:5687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5687) · [miniaudio.h:46497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46497)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00b4bd3b6f0f022d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44310)

  **Call shape [`ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44310):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46372)

  Source: [miniaudio.h:5685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5685) · [miniaudio.h:46372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46372)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_161eace448134bb4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44318)

  **Call shape [`ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44318):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46427)

  Source: [miniaudio.h:5686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5686) · [miniaudio.h:46427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46427)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_af2b7a23252abd33).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44326)

  **Call shape [`ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L44326):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:46302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-46302)

  Source: [miniaudio.h:5684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5684) · [miniaudio.h:46302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L46302)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa6b1ce3de3681c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44334)

  **Call shape [`ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L44334):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45515)

  Source: [miniaudio.h:5675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5675) · [miniaudio.h:45515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45515)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d720cff7fab4914).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44344)

  *********************************************************************************************************************************************************

  **Call shape [`ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L44344):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45347)

  Source: [miniaudio.h:5667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5667) · [miniaudio.h:5672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5672)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5f42fafeb9fdcd56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44352)

  **Call shape [`ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L44352):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45404)

  Source: [miniaudio.h:5673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5673) · [miniaudio.h:45404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45404)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d0b21a1aa66f3516).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44360)

  **Call shape [`ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L44360):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:45459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-45459)

  Source: [miniaudio.h:5674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5674) · [miniaudio.h:45459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L45459)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9d4254086306c2b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44537)

  Copies silent frames into the given buffer.

  **Call shape [`ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44537):**

  ```lm2
  audio\miniaudio\ma_silence_pcm_frames(input_p input_frameCount input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:44792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44792)

  Source: [miniaudio.h:9776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9776) · [miniaudio.h:9784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9784)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_04dd5e75af3c3e93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-channels"></a>
### Channels and channel maps

| Arguments | Meaning and use |
| --- | --- |
| `pConverter`, `pConfig` | Channel-converter state and settings. |
| `channels`, `channelsIn`, `channelsOut` | Input/output PCM channel counts. |
| `pChannelMap`, `pChannelMapIn`, `pChannelMapOut`, `channelMapCap`, `channelMapCapOut` | Arrays describing channel positions and their element capacities. |
| `pIn`, `pOut`, `pFramesIn`, `pFramesOut`, `frameCount` | Buffers and PCM-frame count; input and output frames have their respective channel counts. |
| `mixingMode` | Mixing rule when channel layouts differ. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43934)

  **Call shape [`ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43934):**

  ```lm2
  audio\miniaudio\ma_channel_converter_config_init(input_format input_channelsIn input_pChannelMapIn input_channelsOut input_pChannelMapOut input_mixingMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:54590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-54590)

  Source: [miniaudio.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5559) · [miniaudio.h:54590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L54590)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc2812b670d6f0f6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45006)

  **Call shape [`ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45006):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:55445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-55445)

  Source: [miniaudio.h:5582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5582) · [miniaudio.h:5557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5557)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_326141c75acdce34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45021)

  **Call shape [`ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45021):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56076)

  Source: [miniaudio.h:5587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5587) · [miniaudio.h:56076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L56076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34673c88dec3f746).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45029)

  **Call shape [`ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L45029):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56087)

  Source: [miniaudio.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5588) · [miniaudio.h:56087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L56087)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5f5e00030f802ab2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L44992)

  **Call shape [`ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L44992):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:55687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-55687)

  Source: [miniaudio.h:5584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5584) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_56abce5bb2587d6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44974)

  **Call shape [`ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44974):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:55466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-55466)

  Source: [miniaudio.h:5583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5583) · [miniaudio.h:5557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5557)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2887493a5bf4d5dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47249)

  **Call shape [`ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47249):**

  ```lm2
  audio\miniaudio\ma_channel_converter_process_pcm_frames(input_pConverter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:56047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-56047)

  Source: [miniaudio.h:5586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5586) · [miniaudio.h:56047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L56047)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0190f294b278d58).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47262)

  **Call shape [`ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47262):**

  ```lm2
  audio\miniaudio\ma_channel_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:55717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-55717)

  Source: [miniaudio.h:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5585) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_15552b2816fc2802).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L47288)

  Copies a channel map.

  **Call shape [`ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L47288):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy(input_pOut input_pIn input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58029)

  Source: [miniaudio.h:5737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5737) · [miniaudio.h:5742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5742)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_efa6d241bb2f6453).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L47304)

  Copies a channel map if one is specified, otherwise copies the default channel map.

  **Call shape [`ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L47304):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy_or_default(input_pOut input_channelMapCapOut input_pIn input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58036)

  Source: [miniaudio.h:5744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5744) · [miniaudio.h:5749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5749)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1bf02d754ff00fc6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L45064)

  Retrieves the channel position of the specified channel in the given channel map.

  **Call shape [`ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L45064):**

  ```lm2
  audio\miniaudio\ma_channel_map_get_channel(input_pChannelMap input_channelCount input_channelIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57279)

  Source: [miniaudio.h:5716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5716) · [miniaudio.h:5721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5721)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_edd011c5e0a69b0a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L47274)

  Initializes a blank channel map.

  **Call shape [`ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L47274):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_blank(input_pChannelMap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:57292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-57292)

  Source: [miniaudio.h:5723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5723) · [miniaudio.h:5728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5728)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5564ab36c4e0f70).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L43976)

  Helper for retrieving a standard channel map.

  **Call shape [`ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L43976):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_standard(input_standardChannelMap input_pChannelMap input_channelMapCap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58010)

  Source: [miniaudio.h:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5730) · [miniaudio.h:5735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5735)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dca82a74f9b4fc9c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L45042)

  Helper for determining if a channel map is blank (all channels set to MA_CHANNEL_NONE).

  **Call shape [`ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L45042):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_blank(input_pChannelMap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58086)

  Source: [miniaudio.h:5775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5775) · [miniaudio.h:5780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5780)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_305929552a68ebdb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L45096)

  Helper for comparing two channel maps for equality.

  **Call shape [`ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L45096):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_equal(input_pChannelMapA input_pChannelMapB input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58069)

  Source: [miniaudio.h:5766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5766) · [miniaudio.h:5773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5773)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5ffd0e9ea594999).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L45049)

  Determines whether or not a channel map is valid.

  **Call shape [`ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L45049):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_valid(input_pChannelMap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58049)

  Source: [miniaudio.h:5752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5752) · [miniaudio.h:5764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ce852d3ca5f802ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L45081)

  Generates a string representing the given channel map.

  **Call shape [`ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L45081):**

  ```lm2
  audio\miniaudio\ma_channel_map_to_string(input_pChannelMap input_channels input_pBufferOut input_bufferCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58131)

  Source: [miniaudio.h:5797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5797) · [miniaudio.h:5804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_114c27d6adf6aa75).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-ring"></a>
### Ring buffers

| Arguments | Meaning and use |
| --- | --- |
| `pRB` | Ring-buffer state with separate read and write positions. |
| `bufferSizeInFrames`, `sizeInFrames`, `subbufferSizeInFrames`, `subbufferStrideInFrames`, `offsetInFrames` | Sizes, offsets and subbuffer stride are measured in PCM frames. |
| `ppBufferOut`, `pSizeInFrames` | `acquire` takes the requested size and returns an available contiguous region and its actual size. |
| `pBuffer` | For `commit`, pass the region returned by `acquire`; the supplied count advances the read or write position. |
| `subbufferCount`, `subbufferIndex` | Number of subbuffers and index of the desired subbuffer. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Preallocated storage or callbacks used to allocate it. |
| `format`, `channels`, `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L49896)

  **Call shape [`ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L49896):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_read(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58914)

  Source: [miniaudio.h:6074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6074) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_098f61642b54c374).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L49904)

  **Call shape [`ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L49904):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_write(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58943)

  Source: [miniaudio.h:6076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6076) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f1d4d8552f35585).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L54303)

  **Call shape [`ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L54303):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_read(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58999)

  Source: [miniaudio.h:6081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6081) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea16f71192d78354).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L54309)

  **Call shape [`ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L54309):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_write(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59008)

  Source: [miniaudio.h:6082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6082) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_63b50e0dd42fc101).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L49847)

  **Call shape [`ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L49847):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_read(input_pRB input_sizeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58934)

  Source: [miniaudio.h:6075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6075) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86ac906066ee0dd4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L49854)

  **Call shape [`ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L49854):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_write(input_pRB input_sizeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58963)

  Source: [miniaudio.h:6077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6077) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8ad1a4940b240302).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L53056)

  **Call shape [`ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L53056):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_channels(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59062)

  Source: [miniaudio.h:6088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6088) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ad21ced9f9935d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L53046)

  **Call shape [`ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L53046):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_format(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59053)

  Source: [miniaudio.h:6087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6087) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49a9a5de852f8553).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L53062)

  **Call shape [`ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L53062):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_sample_rate(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59071)

  Source: [miniaudio.h:6089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6089) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a45ba938780a4e12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L49866)

  **Call shape [`ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L49866):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59035)

  Source: [miniaudio.h:6085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6085) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_478970b80cb586fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L49881)

  **Call shape [`ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L49881):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59044)

  Source: [miniaudio.h:6086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6086) · [miniaudio.h:59044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L59044)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_18e07f8b696dcae7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L54315)

  **Call shape [`ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L54315):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_size(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59017)

  Source: [miniaudio.h:6083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6083) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9927186683cdf563).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L54321)

  **Call shape [`ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L54321):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_stride(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59026)

  Source: [miniaudio.h:6084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6084) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e09ce6812136d1f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43859)

  **Call shape [`ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43859):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init(input_format input_channels input_bufferSizeInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58890)

  Source: [miniaudio.h:6071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6071) · [miniaudio.h:58890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L58890)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_33a4e9ea92cc5e32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43794)

  **Call shape [`ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43794):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init_ex(input_format input_channels input_subbufferSizeInFrames input_subbufferCount input_subbufferStrideInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58850)

  Source: [miniaudio.h:6070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6070) · [miniaudio.h:58850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L58850)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_26fe79bb2b8cdbe1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L54293)

  Return value is in frames.

  **Call shape [`ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L54293):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_pointer_distance(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58990)

  Source: [miniaudio.h:6080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6080) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8209251af42d9d8c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L54330)

  **Call shape [`ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L54330):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_reset(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58905)

  Source: [miniaudio.h:6073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6073) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_76b0aedfae49951c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L49817)

  **Call shape [`ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L49817):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_read(input_pRB input_offsetInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58972)

  Source: [miniaudio.h:6078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6078) · [miniaudio.h:58972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L58972)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0076d2076e6175bb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L49824)

  **Call shape [`ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L49824):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_write(input_pRB input_offsetInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58981)

  Source: [miniaudio.h:6079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6079) · [miniaudio.h:58981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L58981)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2da58dce52a4c178).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49835)

  **Call shape [`ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49835):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_set_sample_rate(input_pRB input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:59080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59080)

  Source: [miniaudio.h:6090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6090) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cdf6d4eccb74b81d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54336)

  **Call shape [`ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54336):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_uninit(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58895)

  Source: [miniaudio.h:6072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6072) · [miniaudio.h:6068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f8b11772d67c583).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
