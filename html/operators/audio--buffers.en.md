# Buffers and data sources

Buffers and data sources — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A data source exposes PCM through a common read and seek interface. An audio buffer stores prepared frames, a ring buffer connects producer and consumer, and a resource manager manages loaded and streaming sources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L918) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-buffers"></a>
## Buffers and data sources


<a id="family-audio-buffer"></a>
### PCM buffers

| Arguments | Meaning and use |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef`, `pPagedAudioBuffer` | PCM-buffer state, reference to an external buffer, or a sequence of pages. |
| `pData`, `pInitialData`, `format`, `channels` | Initial PCM data, sample format and channel count. |
| `frameCount`, `sizeInFrames`, `pageSizeInFrames`, `frameIndex` | Counts and positions are in PCM frames, including all channels. |
| `ppFramesOut`, `pFrameCount`, `pFramesOut`, `pCursor`, `pLength`, `pAvailableFrames` | `map` returns a buffer region and its available length; position/length properties are also in PCM frames. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49938)

  Returns MA_AT_END if no more pages available.

  **Call shape [`ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49938):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_read_pcm_frames(input_pPagedAudioBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:60977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60977) · [LMX adapter: audio.lm2:49923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49923)

  Source: [miniaudio.h:6017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6017) · [LMX adapter: audio.lm2:49923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49923) · [miniaudio.h:60977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60977) · [LMX adapter: audio.lm2:49923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49923)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e174c0ceb881c8ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L44534)

  Always copies the data. Doesn't make sense to use this otherwise. Use ma_audio_buffer_uninit_and_free() to uninit.

  **Call shape [`ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L44534):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_alloc_and_init(input_pConfig input_ppAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60570) · [LMX adapter: audio.lm2:44523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44523)

  Source: [miniaudio.h:5947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5947) · [LMX adapter: audio.lm2:44523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44523) · [miniaudio.h:60570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60570) · [LMX adapter: audio.lm2:44523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44523)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6888888d346f1c09).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52898)

  **Call shape [`ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52898):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_at_end(input_pAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60673) · [LMX adapter: audio.lm2:52892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52892)

  Source: [miniaudio.h:5954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5954) · [LMX adapter: audio.lm2:52892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52892) · [miniaudio.h:60673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60673) · [LMX adapter: audio.lm2:52892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52892)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a6155d2f4b49b502).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43692)

  **Call shape [`ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43692):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_config_init(input_format input_channels input_sizeInFrames input_pData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:60470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60470) · [LMX adapter: audio.lm2:43678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43678)

  Source: [miniaudio.h:5935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5935) · [LMX adapter: audio.lm2:43678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43678) · [miniaudio.h:60470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60470) · [LMX adapter: audio.lm2:43678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43678)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab3abfe48b476b12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44547)

  **Call shape [`ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44547):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_available_frames(input_pAudioBuffer input_pAvailableFrames)
  ```

  **Implementation in header:** [miniaudio.h:60700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60700) · [LMX adapter: audio.lm2:44539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44539)

  Source: [miniaudio.h:5957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5957) · [LMX adapter: audio.lm2:44539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44539) · [miniaudio.h:60700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60700) · [LMX adapter: audio.lm2:44539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44539)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_edf950815d6cb7f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44559)

  **Call shape [`ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44559):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_cursor_in_pcm_frames(input_pAudioBuffer input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:60682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60682) · [LMX adapter: audio.lm2:44551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44551)

  Source: [miniaudio.h:5955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5955) · [LMX adapter: audio.lm2:44551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44551) · [miniaudio.h:60682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60682) · [LMX adapter: audio.lm2:44551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_99b57655e3891dd6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44571)

  **Call shape [`ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44571):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_length_in_pcm_frames(input_pAudioBuffer input_pLength)
  ```

  <a id="worked-capi_b126f52c94bace0f"></a>
  **LMX example · `ma_audio_buffer_get_length_in_pcm_frames`**

  The stereo buffer holds 960 samples. Each frame contains one sample from each channel.

  ```lm2
  BufferFrames:
      const: @audio\miniaudio\ma_audio_buffer: sound
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_audio_buffer_get_length_in_pcm_frames(sound frames)
  ```

  On status 0 the length field contains 480 frames.

  **Implementation in header:** [miniaudio.h:60691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60691) · [LMX adapter: audio.lm2:44563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44563)

  Source: [miniaudio.h:5956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5956) · [LMX adapter: audio.lm2:44563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44563) · [miniaudio.h:60691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60691) · [LMX adapter: audio.lm2:44563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44563)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b126f52c94bace0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L44510)

  **Call shape [`ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L44510):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_init(input_pConfig input_pAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60560) · [LMX adapter: audio.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44501)

  Source: [miniaudio.h:5945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5945) · [LMX adapter: audio.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44501) · [miniaudio.h:60560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60560) · [LMX adapter: audio.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44501)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31690e9cc7cb1311).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L44518)

  **Call shape [`ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L44518):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_init_copy(input_pConfig input_pAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60565) · [LMX adapter: audio.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44501)

  Source: [miniaudio.h:5946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5946) · [LMX adapter: audio.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44501) · [miniaudio.h:60565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60565) · [LMX adapter: audio.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44501)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4eb5add87f0087e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L47115)

  **Call shape [`ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L47115):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_map(input_pAudioBuffer input_ppFramesOut input_pFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:60647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60647) · [LMX adapter: audio.lm2:47104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47104)

  Source: [miniaudio.h:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5952) · [LMX adapter: audio.lm2:47104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47104) · [miniaudio.h:60647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60647) · [LMX adapter: audio.lm2:47104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47104)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b3ac6f495583f9c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52909)

  **Call shape [`ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52909):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_at_end(input_pAudioBufferRef)
  ```

  **Implementation in header:** [miniaudio.h:60403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60403) · [LMX adapter: audio.lm2:52903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52903)

  Source: [miniaudio.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5918) · [LMX adapter: audio.lm2:52903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52903) · [miniaudio.h:60403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60403) · [LMX adapter: audio.lm2:52903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52903)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d49301f8e96c201).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44584)

  **Call shape [`ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44584):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_available_frames(input_pAudioBufferRef input_pAvailableFrames)
  ```

  **Implementation in header:** [miniaudio.h:60446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60446) · [LMX adapter: audio.lm2:44576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44576)

  Source: [miniaudio.h:5921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5921) · [LMX adapter: audio.lm2:44576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44576) · [miniaudio.h:60446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60446) · [LMX adapter: audio.lm2:44576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44576)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_40ed8b84bc60f4e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44596)

  **Call shape [`ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44596):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_cursor_in_pcm_frames(input_pAudioBufferRef input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:60412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60412) · [LMX adapter: audio.lm2:44588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44588)

  Source: [miniaudio.h:5919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5919) · [LMX adapter: audio.lm2:44588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44588) · [miniaudio.h:60412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60412) · [LMX adapter: audio.lm2:44588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37e0ae4e7406de3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44608)

  **Call shape [`ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44608):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_length_in_pcm_frames(input_pAudioBufferRef input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:60429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60429) · [LMX adapter: audio.lm2:44600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44600)

  Source: [miniaudio.h:5920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5920) · [LMX adapter: audio.lm2:44600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44600) · [miniaudio.h:60429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60429) · [LMX adapter: audio.lm2:44600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44600)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_183c114d6e77d1bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L43267)

  **Call shape [`ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L43267):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_init(input_format input_channels input_pData input_sizeInFrames input_pAudioBufferRef)
  ```

  **Implementation in header:** [miniaudio.h:60243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60243) · [LMX adapter: audio.lm2:43253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43253)

  Source: [miniaudio.h:5911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5911) · [LMX adapter: audio.lm2:43253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43253) · [miniaudio.h:60243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60243) · [LMX adapter: audio.lm2:43253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43253)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcde4e4616583748).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

  <a id="scenario-more_systems_audio_buffer_loop"></a>
  **Read an audio buffer with looping**

  Create a view over four mono PCM samples without copying them. The view tracks the read position while the application owns the original data.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_miniaudio.lm2"

  MoreSystemsAudioBufferLoop:
      return: int
      run:
          []short: samples := [10 20 30 40]
          [6]short: output
          audio\miniaudio\ma_audio_buffer_ref: buffer
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_init(MiniaudioNative\ma_format_s16() 1 @samples[0] 4 @buffer) = MiniaudioNative\MA_SUCCESS())
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(@buffer @output[0] 6 MiniaudioNative\MA_TRUE()) = 6)
          int: i := 0
          while: i < 6
              Standard\assert(output[i] = samples[i % 4])
              i += 1
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(@buffer 3) = MiniaudioNative\MA_SUCCESS())
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(@buffer @output[0] 2 MiniaudioNative\MA_FALSE()) = 1 && output[0] = 40)
          audio\miniaudio\ma_audio_buffer_ref_uninit(@buffer)
          Standard\puts("looped PCM = 10, 20, 30, 40, 10, 20")
          return: 0
  ```

  Reading six frames with looping returns 10, 20, 30, 40, 10, 20. Seeking to the fourth frame and reading without looping returns only the one remaining frame.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_audio_buffer_loop.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_audio_buffer_loop.lm3&lang=en&ref=main#line-1)

