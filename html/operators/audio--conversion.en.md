# Sample formats and channels

Sample formats and channels — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Format conversion changes sample representation; channel conversion changes channel count or order. A general data converter combines these steps with resampling and reports the numbers of input and output frames processed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37149) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L51449) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L51731)

  Convert some audio data of one format to another format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L51731):**

  ```lm2
  audio\sdl\ConvertAudioSamples(input_src_spec input_src_data input_src_len input_dst_spec input_dst_data input_dst_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_audio.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2316) · [SDL_audio.h:2344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cb12c8871cecc3c).

- [`audio\GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L51531)

  Get the human readable name of an audio format.

  **Result:** the human readable name of the specified audio format or
  "SDL_AUDIO_UNKNOWN" if the format isn't recognized.

  **Call shape [`SDL_GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L51531):**

  ```lm2
  audio\sdl\GetAudioFormatName(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_audio.h:2346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2346) · [SDL_audio.h:2357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2357)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86a51f523f2d286f).

- [`audio\GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L51542)

  Get the appropriate memset value for silencing an audio format.

  **Result:** a byte value that can be passed to memset.

  **Call shape [`SDL_GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L51542):**

  ```lm2
  audio\sdl\GetSilenceValueForFormat(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_audio.h:2359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2359) · [SDL_audio.h:2373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2373)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b7be9bd8d64f605).

- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L41874)

  High-level helper for doing a full format conversion in one go. Returns the number of output frames. Call this with pOut set to NULL to determine the required size of the output buffer. frameCountOut should be set to the capacity of pOut. If pOut is NULL, frameCountOut is ignored.

  **Call shape [`ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L41874):**

  ```lm2
  audio\miniaudio\ma_convert_frames(input_pOut input_frameCountOut input_formatOut input_channelsOut input_sampleRateOut input_pIn input_frameCountIn input_formatIn input_channelsIn input_sampleRateIn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5818) · [miniaudio.h:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5827)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e6f1206e72fb813).

- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L41811)

  **Call shape [`ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L41811):**

  ```lm2
  audio\miniaudio\ma_convert_frames_ex(input_pOut input_frameCountOut input_pIn input_frameCountIn input_pConfig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5828)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2461eaba8175d5db).

- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L41774)

  **Call shape [`ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L41774):**

  ```lm2
  audio\miniaudio\ma_convert_pcm_frames_format(input_pOut input_formatOut input_pIn input_formatIn input_frameCount input_channels input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5693)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_66b2a2671c7008d3).

- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40664)

  **Call shape [`ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40664):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init(input_formatIn input_formatOut input_channelsIn input_channelsOut input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_126e7a85ec00ee8d).

- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47180)

  **Call shape [`ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47180):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [miniaudio.h:5614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5614)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_22240a743103803e).

- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38924)

  **Call shape [`ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38924):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_expected_output_frame_count(input_pConverter input_inputFrameCount input_pOutputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5661)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_391cd3982ecf5b43).

- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38970)

  **Call shape [`ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38970):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5651)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7e5e80db8fafa0ef).

- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38951)

  **Call shape [`ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38951):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5662)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7b229c35ba1a0e9a).

- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37217)

  **Call shape [`ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37217):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_latency(input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5658)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5ff357022ae1027).

- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38958)

  **Call shape [`ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38958):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5663)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6e9b2d375109494).

- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37222)

  **Call shape [`ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37222):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_latency(input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5659)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_624b784615bcccef).

- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38937)

  **Call shape [`ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38937):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_required_input_frame_count(input_pConverter input_outputFrameCount input_pInputFrameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5660)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dbdfafca42c1705a).

- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38984)

  **Call shape [`ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38984):**

  ```lm2
  audio\miniaudio\ma_data_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5653)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b2614997da3a33f3).

- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38998)

  **Call shape [`ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38998):**

  ```lm2
  audio\miniaudio\ma_data_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5652)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_616003e9f91f8d0a).

- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42338)

  **Call shape [`ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42338):**

  ```lm2
  audio\miniaudio\ma_data_converter_process_pcm_frames(input_pConverter input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cade5e71f4e6d5dd).

- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L47390)

  **Call shape [`ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L47390):**

  ```lm2
  audio\miniaudio\ma_data_converter_reset(input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5664)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_073638e002e969f5).

- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L42352)

  **Call shape [`ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L42352):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate(input_pConverter input_sampleRateIn input_sampleRateOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5656)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_71e067d40fedecd5).

- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L42364)

  **Call shape [`ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L42364):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate_ratio(input_pConverter input_ratioInOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5657)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b8f4b59d5195812).

- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42320)

  **Call shape [`ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42320):**

  ```lm2
  audio\miniaudio\ma_data_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5654)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cc6fb9c99f70f7a).

- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41184)

  Deinterleaves an interleaved buffer.

  **Call shape [`ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41184):**

  ```lm2
  audio\miniaudio\ma_deinterleave_pcm_frames(input_format input_channels input_frameCount input_pInterleavedPCMFrames input_ppDeinterleavedPCMFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5695) · [miniaudio.h:5698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5698)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_394b040aa097b11b).

- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L40687)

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

  **Call shape [`ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L40687):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_frame(input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6171) · [simple_duplex.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_duplex.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9bc853bf24f69354).

- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L38236)

  Retrieves the size of a sample in bytes for the given format.

  **Call shape [`ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L38236):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_sample(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6162) · [miniaudio.h:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29630daf3106a875).

- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L38226)

  Retrieves a friendly name for a format.

  **Call shape [`ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L38226):**

  ```lm2
  audio\miniaudio\ma_get_format_name(input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6152) · [miniaudio.h:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e95fcbaa4f92c409).

- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41148)

  Interleaves a group of deinterleaved buffers.

  **Call shape [`ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41148):**

  ```lm2
  audio\miniaudio\ma_interleave_pcm_frames(input_format input_channels input_frameCount input_ppDeinterleavedPCMFrames input_pInterleavedPCMFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5700) · [miniaudio.h:5703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5703)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb4349b5ce3dd0eb).

- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L40530)

  **Call shape [`ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L40530):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9791)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1d40ef3cec8eb76a).

- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L38453)

  **Call shape [`ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L38453):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9793)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8ac8404dc2ec5fa).

- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L41843)

  Offsets a pointer by the specified number of PCM frames.

  **Call shape [`ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L41843):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9787) · [miniaudio.h:9790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9790)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9638d8363d26d36a).

- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L47036)

  **Call shape [`ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L47036):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9792)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9f6fb63d7d848b17).

- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L41793)

  **Call shape [`ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L41793):**

  ```lm2
  audio\miniaudio\ma_pcm_convert(input_pOut input_formatOut input_pIn input_formatIn input_sampleCount input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5692)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cd2c6afe83b7a5f0).

- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41496)

  **Call shape [`ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41496):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5689)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e999a32ced34a2f).

- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41504)

  **Call shape [`ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41504):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5690)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25c4a812a1db2cf5).

- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41512)

  **Call shape [`ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41512):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5691)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_933872d5a7abe0a9).

- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41520)

  **Call shape [`ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41520):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5688)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a886a39ffe12fc1).

- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41528)

  **Call shape [`ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41528):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a3d66da510f6a014).

- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41536)

  **Call shape [`ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41536):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5677)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d35864aa3545c915).

- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41544)

  **Call shape [`ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41544):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5678)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8549e05bd79c906a).

- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41552)

  **Call shape [`ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41552):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5676)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e500b7b12b867423).

- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41560)

  **Call shape [`ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41560):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5683)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8565d975f8d3b7b6).

- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41568)

  **Call shape [`ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41568):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5681)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a20b2e857ed6301).

- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41576)

  **Call shape [`ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41576):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5682)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fc4dd45a62a4b8b).

- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41584)

  **Call shape [`ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41584):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fb7dd4ef2ca19af7).

- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41592)

  **Call shape [`ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41592):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5687)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00b4bd3b6f0f022d).

- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41600)

  **Call shape [`ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41600):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5685)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_161eace448134bb4).

- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41608)

  **Call shape [`ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41608):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5686)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_af2b7a23252abd33).

- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41616)

  **Call shape [`ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41616):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5684)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa6b1ce3de3681c4).

- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41624)

  **Call shape [`ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41624):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5675)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d720cff7fab4914).

- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41634)

  *********************************************************************************************************************************************************

  **Call shape [`ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41634):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5667) · [miniaudio.h:5672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5672)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5f42fafeb9fdcd56).

- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41642)

  **Call shape [`ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41642):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5673)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d0b21a1aa66f3516).

- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41650)

  **Call shape [`ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41650):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5674)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9d4254086306c2b7).

- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41827)

  Copies silent frames into the given buffer.

  **Call shape [`ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41827):**

  ```lm2
  audio\miniaudio\ma_silence_pcm_frames(input_p input_frameCount input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:9776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9776) · [miniaudio.h:9784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9784)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_04dd5e75af3c3e93).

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

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40718)

  **Call shape [`ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40718):**

  ```lm2
  audio\miniaudio\ma_channel_converter_config_init(input_format input_channelsIn input_pChannelMapIn input_channelsOut input_pChannelMapOut input_mixingMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5559)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc2812b670d6f0f6).

- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38882)

  **Call shape [`ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38882):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5582)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_326141c75acdce34).

- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38863)

  **Call shape [`ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38863):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5587)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34673c88dec3f746).

- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38870)

  **Call shape [`ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38870):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5f5e00030f802ab2).

- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38910)

  **Call shape [`ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38910):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5584)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_56abce5bb2587d6e).

- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38896)

  **Call shape [`ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38896):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5583)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2887493a5bf4d5dc).

- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42227)

  **Call shape [`ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42227):**

  ```lm2
  audio\miniaudio\ma_channel_converter_process_pcm_frames(input_pConverter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5586)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0190f294b278d58).

- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42211)

  **Call shape [`ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42211):**

  ```lm2
  audio\miniaudio\ma_channel_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5585)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_15552b2816fc2802).

- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L42188)

  Copies a channel map.

  **Call shape [`ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L42188):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy(input_pOut input_pIn input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5737) · [miniaudio.h:5742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5742)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_efa6d241bb2f6453).

- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L42243)

  Copies a channel map if one is specified, otherwise copies the default channel map.

  **Call shape [`ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L42243):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy_or_default(input_pOut input_channelMapCapOut input_pIn input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5744) · [miniaudio.h:5749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5749)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1bf02d754ff00fc6).

- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L38832)

  Retrieves the channel position of the specified channel in the given channel map.

  **Call shape [`ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L38832):**

  ```lm2
  audio\miniaudio\ma_channel_map_get_channel(input_pChannelMap input_channelCount input_channelIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5716) · [miniaudio.h:5721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5721)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_edd011c5e0a69b0a).

- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L42200)

  Initializes a blank channel map.

  **Call shape [`ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L42200):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_blank(input_pChannelMap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5723) · [miniaudio.h:5728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5728)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5564ab36c4e0f70).

- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L41250)

  Helper for retrieving a standard channel map.

  **Call shape [`ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L41250):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_standard(input_standardChannelMap input_pChannelMap input_channelMapCap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5730) · [miniaudio.h:5735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5735)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dca82a74f9b4fc9c).

- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L38810)

  Helper for determining if a channel map is blank (all channels set to MA_CHANNEL_NONE).

  **Call shape [`ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L38810):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_blank(input_pChannelMap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5775) · [miniaudio.h:5780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5780)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_305929552a68ebdb).

- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L38797)

  Helper for comparing two channel maps for equality.

  **Call shape [`ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L38797):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_equal(input_pChannelMapA input_pChannelMapB input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5766) · [miniaudio.h:5773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5773)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5ffd0e9ea594999).

- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L38817)

  Determines whether or not a channel map is valid.

  **Call shape [`ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L38817):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_valid(input_pChannelMap input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5752) · [miniaudio.h:5764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ce852d3ca5f802ad).

- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L38849)

  Generates a string representing the given channel map.

  **Call shape [`ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L38849):**

  ```lm2
  audio\miniaudio\ma_channel_map_to_string(input_pChannelMap input_channels input_pBufferOut input_bufferCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5797) · [miniaudio.h:5804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_114c27d6adf6aa75).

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

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L44639)

  **Call shape [`ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L44639):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_read(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6074)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_098f61642b54c374).

- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L44646)

  **Call shape [`ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L44646):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_write(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f1d4d8552f35585).

- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L47850)

  **Call shape [`ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L47850):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_read(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea16f71192d78354).

- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L47855)

  **Call shape [`ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L47855):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_write(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6082)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_63b50e0dd42fc101).

- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L44594)

  **Call shape [`ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L44594):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_read(input_pRB input_sizeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6075)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86ac906066ee0dd4).

- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L44600)

  **Call shape [`ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L44600):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_write(input_pRB input_sizeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8ad1a4940b240302).

- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37587)

  **Call shape [`ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37587):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_channels(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ad21ced9f9935d6).

- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L37578)

  **Call shape [`ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L37578):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_format(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6087)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49a9a5de852f8553).

- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37592)

  **Call shape [`ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37592):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_sample_rate(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6089)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a45ba938780a4e12).

- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L44611)

  **Call shape [`ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L44611):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6085)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_478970b80cb586fe).

- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44625)

  **Call shape [`ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44625):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_18e07f8b696dcae7).

- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L47860)

  **Call shape [`ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L47860):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_size(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6083)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9927186683cdf563).

- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L47865)

  **Call shape [`ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L47865):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_stride(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6084)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e09ce6812136d1f).

- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L41130)

  **Call shape [`ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L41130):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init(input_format input_channels input_bufferSizeInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_33a4e9ea92cc5e32).

- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L40861)

  **Call shape [`ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L40861):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init_ex(input_format input_channels input_subbufferSizeInFrames input_subbufferCount input_subbufferStrideInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_26fe79bb2b8cdbe1).

- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L47841)

  Return value is in frames.

  **Call shape [`ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L47841):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_pointer_distance(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6080) · [miniaudio.h:6080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6080)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8209251af42d9d8c).

- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L47873)

  **Call shape [`ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L47873):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_reset(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6073)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_76b0aedfae49951c).

- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L44567)

  **Call shape [`ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L44567):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_read(input_pRB input_offsetInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6078)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0076d2076e6175bb).

- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L44573)

  **Call shape [`ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L44573):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_write(input_pRB input_offsetInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6079)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2da58dce52a4c178).

- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L44583)

  **Call shape [`ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L44583):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_set_sample_rate(input_pRB input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6090)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cdf6d4eccb74b81d).

- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47878)

  **Call shape [`ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47878):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_uninit(input_pRB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:6072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6072)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f8b11772d67c583).

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