- [`audio\ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L47131)

  **Call shape [`ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L47131):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_map(input_pAudioBufferRef input_ppFramesOut input_pFrameCount)
  ```

  **Implementation in header:** [miniaudio.h:60352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60352) · [LMX adapter: audio.lm2:47120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47120)

  Source: [miniaudio.h:5916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5916) · [LMX adapter: audio.lm2:47120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47120) · [miniaudio.h:60352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60352) · [LMX adapter: audio.lm2:47120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe4542228142a115).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47080)

  **Call shape [`ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47080):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(input_pAudioBufferRef input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:60337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60337) · [LMX adapter: audio.lm2:47072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47072)

  Source: [miniaudio.h:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5915) · [LMX adapter: audio.lm2:47072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47072) · [miniaudio.h:60337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60337) · [LMX adapter: audio.lm2:47072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47072)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b120547913871bf7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L47054)

  **Call shape [`ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L47054):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_set_data(input_pAudioBufferRef input_pData input_sizeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:60281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60281) · [LMX adapter: audio.lm2:47044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47044)

  Source: [miniaudio.h:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5913) · [LMX adapter: audio.lm2:47044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47044) · [miniaudio.h:60281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60281) · [LMX adapter: audio.lm2:47044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47044)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_63bae7c6b1fbf8c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54081)

  **Call shape [`ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54081):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_uninit(input_pAudioBufferRef)
  ```

  **Implementation in header:** [miniaudio.h:60272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60272) · [LMX adapter: audio.lm2:54076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54076)

  Source: [miniaudio.h:5912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5912) · [LMX adapter: audio.lm2:54076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54076) · [miniaudio.h:60272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60272) · [LMX adapter: audio.lm2:54076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a725d87e0b80cab1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L47068)

  Returns MA_AT_END if the end has been reached. This should be considered successful.

  **Call shape [`ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L47068):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_unmap(input_pAudioBufferRef input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:60381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60381) · [LMX adapter: audio.lm2:47059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47059)

  Source: [miniaudio.h:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5917) · [LMX adapter: audio.lm2:47059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47059) · [miniaudio.h:60381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60381) · [LMX adapter: audio.lm2:47059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47059)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e4a455af36e04ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47020)

  **Call shape [`ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47020):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_seek_to_pcm_frame(input_pAudioBuffer input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:60638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60638) · [LMX adapter: audio.lm2:47012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47012)

  Source: [miniaudio.h:5951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5951) · [LMX adapter: audio.lm2:47012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47012) · [miniaudio.h:60638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60638) · [LMX adapter: audio.lm2:47012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47012)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ef1cc9e27f4c2d21).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54065)

  **Call shape [`ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54065):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_uninit(input_pAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60619) · [LMX adapter: audio.lm2:54060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54060)

  Source: [miniaudio.h:5948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5948) · [LMX adapter: audio.lm2:54060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54060) · [miniaudio.h:60619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60619) · [LMX adapter: audio.lm2:54060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54060)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_90c702ea82337f4a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L54071)

  **Call shape [`ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L54071):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_uninit_and_free(input_pAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60624) · [LMX adapter: audio.lm2:54060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54060)

  Source: [miniaudio.h:5949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5949) · [LMX adapter: audio.lm2:54060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54060) · [miniaudio.h:60624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60624) · [LMX adapter: audio.lm2:54060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54060)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_103913f1b2bfa450).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L47008)

  Returns MA_AT_END if the end has been reached. This should be considered successful.

  **Call shape [`ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L47008):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_unmap(input_pAudioBuffer input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:60664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60664) · [LMX adapter: audio.lm2:46999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46999)

  Source: [miniaudio.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5953) · [LMX adapter: audio.lm2:46999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46999) · [miniaudio.h:60664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60664) · [LMX adapter: audio.lm2:46999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46999)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d8aeb2414cfa73c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L54595)

  **Call shape [`ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L54595):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_config_init(input_pData)
  ```

  **Implementation in header:** [miniaudio.h:60878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60878) · [LMX adapter: audio.lm2:54589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54589)

  Source: [miniaudio.h:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6003) · [LMX adapter: audio.lm2:54589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54589) · [miniaudio.h:60878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60878) · [LMX adapter: audio.lm2:54589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54589)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a6db5cf77635f7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49826)

  **Call shape [`ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49826):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_allocate_and_append_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:60864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60864) · [LMX adapter: audio.lm2:49812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49812)

  Source: [miniaudio.h:5995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5995) · [LMX adapter: audio.lm2:49812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49812) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49812)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b5d120344fe6d9b7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L49848)

  **Call shape [`ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L49848):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_allocate_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks input_ppPage)
  ```

  **Implementation in header:** [miniaudio.h:60792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60792) · [LMX adapter: audio.lm2:49831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49831)

  Source: [miniaudio.h:5992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5992) · [LMX adapter: audio.lm2:49831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49831) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49831)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_01f3e39be7b5c623).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49875)

  **Call shape [`ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49875):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_append_page(input_pData input_pPage)
  ```

  **Implementation in header:** [miniaudio.h:60841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60841) · [LMX adapter: audio.lm2:49866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49866)

  Source: [miniaudio.h:5994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5994) · [LMX adapter: audio.lm2:49866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49866) · [miniaudio.h:60841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60841) · [LMX adapter: audio.lm2:49866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49866)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cd8fcc8907ed48de).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L49892)

  **Call shape [`ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L49892):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_free_page(input_pData input_pPage input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:60829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60829) · [LMX adapter: audio.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49880)

  Source: [miniaudio.h:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5993) · [LMX adapter: audio.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49880) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49880)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e48ed26a2376a7e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L54605)

  **Call shape [`ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L54605):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_head(input_pData)
  ```

  **Implementation in header:** [miniaudio.h:60752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60752) · [LMX adapter: audio.lm2:54599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54599)

  Source: [miniaudio.h:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5989) · [LMX adapter: audio.lm2:54599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54599) · [miniaudio.h:60752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60752) · [LMX adapter: audio.lm2:54599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54599)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7cb1934445faaf9d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49905)

  **Call shape [`ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49905):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_length_in_pcm_frames(input_pData input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:60770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60770) · [LMX adapter: audio.lm2:49897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49897)

  Source: [miniaudio.h:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5991) · [LMX adapter: audio.lm2:49897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49897) · [miniaudio.h:60770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60770) · [LMX adapter: audio.lm2:49897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49897)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fcf686b6782a4021).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L54611)

  **Call shape [`ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L54611):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_tail(input_pData)
  ```

  **Implementation in header:** [miniaudio.h:60761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60761) · [LMX adapter: audio.lm2:54599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54599)

  Source: [miniaudio.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5990) · [LMX adapter: audio.lm2:54599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54599) · [miniaudio.h:60761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60761) · [LMX adapter: audio.lm2:54599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54599)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe71806d4b045c62).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L43747)

  **Call shape [`ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L43747):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_init(input_format input_channels input_pData)
  ```

  **Implementation in header:** [miniaudio.h:60719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60719) · [LMX adapter: audio.lm2:43737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43737)

  Source: [miniaudio.h:5987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5987) · [LMX adapter: audio.lm2:43737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43737) · [miniaudio.h:60719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60719) · [LMX adapter: audio.lm2:43737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43737)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e968363b050ab981).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49861)

  **Call shape [`ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49861):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_uninit(input_pData input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:60734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60734) · [LMX adapter: audio.lm2:49853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49853)

  Source: [miniaudio.h:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5988) · [LMX adapter: audio.lm2:49853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49853) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49853)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_393be112c30d0356).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49951)

  **Call shape [`ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49951):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_get_cursor_in_pcm_frames(input_pPagedAudioBuffer input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:61079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61079) · [LMX adapter: audio.lm2:49943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49943)

  Source: [miniaudio.h:6019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6019) · [LMX adapter: audio.lm2:49943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49943) · [miniaudio.h:61079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61079) · [LMX adapter: audio.lm2:49943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49943)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1d9f78868dd9634e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49963)

  **Call shape [`ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49963):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_get_length_in_pcm_frames(input_pPagedAudioBuffer input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:61096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61096) · [LMX adapter: audio.lm2:49955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49955)

  Source: [miniaudio.h:6020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6020) · [LMX adapter: audio.lm2:49955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49955) · [miniaudio.h:61096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61096) · [LMX adapter: audio.lm2:49955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49955)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d726586a18f7c83c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L46303)

  **Call shape [`ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L46303):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_init(input_pConfig input_pPagedAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60932) · [LMX adapter: audio.lm2:46294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46294)

  Source: [miniaudio.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6015) · [LMX adapter: audio.lm2:46294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46294) · [miniaudio.h:60932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60932) · [LMX adapter: audio.lm2:46294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46294)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c6a0521e15e608b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49918)

  **Call shape [`ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49918):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_seek_to_pcm_frame(input_pPagedAudioBuffer input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:61031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61031) · [LMX adapter: audio.lm2:49910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49910)

  Source: [miniaudio.h:6018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6018) · [LMX adapter: audio.lm2:49910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49910) · [miniaudio.h:61031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61031) · [LMX adapter: audio.lm2:49910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49910)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_64b630210a7b7584).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54584)

  **Call shape [`ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54584):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_uninit(input_pPagedAudioBuffer)
  ```

  **Implementation in header:** [miniaudio.h:60968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60968) · [LMX adapter: audio.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54579)

  Source: [miniaudio.h:6016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6016) · [LMX adapter: audio.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54579) · [miniaudio.h:60968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60968) · [LMX adapter: audio.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54579)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_494d2625497bd1a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-memory"></a>
### Memory

**Arguments:** `audio` — Loaded cute_sound audio data whose storage is released by this call.

- [`audio\cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1434)

  **Call shape [`cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1434):**

  ```lm2
  audio\cute_sound\cs_free_audio_source(input_audio)
  ```

  <a id="worked-capi_03bdf989d069450c"></a>
  **LMX example · `cs_free_audio_source`**

  Release a sound source once when leaving a scene, even if cleanup runs twice.

  ```lm2
  if: ownsSource
      audio\cute_sound\cs_free_audio_source(soundSource)
      ownsSource := 0
  ```

  The scene gives up ownership after the first call. If the sound is still playing, the library defers freeing its memory.

  **Implementation in header:** [cute_sound.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1712) · [LMX adapter: audio.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1430)

  Source: [cute_sound.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-241) · [LMX adapter: audio.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1430)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_03bdf989d069450c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

<a id="family-audio-buffer-size"></a>
### Buffer sizes and durations

| Arguments | Meaning and use |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Sample rates in Hz for converting duration to/from PCM-frame counts. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Buffer size in milliseconds or PCM frames. |
| `pDescriptor`, `performanceProfile` | Device descriptor and latency/performance profile used to select buffer size. |

- [`audio\ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L45150)

  Calculates an appropriate buffer size from a descriptor, native sample rate and performance profile.

  **Call shape [`ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L45150):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_frames_from_descriptor(input_pDescriptor input_nativeSampleRate input_performanceProfile)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is used by backends for helping determine an appropriately sized buffer to use with
  the device depending on the values of `periodSizeInFrames` and `periodSizeInMilliseconds` in the
  `pDescriptor` object. Since buffer size calculations based on time depends on the sample rate, a
  best guess at the device's native sample rate is also required which is where `nativeSampleRate`
  comes in. In addition, the performance profile is also needed for cases where both the period size
  in frames and milliseconds are both zero.

  Parameters
  ----------
  pDescriptor (in)
  A pointer to device descriptor whose `periodSizeInFrames` and `periodSizeInMilliseconds` members
  will be used for the calculation of the buffer size.

  nativeSampleRate (in)
  The device's native sample rate. This is only ever used when the `periodSizeInFrames` member of
  `pDescriptor` is zero. In this case, `periodSizeInMilliseconds` will be used instead, in which
  case a sample rate is required to convert to a size in frames.

  performanceProfile (in)
  When both the `periodSizeInFrames` and `periodSizeInMilliseconds` members of `pDescriptor` are
  zero, miniaudio will fall back to a buffer size based on the performance profile. The profile
  to use for this calculation is determine by this parameter.

  Return Value
  ------------
  The calculated buffer size in frames.

  Thread Safety
  -------------
  This is safe so long as nothing modifies `pDescriptor` at the same time. However, this function
  should only ever be called from within the backend's device initialization routine and therefore
  shouldn't have any multithreading concerns.

  Callback Safety
  ---------------
  This is safe to call within the data callback, but there is no reason to ever do this.

  Remarks
  -------
  If `nativeSampleRate` is zero, this function will fall back to `pDescriptor->sampleRate`. If that
  is also zero, `MA_DEFAULT_SAMPLE_RATE` will be used instead.

  </details>

  **Implementation in header:** [miniaudio.h:44725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44725) · [LMX adapter: audio.lm2:45135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45135)

  Source: [miniaudio.h:9604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9604) · [LMX adapter: audio.lm2:45135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45135) · [miniaudio.h:9654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9654) · [LMX adapter: audio.lm2:45135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45135)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42c356f8f75c40ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L42749)

  Calculates a buffer size in frames from the specified number of milliseconds and sample rate.

  **Call shape [`ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L42749):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(input_bufferSizeInMilliseconds input_sampleRate)
  ```

  <a id="worked-capi_68d72b8975512aff"></a>
  **LMX example · `ma_calculate_buffer_size_in_frames_from_milliseconds`**

  At 48,000 frames per second, how many frames fit in a 10 millisecond buffer?

  ```lm2
  TenMilliseconds:
      return: audio\miniaudio\ma_uint32
      run:
          audio\miniaudio\ma_uint32: duration := 10
          audio\miniaudio\ma_uint32: rate := 48000
          return: audio\miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(duration rate)
  ```

  The result is 480 frames, or 960 samples in stereo.

  **Implementation in header:** [miniaudio.h:44773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44773) · [LMX adapter: audio.lm2:42741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42741)

  Source: [miniaudio.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9766) · [LMX adapter: audio.lm2:42741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42741) · [miniaudio.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9769) · [LMX adapter: audio.lm2:42741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_68d72b8975512aff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L42737)

  Calculates a buffer size in milliseconds (rounded up) from the specified number of frames and sample rate.

  **Call shape [`ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L42737):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_milliseconds_from_frames(input_bufferSizeInFrames input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:44763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44763) · [LMX adapter: audio.lm2:42730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42730)

  Source: [miniaudio.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9761) · [LMX adapter: audio.lm2:42730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42730) · [miniaudio.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9764) · [LMX adapter: audio.lm2:42730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42730)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f3e144f008224a39).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-source"></a>
### Data-source interface

| Arguments | Meaning and use |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | PCM source, its graph node and the node graph. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Positions/lengths in PCM frames; `secondCount` instead specifies seconds. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Available-range and loop bounds; `isLooping` enables repetition. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | PCM-format outputs; sample rate is Hz and map capacity counts channels. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52793)

  **Call shape [`ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52793):**

  ```lm2
  audio\miniaudio\ma_data_source_config_init()
  ```

  **Implementation in header:** [miniaudio.h:59327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59327) · [LMX adapter: audio.lm2:52788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52788)

  Source: [miniaudio.h:5858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5858) · [LMX adapter: audio.lm2:52788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52788)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0e264c5be34eb5f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L52990)

  **Call shape [`ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L52990):**

  ```lm2
  audio\miniaudio\ma_data_source_get_current(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:60121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60121) · [LMX adapter: audio.lm2:52984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52984)

  Source: [miniaudio.h:5893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5893) · [LMX adapter: audio.lm2:52984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52984) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:52984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52984)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_830d98de6491c780).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47700)

  **Call shape [`ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47700):**

  ```lm2
  audio\miniaudio\ma_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:59805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59805) · [LMX adapter: audio.lm2:47692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47692)

  Source: [miniaudio.h:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5882) · [LMX adapter: audio.lm2:47692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47692) · [miniaudio.h:59805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59805) · [LMX adapter: audio.lm2:47692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47692)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a84fdb8dbd6c93f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47655)

  **Call shape [`ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47655):**

  ```lm2
  audio\miniaudio\ma_data_source_get_cursor_in_seconds(input_pDataSource input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:59879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59879) · [LMX adapter: audio.lm2:47647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47647)

  Source: [miniaudio.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5884) · [LMX adapter: audio.lm2:47647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47647) · [miniaudio.h:59879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59879) · [LMX adapter: audio.lm2:47647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47647)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f4d33f578e4835a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47687)

  **Call shape [`ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47687):**

  ```lm2
  audio\miniaudio\ma_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:59753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59753) · [LMX adapter: audio.lm2:47672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47672)

  Source: [miniaudio.h:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5881) · [LMX adapter: audio.lm2:47672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47672) · [miniaudio.h:59753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59753) · [LMX adapter: audio.lm2:47672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47672)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cdd7e82feb7cc423).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47713)

  Returns MA_NOT_IMPLEMENTED if the length is unknown or cannot be determined. Decoders can return this.

  **Call shape [`ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47713):**

  ```lm2
  audio\miniaudio\ma_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  <a id="worked-capi_e9c35cc6c8729b00"></a>
  **LMX example · `ma_data_source_get_length_in_pcm_frames`**

  Open two seconds of audio at 44,100 Hz as a data source. Supply storage for the frame count.

  ```lm2
  TrackLength:
      @audio\miniaudio\ma_data_source: source
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_data_source_get_length_in_pcm_frames(source frames)
  ```

  Success yields 88,200 frames. A live stream can have unknown length, so check the return code first.

  **Implementation in header:** [miniaudio.h:59842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59842) · [LMX adapter: audio.lm2:47704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47704)

  Source: [miniaudio.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5883) · [LMX adapter: audio.lm2:47704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47704) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:47704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47704)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9c35cc6c8729b00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47667)

  **Call shape [`ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47667):**

  ```lm2
  audio\miniaudio\ma_data_source_get_length_in_seconds(input_pDataSource input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:59907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59907) · [LMX adapter: audio.lm2:47659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47659)

  Source: [miniaudio.h:5885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5885) · [LMX adapter: audio.lm2:47659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47659) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:47659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47659)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9147626e6b7883c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45100)

  **Call shape [`ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45100):**

  ```lm2
  audio\miniaudio\ma_data_source_get_loop_point_in_pcm_frames(input_pDataSource input_pLoopBegInFrames input_pLoopEndInFrames)
  ```

  **Implementation in header:** [miniaudio.h:60084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60084) · [LMX adapter: audio.lm2:45091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45091)

  Source: [miniaudio.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5891) · [LMX adapter: audio.lm2:45091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45091) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:45091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45091)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f015b58b4a84dde).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L52996)

  **Call shape [`ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L52996):**

  ```lm2
  audio\miniaudio\ma_data_source_get_next(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:60145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60145) · [LMX adapter: audio.lm2:52984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52984)

  Source: [miniaudio.h:5895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5895) · [LMX adapter: audio.lm2:52984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52984) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:52984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52984)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d2c7e8e6e9ab14a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L52980)

  **Call shape [`ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L52980):**

  ```lm2
  audio\miniaudio\ma_data_source_get_next_callback(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:60169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60169) · [LMX adapter: audio.lm2:52974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52974)

  Source: [miniaudio.h:5897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5897) · [LMX adapter: audio.lm2:52974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52974) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:52974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52974)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_312ef32576c84425).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45113)

  **Call shape [`ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45113):**

  ```lm2
  audio\miniaudio\ma_data_source_get_range_in_pcm_frames(input_pDataSource input_pRangeBegInFrames input_pRangeEndInFrames)
  ```

  **Implementation in header:** [miniaudio.h:60033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60033) · [LMX adapter: audio.lm2:45104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45104)

  Source: [miniaudio.h:5889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5889) · [LMX adapter: audio.lm2:45104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45104) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:45104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45104)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8bf70697bc470ba7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L45086)

  **Call shape [`ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L45086):**

  ```lm2
  audio\miniaudio\ma_data_source_init(input_pConfig input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:59337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59337) · [LMX adapter: audio.lm2:45077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45077)

  Source: [miniaudio.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5874) · [LMX adapter: audio.lm2:45077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45077) · [miniaudio.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5856) · [LMX adapter: audio.lm2:45077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee9cd61e7852b3fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52970)

  **Call shape [`ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52970):**

  ```lm2
  audio\miniaudio\ma_data_source_is_looping(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:59955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59955) · [LMX adapter: audio.lm2:52964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52964)

  Source: [miniaudio.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5887) · [LMX adapter: audio.lm2:52964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52964) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:52964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52964)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1304f5be943ba55b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L54171)

  **Upstream usage excerpt:**

  ```c
  for (iarg = 1; iarg < argc; iarg += 1) {
      ma_decoder_config decoderConfig = ma_decoder_config_init(FORMAT, CHANNELS, SAMPLE_RATE);

      result = ma_decoder_init_file(argv[iarg], &decoderConfig, &g_pSoundNodes[g_soundNodeCount].decoder);
      if (result == MA_SUCCESS) {
          ma_data_source_node_config dataSourceNodeConfig = ma_data_source_node_config_init(&g_pSoundNodes[g_soundNodeCount].decoder);

          result = ma_data_source_node_init(&g_nodeGraph, &dataSourceNodeConfig, NULL, &g_pSoundNodes[g_soundNodeCount].node);
          if (result == MA_SUCCESS) {
              /* The data source node has been created successfully. Attach it to the splitter. */
              ma_node_attach_output_bus(&g_pSoundNodes[g_soundNodeCount].node, 0, &g_splitterNode, 0);
              g_soundNodeCount += 1;
          } else {
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L54171):**

  ```lm2
  audio\miniaudio\ma_data_source_node_config_init(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:75698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75698) · [LMX adapter: audio.lm2:54165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54165)

  Source: [miniaudio.h:10877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10877) · [LMX adapter: audio.lm2:54165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54165) · [node_graph.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75c57f33593d66df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49373)

  **Upstream usage excerpt:**

  ```c

  result = ma_decoder_init_file(argv[iarg], &decoderConfig, &g_pSoundNodes[g_soundNodeCount].decoder);
  if (result == MA_SUCCESS) {
      ma_data_source_node_config dataSourceNodeConfig = ma_data_source_node_config_init(&g_pSoundNodes[g_soundNodeCount].decoder);

      result = ma_data_source_node_init(&g_nodeGraph, &dataSourceNodeConfig, NULL, &g_pSoundNodes[g_soundNodeCount].node);
      if (result == MA_SUCCESS) {
          /* The data source node has been created successfully. Attach it to the splitter. */
          ma_node_attach_output_bus(&g_pSoundNodes[g_soundNodeCount].node, 0, &g_splitterNode, 0);
          g_soundNodeCount += 1;
      } else {
          printf("WARNING: Failed to init data source node for sound \"%s\". Ignoring.", argv[iarg]);
          ma_decoder_uninit(&g_pSoundNodes[g_soundNodeCount].decoder);
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49373):**

  ```lm2
  audio\miniaudio\ma_data_source_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDataSourceNode)
  ```

  **Implementation in header:** [miniaudio.h:75752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75752) · [LMX adapter: audio.lm2:49358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49358)

  Source: [miniaudio.h:10886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10886) · [LMX adapter: audio.lm2:49358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49358) · [node_graph.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-177)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_95a4a5ad579f55ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L54191)

  **Call shape [`ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L54191):**

  ```lm2
  audio\miniaudio\ma_data_source_node_is_looping(input_pDataSourceNode)
  ```

  **Implementation in header:** [miniaudio.h:75820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75820) · [LMX adapter: audio.lm2:54185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54185)

  Source: [miniaudio.h:10889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10889) · [LMX adapter: audio.lm2:54185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54185) · [miniaudio.h:75820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75820) · [LMX adapter: audio.lm2:54185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54185)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5350d69cce91f1d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47609)

  **Call shape [`ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47609):**

  ```lm2
  audio\miniaudio\ma_data_source_node_set_looping(input_pDataSourceNode input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:75811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75811) · [LMX adapter: audio.lm2:47601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47601)

  Source: [miniaudio.h:10888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10888) · [LMX adapter: audio.lm2:47601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47601) · [miniaudio.h:75811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75811) · [LMX adapter: audio.lm2:47601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47601)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14ea3a094dab56d7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47622)

  **Upstream usage excerpt:**

  ```c
  /* It's good practice to tear down the graph from the lowest level nodes first. */
  int iSound;

  /* Sounds. */
  for (iSound = 0; iSound < g_soundNodeCount; iSound += 1) {
      ma_data_source_node_uninit(&g_pSoundNodes[iSound].node, NULL);
      ma_decoder_uninit(&g_pSoundNodes[iSound].decoder);
  }

  /* Splitter. */
  ma_splitter_node_uninit(&g_splitterNode, NULL);

  /* Echo / Delay */
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47622):**

  ```lm2
  audio\miniaudio\ma_data_source_node_uninit(input_pDataSourceNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:75806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75806) · [LMX adapter: audio.lm2:47614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47614)

  Source: [miniaudio.h:10887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10887) · [LMX adapter: audio.lm2:47614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47614) · [node_graph.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ca824ca2262fddea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47596)

  Can only seek forward. Equivalent to ma_data_source_read_pcm_frames(pDataSource, NULL, frameCount, &framesRead);

  **Call shape [`ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47596):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_pcm_frames(input_pDataSource input_frameCount input_pFramesSeeked)
  ```

  **Implementation in header:** [miniaudio.h:59680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59680) · [LMX adapter: audio.lm2:47584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47584)

  Source: [miniaudio.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5877) · [LMX adapter: audio.lm2:47584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47584) · [miniaudio.h:59680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59680) · [LMX adapter: audio.lm2:47584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47584)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eeb69a9856c5093d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47511)

  Can only seek forward. Abstraction to ma_data_source_seek_pcm_frames()

  **Call shape [`ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47511):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_seconds(input_pDataSource input_secondCount input_pSecondsSeeked)
  ```

  **Implementation in header:** [miniaudio.h:59706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59706) · [LMX adapter: audio.lm2:47500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47500)

  Source: [miniaudio.h:5879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5879) · [LMX adapter: audio.lm2:47500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47500) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:47500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47500)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37acf69b316224e5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47550)

  **Call shape [`ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47550):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:59685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59685) · [LMX adapter: audio.lm2:47542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47542)

  Source: [miniaudio.h:5878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5878) · [LMX adapter: audio.lm2:47542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47542) · [miniaudio.h:59685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59685) · [LMX adapter: audio.lm2:47542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_65c3d39388425f87).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L47495)

  Abstraction to ma_data_source_seek_to_pcm_frame()

  **Call shape [`ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L47495):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_to_second(input_pDataSource input_seekPointInSeconds)
  ```

  **Implementation in header:** [miniaudio.h:59732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59732) · [LMX adapter: audio.lm2:47486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47486)

  Source: [miniaudio.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5880) · [LMX adapter: audio.lm2:47486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47486) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:47486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47486)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a4ad011330c7bec1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L54149)

  **Call shape [`ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L54149):**

  ```lm2
  audio\miniaudio\ma_data_source_set_current(input_pDataSource input_pCurrentDataSource)
  ```

  **Implementation in header:** [miniaudio.h:60108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60108) · [LMX adapter: audio.lm2:54141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54141)

  Source: [miniaudio.h:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5892) · [LMX adapter: audio.lm2:54141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54141) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:54141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21202c05236bd8b6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47565)

  **Call shape [`ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47565):**

  ```lm2
  audio\miniaudio\ma_data_source_set_loop_point_in_pcm_frames(input_pDataSource input_loopBegInFrames input_loopEndInFrames)
  ```

  **Implementation in header:** [miniaudio.h:60057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60057) · [LMX adapter: audio.lm2:47555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47555)

  Source: [miniaudio.h:5890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5890) · [LMX adapter: audio.lm2:47555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47555) · [miniaudio.h:60057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60057) · [LMX adapter: audio.lm2:47555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47555)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ae945a9e97cc8c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47524)

  **Call shape [`ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47524):**

  ```lm2
  audio\miniaudio\ma_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:59935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59935) · [LMX adapter: audio.lm2:47516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47516)

  Source: [miniaudio.h:5886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5886) · [LMX adapter: audio.lm2:47516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47516) · [miniaudio.h:59935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59935) · [LMX adapter: audio.lm2:47516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47516)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5f1a09e4fb0c04f6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L54161)

  **Call shape [`ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L54161):**

  ```lm2
  audio\miniaudio\ma_data_source_set_next(input_pDataSource input_pNextDataSource)
  ```

  **Implementation in header:** [miniaudio.h:60132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60132) · [LMX adapter: audio.lm2:54153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54153)

  Source: [miniaudio.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5894) · [LMX adapter: audio.lm2:54153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54153) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:54153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b33d85a8f6c6e094).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L47537)

  **Call shape [`ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L47537):**

  ```lm2
  audio\miniaudio\ma_data_source_set_next_callback(input_pDataSource input_onGetNext)
  ```

  **Implementation in header:** [miniaudio.h:60156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60156) · [LMX adapter: audio.lm2:47529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47529)

  Source: [miniaudio.h:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5896) · [LMX adapter: audio.lm2:47529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47529) · [miniaudio.h:60156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-60156) · [LMX adapter: audio.lm2:47529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47529)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4117cd50764e9e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47579)

  **Call shape [`ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47579):**

  ```lm2
  audio\miniaudio\ma_data_source_set_range_in_pcm_frames(input_pDataSource input_rangeBegInFrames input_rangeEndInFrames)
  ```

  **Implementation in header:** [miniaudio.h:59966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59966) · [LMX adapter: audio.lm2:47569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47569)

  Source: [miniaudio.h:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5888) · [LMX adapter: audio.lm2:47569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47569) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:47569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47569)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_440f4223cf4f1fb7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54180)

  **Call shape [`ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54180):**

  ```lm2
  audio\miniaudio\ma_data_source_uninit(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:59367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59367) · [LMX adapter: audio.lm2:54175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54175)

  Source: [miniaudio.h:5875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5875) · [LMX adapter: audio.lm2:54175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54175) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5872) · [LMX adapter: audio.lm2:54175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cb2e57b71e614e99).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-ring"></a>
### Ring buffers

| Arguments | Meaning and use |
| --- | --- |
| `pRB` | Ring-buffer state with separate read and write positions. |
| `bufferSizeInBytes`, `sizeInBytes`, `subbufferSizeInBytes`, `subbufferStrideInBytes`, `offsetInBytes` | Sizes, offsets and subbuffer stride are measured in bytes. |
| `ppBufferOut`, `pSizeInBytes` | `acquire` takes the requested size and returns an available contiguous region and its actual size. |
| `pBuffer` | For `commit`, pass the region returned by `acquire`; the supplied count advances the read or write position. |
| `subbufferCount`, `subbufferIndex` | Number of subbuffers and index of the desired subbuffer. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Preallocated storage or callbacks used to allocate it. |
| `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |

- [`audio\ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43614)

  **Call shape [`ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43614):**

  ```lm2
  audio\miniaudio\ma_duplex_rb_init(input_captureFormat input_captureChannels input_sampleRate input_captureInternalSampleRate input_captureInternalPeriodSizeInFrames input_pAllocationCallbacks input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:59091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59091) · [LMX adapter: audio.lm2:43598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43598)

  Source: [miniaudio.h:6108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6108) · [LMX adapter: audio.lm2:43598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43598) · [miniaudio.h:59091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59091) · [LMX adapter: audio.lm2:43598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43598)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e3ed68c5171484e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54261)

  **Call shape [`ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54261):**

  ```lm2
  audio\miniaudio\ma_duplex_rb_uninit(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:59112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59112) · [LMX adapter: audio.lm2:54256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54256)

  Source: [miniaudio.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6109) · [LMX adapter: audio.lm2:54256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54256) · [miniaudio.h:59112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59112) · [LMX adapter: audio.lm2:54256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54256)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a114e96a2bfd9d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L50251)

  **Call shape [`ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L50251):**

  ```lm2
  audio\miniaudio\ma_rb_acquire_read(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  **Implementation in header:** [miniaudio.h:58415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58415) · [LMX adapter: audio.lm2:50240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50240)

  Source: [miniaudio.h:6046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6046) · [LMX adapter: audio.lm2:50240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50240) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:50240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50240)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e262dcf92d8bd74).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L50260)

  **Call shape [`ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L50260):**

  ```lm2
  audio\miniaudio\ma_rb_acquire_write(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  **Implementation in header:** [miniaudio.h:58491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58491) · [LMX adapter: audio.lm2:50240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50240)

  Source: [miniaudio.h:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6048) · [LMX adapter: audio.lm2:50240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50240) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:50240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50240)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f35954fd15369554).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L54699)

  **Call shape [`ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L54699):**

  ```lm2
  audio\miniaudio\ma_rb_available_read(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58687) · [LMX adapter: audio.lm2:54693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54693)

  Source: [miniaudio.h:6053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6053) · [LMX adapter: audio.lm2:54693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54693) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54693)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14e009d41998ae2f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L54705)

  **Call shape [`ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L54705):**

  ```lm2
  audio\miniaudio\ma_rb_available_write(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58703) · [LMX adapter: audio.lm2:54693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54693)

  Source: [miniaudio.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6054) · [LMX adapter: audio.lm2:54693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54693) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54693)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60f8cf2fba5dcaf8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L50292)

  **Call shape [`ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L50292):**

  ```lm2
  audio\miniaudio\ma_rb_commit_read(input_pRB input_sizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:58458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58458) · [LMX adapter: audio.lm2:50284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50284)

  Source: [miniaudio.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6047) · [LMX adapter: audio.lm2:50284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50284) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:50284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50284)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34e8c7cc9ae41095).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L50299)

  **Call shape [`ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L50299):**

  ```lm2
  audio\miniaudio\ma_rb_commit_write(input_pRB input_sizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:58540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58540) · [LMX adapter: audio.lm2:50284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50284)

  Source: [miniaudio.h:6049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6049) · [LMX adapter: audio.lm2:50284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50284) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:50284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50284)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e906679447300bae).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L50311)

  **Call shape [`ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L50311):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  **Implementation in header:** [miniaudio.h:58734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58734) · [LMX adapter: audio.lm2:50303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50303)

  Source: [miniaudio.h:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6057) · [LMX adapter: audio.lm2:50303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50303) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:50303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50303)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_20b034a848325d65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L50326)

  **Call shape [`ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L50326):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  **Implementation in header:** [miniaudio.h:58743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58743) · [LMX adapter: audio.lm2:50316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50316)

  Source: [miniaudio.h:6058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6058) · [LMX adapter: audio.lm2:50316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50316) · [miniaudio.h:58743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58743) · [LMX adapter: audio.lm2:50316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50316)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_468a46d4ab5a6464).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L54715)

  **Call shape [`ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L54715):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_size(input_pRB)
  ```

  <a id="worked-capi_9644b098f1389f3a"></a>
  **LMX example · `ma_rb_get_subbuffer_size`**

  A ring buffer has four blocks of 512 bytes. Calculate their combined payload capacity.

  ```lm2
  RingCapacity:
      @audio\miniaudio\ma_rb: ring
      return: size_t
      run:
          size_t: blockBytes := audio\miniaudio\ma_rb_get_subbuffer_size(ring)
          return: blockBytes * 4
  ```

  The four blocks hold 2048 bytes, excluding any gaps between them.

  **Implementation in header:** [miniaudio.h:58712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58712) · [LMX adapter: audio.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54709)

  Source: [miniaudio.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6055) · [LMX adapter: audio.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54709) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54709)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9644b098f1389f3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L54721)

  **Call shape [`ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L54721):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_stride(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58721) · [LMX adapter: audio.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54709)

  Source: [miniaudio.h:6056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6056) · [LMX adapter: audio.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54709) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54709)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea29a5c5088078e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L52700)

  **Call shape [`ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L52700):**

  ```lm2
  audio\miniaudio\ma_rb_init(input_bufferSizeInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58389) · [LMX adapter: audio.lm2:52686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52686)

  Source: [miniaudio.h:6043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6043) · [LMX adapter: audio.lm2:52686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52686) · [miniaudio.h:58389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58389) · [LMX adapter: audio.lm2:52686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52686)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0ac98844f57a1b23).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L52758)

  **Call shape [`ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L52758):**

  ```lm2
  audio\miniaudio\ma_rb_init_ex(input_subbufferSizeInBytes input_subbufferCount input_subbufferStrideInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58336) · [LMX adapter: audio.lm2:52742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52742)

  Source: [miniaudio.h:6042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6042) · [LMX adapter: audio.lm2:52742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52742) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:52742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52742)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d62cd5ba987b4c20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L54689)

  Returns the distance between the write pointer and the read pointer. Should never be negative for a correct program. Will return the number of bytes that can be read before the read pointer hits the write pointer.

  **Call shape [`ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L54689):**

  ```lm2
  audio\miniaudio\ma_rb_pointer_distance(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58661) · [LMX adapter: audio.lm2:54681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54681)

  Source: [miniaudio.h:6052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6052) · [LMX adapter: audio.lm2:54681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54681) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54681)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_453728db6b9a34c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L54730)

  **Call shape [`ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L54730):**

  ```lm2
  audio\miniaudio\ma_rb_reset(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58405) · [LMX adapter: audio.lm2:54725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54725)

  Source: [miniaudio.h:6045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6045) · [LMX adapter: audio.lm2:54725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54725) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54725)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f9dfcb537276dbb2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L50273)

  **Call shape [`ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L50273):**

  ```lm2
  audio\miniaudio\ma_rb_seek_read(input_pRB input_offsetInBytes)
  ```

  **Implementation in header:** [miniaudio.h:58573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58573) · [LMX adapter: audio.lm2:50265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50265)

  Source: [miniaudio.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6050) · [LMX adapter: audio.lm2:50265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50265) · [miniaudio.h:58573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58573) · [LMX adapter: audio.lm2:50265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50265)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e63c29de8c4ea0b8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L50280)

  **Call shape [`ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L50280):**

  ```lm2
  audio\miniaudio\ma_rb_seek_write(input_pRB input_offsetInBytes)
  ```

  **Implementation in header:** [miniaudio.h:58617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58617) · [LMX adapter: audio.lm2:50265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50265)

  Source: [miniaudio.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6051) · [LMX adapter: audio.lm2:50265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50265) · [miniaudio.h:58617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58617) · [LMX adapter: audio.lm2:50265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50265)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9f1e590c25b0a09f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54736)

  **Call shape [`ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54736):**

  ```lm2
  audio\miniaudio\ma_rb_uninit(input_pRB)
  ```

  **Implementation in header:** [miniaudio.h:58394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58394) · [LMX adapter: audio.lm2:54725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54725)

  Source: [miniaudio.h:6044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6044) · [LMX adapter: audio.lm2:54725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54725) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6040) · [LMX adapter: audio.lm2:54725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54725)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a76530e8e92930c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-resource"></a>
### Resource management

| Arguments | Meaning and use |
| --- | --- |
| `pResourceManager`, `pDataBuffer`, `pDataSource`, `pDataStream` | Resource manager and its associated buffer, source or stream. |
| `pFilePath`, `pName`, `flags`, `pConfig` | File or resource name, loading flags and object settings. |
| `pNotifications`, `pJob` | Notifications for loading-stage completion and a manager-queue job. |
| `frameIndex`, `pAvailableFrames`, `pCursor`, `pLength` | Position and available PCM sizes in frames. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Destinations for format, channels and sample rate in Hz; channel-map capacity is `channelMapCap`. |
| `isLooping` | Enables source looping at the end. |

- [`audio\ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52833)

  **Call shape [`ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52833):**

  ```lm2
  audio\miniaudio\ma_resource_manager_config_init()
  ```

  **Implementation in header:** [miniaudio.h:70185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-70185) · [LMX adapter: audio.lm2:52828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52828)

  Source: [miniaudio.h:10541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10541) · [LMX adapter: audio.lm2:52828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52828)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_981c83b89b81f0bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50783)

  **Call shape [`ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50783):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_available_frames(input_pDataBuffer input_pAvailableFrames)
  ```

  **Implementation in header:** [miniaudio.h:71890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71890) · [LMX adapter: audio.lm2:50775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50775)

  Source: [miniaudio.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10587) · [LMX adapter: audio.lm2:50775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50775) · [miniaudio.h:71890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71890) · [LMX adapter: audio.lm2:50775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50775)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7b9c85c74667e01d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50795)

  **Call shape [`ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50795):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames(input_pDataBuffer input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:71815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71815) · [LMX adapter: audio.lm2:50787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50787)

  Source: [miniaudio.h:10582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10582) · [LMX adapter: audio.lm2:50787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50787) · [miniaudio.h:71815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71815) · [LMX adapter: audio.lm2:50787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50787)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1c434c3423dd4e3f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50770)

  **Call shape [`ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50770):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_data_format(input_pDataBuffer input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:71772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71772) · [LMX adapter: audio.lm2:50755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50755)

  Source: [miniaudio.h:10581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10581) · [LMX adapter: audio.lm2:50755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50755) · [miniaudio.h:71772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71772) · [LMX adapter: audio.lm2:50755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50755)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48598c95d9d66161).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50807)

  **Call shape [`ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50807):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(input_pDataBuffer input_pLength)
  ```

  <a id="worked-capi_486b62bd6e9dc70e"></a>
  **LMX example · `ma_resource_manager_data_buffer_get_length_in_pcm_frames`**

  Wait for a half-second clip at 48,000 Hz to finish loading. Query its length through the resource manager.

  ```lm2
  ClipLength:
      @audio\miniaudio\ma_resource_manager_data_buffer: clip
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(clip frames)
  ```

  Status 0 means the output is ready. It contains 24,000 frames.

  **Implementation in header:** [miniaudio.h:71855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71855) · [LMX adapter: audio.lm2:50799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50799)

  Source: [miniaudio.h:10583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10583) · [LMX adapter: audio.lm2:50799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50799) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10461) · [LMX adapter: audio.lm2:50799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50799)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_486b62bd6e9dc70e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L50550)

  **Call shape [`ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L50550):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71513) · [LMX adapter: audio.lm2:50532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50532)

  Source: [miniaudio.h:10575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10575) · [LMX adapter: audio.lm2:50532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50532) · [miniaudio.h:71513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71513) · [LMX adapter: audio.lm2:50532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50532)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_584b86f11b4e685e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L51045)

  **Call shape [`ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L51045):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_copy(input_pResourceManager input_pExistingDataBuffer input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71537) · [LMX adapter: audio.lm2:51032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51032)

  Source: [miniaudio.h:10577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10577) · [LMX adapter: audio.lm2:51032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51032) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10461) · [LMX adapter: audio.lm2:51032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51032)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82141192d22ca93d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L51123)

  Data Buffers.

  **Call shape [`ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L51123):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_ex(input_pResourceManager input_pConfig input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71508) · [LMX adapter: audio.lm2:51108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51108)

  Source: [miniaudio.h:10573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10573) · [LMX adapter: audio.lm2:51108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51108) · [miniaudio.h:10574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10574) · [LMX adapter: audio.lm2:51108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51108)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4a952968086da918).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50705)

  **Call shape [`ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50705):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71525) · [LMX adapter: audio.lm2:50687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50687)

  Source: [miniaudio.h:10576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10576) · [LMX adapter: audio.lm2:50687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50687) · [miniaudio.h:71525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71525) · [LMX adapter: audio.lm2:50687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50687)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bf65335ee85e4e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53412)

  **Call shape [`ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53412):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_is_looping(input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71885) · [LMX adapter: audio.lm2:53406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53406)

  Source: [miniaudio.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10586) · [LMX adapter: audio.lm2:53406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53406) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10461) · [LMX adapter: audio.lm2:53406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53406)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2b2f27bd7674e0e3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L53422)

  **Call shape [`ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L53422):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_result(input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71871) · [LMX adapter: audio.lm2:53416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53416)

  Source: [miniaudio.h:10584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10584) · [LMX adapter: audio.lm2:53416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53416) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10461) · [LMX adapter: audio.lm2:53416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53416)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d4cce65452e5b30e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50731)

  **Call shape [`ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50731):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_seek_to_pcm_frame(input_pDataBuffer input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:71747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71747) · [LMX adapter: audio.lm2:50723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50723)

  Source: [miniaudio.h:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10580) · [LMX adapter: audio.lm2:50723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50723) · [miniaudio.h:71747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71747) · [LMX adapter: audio.lm2:50723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50723)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a81f647277a6523).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50718)

  **Call shape [`ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50718):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_set_looping(input_pDataBuffer input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:71880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71880) · [LMX adapter: audio.lm2:50710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50710)

  Source: [miniaudio.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10585) · [LMX adapter: audio.lm2:50710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50710) · [miniaudio.h:71880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71880) · [LMX adapter: audio.lm2:50710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50710)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3a40dcd59dd67e82).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54802)

  **Call shape [`ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54802):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_uninit(input_pDataBuffer)
  ```

  **Implementation in header:** [miniaudio.h:71569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71569) · [LMX adapter: audio.lm2:54796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54796)

  Source: [miniaudio.h:10578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10578) · [LMX adapter: audio.lm2:54796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54796) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10461) · [LMX adapter: audio.lm2:54796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54796)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9d4260b12c3df761).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52841)

  **Call shape [`ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52841):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_config_init()
  ```

  **Implementation in header:** [miniaudio.h:70425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-70425) · [LMX adapter: audio.lm2:52836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52836)

  Source: [miniaudio.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10408) · [LMX adapter: audio.lm2:52836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52836)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d30cf2d0160740c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50885)

  **Call shape [`ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50885):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_available_frames(input_pDataSource input_pAvailableFrames)
  ```

  **Implementation in header:** [miniaudio.h:73003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73003) · [LMX adapter: audio.lm2:50877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50877)

  Source: [miniaudio.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10618) · [LMX adapter: audio.lm2:50877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50877) · [miniaudio.h:73003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73003) · [LMX adapter: audio.lm2:50877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8cd9f0ab16d15483).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50897)

  **Call shape [`ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50897):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:72938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72938) · [LMX adapter: audio.lm2:50889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50889)

  Source: [miniaudio.h:10613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10613) · [LMX adapter: audio.lm2:50889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50889) · [miniaudio.h:72938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72938) · [LMX adapter: audio.lm2:50889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50889)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9d08fb4be25ad92b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50872)

  **Call shape [`ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50872):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:72925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72925) · [LMX adapter: audio.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50857)

  Source: [miniaudio.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10612) · [LMX adapter: audio.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50857) · [miniaudio.h:72925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72925) · [LMX adapter: audio.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50857)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aaf785cdb82bdd14).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50909)

  **Call shape [`ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50909):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:72951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72951) · [LMX adapter: audio.lm2:50901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50901)

  Source: [miniaudio.h:10614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10614) · [LMX adapter: audio.lm2:50901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50901) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10510) · [LMX adapter: audio.lm2:50901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50901)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d53fc4438fbefbed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L50504)

  **Call shape [`ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L50504):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72805) · [LMX adapter: audio.lm2:50486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50486)

  Source: [miniaudio.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10606) · [LMX adapter: audio.lm2:50486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50486) · [miniaudio.h:72805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72805) · [LMX adapter: audio.lm2:50486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50486)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cc955d8696cb52b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L51103)

  **Call shape [`ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L51103):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_copy(input_pResourceManager input_pExistingDataSource input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72829) · [LMX adapter: audio.lm2:51090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51090)

  Source: [miniaudio.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10608) · [LMX adapter: audio.lm2:51090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51090) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10510) · [LMX adapter: audio.lm2:51090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51090)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4fcf3d9812fb8d6f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L51085)

  Data Sources.

  **Call shape [`ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L51085):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_ex(input_pResourceManager input_pConfig input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72788) · [LMX adapter: audio.lm2:51070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51070)

  Source: [miniaudio.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10604) · [LMX adapter: audio.lm2:51070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51070) · [miniaudio.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10605) · [LMX adapter: audio.lm2:51070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_972e2253ec334bb5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50659)

  **Call shape [`ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50659):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_w(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72817) · [LMX adapter: audio.lm2:50641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50641)

  Source: [miniaudio.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10607) · [LMX adapter: audio.lm2:50641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50641) · [miniaudio.h:72817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72817) · [LMX adapter: audio.lm2:50641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50641)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_90e31d07def79f5d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53433)

  **Call shape [`ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53433):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_is_looping(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72990) · [LMX adapter: audio.lm2:53427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53427)

  Source: [miniaudio.h:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10617) · [LMX adapter: audio.lm2:53427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53427) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10510) · [LMX adapter: audio.lm2:53427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53427)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6010f2eddf1bf98f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L53443)

  **Call shape [`ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L53443):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_result(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72964) · [LMX adapter: audio.lm2:53437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53437)

  Source: [miniaudio.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10615) · [LMX adapter: audio.lm2:53437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53437) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10510) · [LMX adapter: audio.lm2:53437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53437)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_69648de60145e242).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50833)

  **Call shape [`ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50833):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:72886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72886) · [LMX adapter: audio.lm2:50825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50825)

  Source: [miniaudio.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10611) · [LMX adapter: audio.lm2:50825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50825) · [miniaudio.h:72886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72886) · [LMX adapter: audio.lm2:50825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50825)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8c7204d312976b6f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50820)

  **Call shape [`ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50820):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:72977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72977) · [LMX adapter: audio.lm2:50812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50812)

  Source: [miniaudio.h:10616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10616) · [LMX adapter: audio.lm2:50812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50812) · [miniaudio.h:72977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72977) · [LMX adapter: audio.lm2:50812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50812)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_32837f086fdfb43c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54813)

  **Call shape [`ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54813):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_uninit(input_pDataSource)
  ```

  **Implementation in header:** [miniaudio.h:72854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72854) · [LMX adapter: audio.lm2:54807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54807)

  Source: [miniaudio.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10609) · [LMX adapter: audio.lm2:54807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54807) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10510) · [LMX adapter: audio.lm2:54807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54807)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e19a969330878cfb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50987)

  **Call shape [`ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50987):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_available_frames(input_pDataStream input_pAvailableFrames)
  ```

  **Implementation in header:** [miniaudio.h:72730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72730) · [LMX adapter: audio.lm2:50979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50979)

  Source: [miniaudio.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10602) · [LMX adapter: audio.lm2:50979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50979) · [miniaudio.h:72730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72730) · [LMX adapter: audio.lm2:50979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50979)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f8f8a85b18ba1bef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50999)

  **Call shape [`ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50999):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames(input_pDataStream input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:72640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72640) · [LMX adapter: audio.lm2:50991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50991)

  Source: [miniaudio.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10597) · [LMX adapter: audio.lm2:50991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50991) · [miniaudio.h:72640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72640) · [LMX adapter: audio.lm2:50991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50991)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a666bbf6686c5697).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50974)

  **Call shape [`ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50974):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_data_format(input_pDataStream input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:72604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72604) · [LMX adapter: audio.lm2:50959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50959)

  Source: [miniaudio.h:10596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10596) · [LMX adapter: audio.lm2:50959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50959) · [miniaudio.h:72604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72604) · [LMX adapter: audio.lm2:50959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50959)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2499bdaaca76daa9).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51011)

  **Call shape [`ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51011):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_length_in_pcm_frames(input_pDataStream input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:72672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72672) · [LMX adapter: audio.lm2:51003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51003)

  Source: [miniaudio.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10598) · [LMX adapter: audio.lm2:51003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51003) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10482) · [LMX adapter: audio.lm2:51003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51003)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f7bcc5bbda4a5c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L50527)

  **Call shape [`ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L50527):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  **Implementation in header:** [miniaudio.h:72239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72239) · [LMX adapter: audio.lm2:50509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50509)

  Source: [miniaudio.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10591) · [LMX adapter: audio.lm2:50509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50509) · [miniaudio.h:72239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72239) · [LMX adapter: audio.lm2:50509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50509)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_92c05683a582090c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L51065)

  Data Streams.

  **Call shape [`ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L51065):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init_ex(input_pResourceManager input_pConfig input_pDataStream)
  ```

  **Implementation in header:** [miniaudio.h:72102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72102) · [LMX adapter: audio.lm2:51050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51050)

  Source: [miniaudio.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10589) · [LMX adapter: audio.lm2:51050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51050) · [miniaudio.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10590) · [LMX adapter: audio.lm2:51050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7b61d3f476daaebf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50682)

  **Call shape [`ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50682):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  **Implementation in header:** [miniaudio.h:72251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72251) · [LMX adapter: audio.lm2:50664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50664)

  Source: [miniaudio.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10592) · [LMX adapter: audio.lm2:50664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50664) · [miniaudio.h:72251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72251) · [LMX adapter: audio.lm2:50664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50664)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7c3ac67f0bb20a77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53455)

  **Call shape [`ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53455):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_is_looping(input_pDataStream)
  ```

  **Implementation in header:** [miniaudio.h:72721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72721) · [LMX adapter: audio.lm2:53448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53448)

  Source: [miniaudio.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10601) · [LMX adapter: audio.lm2:53448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53448) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10482) · [LMX adapter: audio.lm2:53448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53448)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_70bf22e303211ef7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L53466)

  **Call shape [`ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L53466):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_result(input_pDataStream)
  ```

  **Implementation in header:** [miniaudio.h:72707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72707) · [LMX adapter: audio.lm2:53459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53459)

  Source: [miniaudio.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10599) · [LMX adapter: audio.lm2:53459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53459) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10482) · [LMX adapter: audio.lm2:53459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53459)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_911e9d75461c84ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50935)

  **Call shape [`ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50935):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_seek_to_pcm_frame(input_pDataStream input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:72548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72548) · [LMX adapter: audio.lm2:50927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50927)

  Source: [miniaudio.h:10595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10595) · [LMX adapter: audio.lm2:50927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50927) · [miniaudio.h:72548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72548) · [LMX adapter: audio.lm2:50927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ab300db27e61655).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50922)

  **Call shape [`ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50922):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_set_looping(input_pDataStream input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:72716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72716) · [LMX adapter: audio.lm2:50914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50914)

  Source: [miniaudio.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10600) · [LMX adapter: audio.lm2:50914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50914) · [miniaudio.h:72716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72716) · [LMX adapter: audio.lm2:50914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50914)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5451d521e89c6f50).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54824)

  **Call shape [`ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54824):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_uninit(input_pDataStream)
  ```

  **Implementation in header:** [miniaudio.h:72263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72263) · [LMX adapter: audio.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54818)

  Source: [miniaudio.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10593) · [LMX adapter: audio.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54818) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10482) · [LMX adapter: audio.lm2:54818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cb38ce55b7f59d6f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54781)

  **Call shape [`ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54781):**

  ```lm2
  audio\miniaudio\ma_resource_manager_get_log(input_pResourceManager)
  ```

  **Implementation in header:** [miniaudio.h:70414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-70414) · [LMX adapter: audio.lm2:54774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54774)

  Source: [miniaudio.h:10559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10559) · [LMX adapter: audio.lm2:54774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54774) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10543) · [LMX adapter: audio.lm2:54774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c2a42dc8df694861).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L46509)

  Init.

  **Call shape [`ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L46509):**

  ```lm2
  audio\miniaudio\ma_resource_manager_init(input_pConfig input_pResourceManager)
  ```

  **Implementation in header:** [miniaudio.h:70211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-70211) · [LMX adapter: audio.lm2:46497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46497)

  Source: [miniaudio.h:10556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10556) · [LMX adapter: audio.lm2:46497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46497) · [miniaudio.h:10557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10557) · [LMX adapter: audio.lm2:46497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46497)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_04b4f340837b9a69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L51138)

  **Call shape [`ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L51138):**

  ```lm2
  audio\miniaudio\ma_resource_manager_next_job(input_pResourceManager input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:73038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73038) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128)

  Source: [miniaudio.h:10623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10623) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128) · [miniaudio.h:73038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73038) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a4edfdafda53281).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L52849)

  **Call shape [`ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L52849):**

  ```lm2
  audio\miniaudio\ma_resource_manager_pipeline_notifications_init()
  ```

  **Implementation in header:** [miniaudio.h:69537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69537) · [LMX adapter: audio.lm2:52844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52844)

  Source: [miniaudio.h:10355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10355) · [LMX adapter: audio.lm2:52844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52844)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_716603b2b9a362f8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L51027)

  Job management.

  **Call shape [`ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L51027):**

  ```lm2
  audio\miniaudio\ma_resource_manager_post_job(input_pResourceManager input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:73023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73023) · [LMX adapter: audio.lm2:51016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51016)

  Source: [miniaudio.h:10620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10620) · [LMX adapter: audio.lm2:51016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51016) · [miniaudio.h:10621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10621) · [LMX adapter: audio.lm2:51016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51016)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3f820209b455a76b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L54761)

  Helper for posting a quit job.

  **Call shape [`ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L54761):**

  ```lm2
  audio\miniaudio\ma_resource_manager_post_job_quit(input_pResourceManager)
  ```

  **Implementation in header:** [miniaudio.h:73032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73032) · [LMX adapter: audio.lm2:54753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54753)

  Source: [miniaudio.h:10622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10622) · [LMX adapter: audio.lm2:54753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54753) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10543) · [LMX adapter: audio.lm2:54753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54753)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_422648fd7a20aaf0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L51148)

  DEPRECATED. Use ma_job_process(). Will be removed in version 0.12.

  **Call shape [`ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L51148):**

  ```lm2
  audio\miniaudio\ma_resource_manager_process_job(input_pResourceManager input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:73652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73652) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128)

  Source: [miniaudio.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10624) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128) · [miniaudio.h:73652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73652) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3369cfde910de98a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L54770)

  Returns MA_CANCELLED if a MA_JOB_TYPE_QUIT job is found. In non-blocking mode, returns MA_NO_DATA_AVAILABLE if no jobs are available.

  **Call shape [`ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L54770):**

  ```lm2
  audio\miniaudio\ma_resource_manager_process_next_job(input_pResourceManager)
  ```

  **Implementation in header:** [miniaudio.h:73661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73661) · [LMX adapter: audio.lm2:54753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54753)

  Source: [miniaudio.h:10625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10625) · [LMX adapter: audio.lm2:54753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54753) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10543) · [LMX adapter: audio.lm2:54753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54753)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ff164d7342f5fe3d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L50481)

  Registration.

  **Call shape [`ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L50481):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_file(input_pResourceManager input_pFilePath input_flags)
  ```

  **Implementation in header:** [miniaudio.h:71945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71945) · [LMX adapter: audio.lm2:50468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50468)

  Source: [miniaudio.h:10561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10561) · [LMX adapter: audio.lm2:50468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50468) · [miniaudio.h:10562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10562) · [LMX adapter: audio.lm2:50468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50468)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee14d0e7c4e4e796).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50636)

  **Call shape [`ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50636):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_file_w(input_pResourceManager input_pFilePath input_flags)
  ```

  **Implementation in header:** [miniaudio.h:71950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71950) · [LMX adapter: audio.lm2:50624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50624)

  Source: [miniaudio.h:10563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10563) · [LMX adapter: audio.lm2:50624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50624) · [miniaudio.h:71950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-71950) · [LMX adapter: audio.lm2:50624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50624)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_87ce44418ca47515).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54791)

  **Call shape [`ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54791):**

  ```lm2
  audio\miniaudio\ma_resource_manager_uninit(input_pResourceManager)
  ```

  **Implementation in header:** [miniaudio.h:70359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-70359) · [LMX adapter: audio.lm2:54785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54785)

  Source: [miniaudio.h:10558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10558) · [LMX adapter: audio.lm2:54785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54785) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10543) · [LMX adapter: audio.lm2:54785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54785)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d9f4ccd588c1cbe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L50419)

  **Call shape [`ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L50419):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_data(input_pResourceManager input_pName)
  ```

  **Implementation in header:** [miniaudio.h:72016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72016) · [LMX adapter: audio.lm2:50410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50410)

  Source: [miniaudio.h:10570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10570) · [LMX adapter: audio.lm2:50410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50410) · [miniaudio.h:72016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72016) · [LMX adapter: audio.lm2:50410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50410)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5dd0752cf6fb4cd9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50577)

  **Call shape [`ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50577):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_data_w(input_pResourceManager input_pName)
  ```

  **Implementation in header:** [miniaudio.h:72021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72021) · [LMX adapter: audio.lm2:50568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50568)

  Source: [miniaudio.h:10571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10571) · [LMX adapter: audio.lm2:50568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50568) · [miniaudio.h:72021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72021) · [LMX adapter: audio.lm2:50568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50568)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_744d869d0bcdd49f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L50406)

  **Call shape [`ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L50406):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_file(input_pResourceManager input_pFilePath)
  ```

  **Implementation in header:** [miniaudio.h:72006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72006) · [LMX adapter: audio.lm2:50397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50397)

  Source: [miniaudio.h:10568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10568) · [LMX adapter: audio.lm2:50397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50397) · [miniaudio.h:72006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72006) · [LMX adapter: audio.lm2:50397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50397)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bca7437f1af651fe).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50564)

  **Call shape [`ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50564):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_file_w(input_pResourceManager input_pFilePath)
  ```

  **Implementation in header:** [miniaudio.h:72011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72011) · [LMX adapter: audio.lm2:50555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50555)

  Source: [miniaudio.h:10569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10569) · [LMX adapter: audio.lm2:50555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50555) · [miniaudio.h:72011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-72011) · [LMX adapter: audio.lm2:50555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50555)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_12267d315e02d9d9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
