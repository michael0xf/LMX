# Synthesis and instruments

Synthesis and instruments — the miniaudio and TinySoundFont libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Waveform and noise generators produce PCM from signal parameters. A SoundFont synthesizer also uses an instrument bank and note events: program selection, note start, parameter changes and note end precede rendering an audio block.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySoundFont | [Help](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L14) | TinySoundFont synthesizes SoundFont audio and its companion TinyMidiLoader parses MIDI messages from memory or streams. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-synthesis"></a>
## Synthesis and instruments


<a id="family-audio-waveform"></a>
### Waveforms and noise

| Arguments | Meaning and use |
| --- | --- |
| `pWaveform`, `pNoise`, `pConfig` | Generator state and settings. |
| `format`, `channels`, `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `type`, `frequency`, `amplitude`, `dutyCycle`, `seed` | Waveform/noise type, frequency in Hz, amplitude, pulse duty cycle and noise seed. |
| `pFramesOut`, `frameCount`, `pFramesRead`, `frameIndex` | Output PCM buffer, requested/returned frame counts and frame position. |

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43310)

  **Call shape [`ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43310):**

  ```lm2
  audio\miniaudio\ma_noise_config_init(input_format input_channels input_type input_seed input_amplitude)
  ```

  **Implementation in header:** [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68939) · [LMX adapter: audio.lm2:43297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43297)

  Source: [miniaudio.h:10273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10273) · [LMX adapter: audio.lm2:43297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43297) · [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68939) · [LMX adapter: audio.lm2:43297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43297)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39f3a812761e4cfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46214)

  **Call shape [`ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46214):**

  ```lm2
  audio\miniaudio\ma_noise_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_4d1b4a52fac46de4"></a>
  **LMX example · `ma_noise_get_heap_size`**

  Configure single-channel white noise. Check whether it needs extra memory.

  ```lm2
  WhiteNoise:
      const: @audio\miniaudio\ma_noise_config: white
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_noise_get_heap_size(white, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 0
  ```

  White noise needs zero bytes of extra state. Pink noise stores running sums and requires a separate calculation.

  **Implementation in header:** [miniaudio.h:69059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69059) · [LMX adapter: audio.lm2:46205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46205)

  Source: [miniaudio.h:10299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10299) · [LMX adapter: audio.lm2:46205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46205) · [miniaudio.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10271) · [LMX adapter: audio.lm2:46205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46205)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d1b4a52fac46de4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L46200)

  **Call shape [`ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L46200):**

  ```lm2
  audio\miniaudio\ma_noise_init(input_pConfig input_pAllocationCallbacks input_pNoise)
  ```

  **Implementation in header:** [miniaudio.h:69135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69135) · [LMX adapter: audio.lm2:46188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46188)

  Source: [miniaudio.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10301) · [LMX adapter: audio.lm2:46188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46188) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46188)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b63af06c97c87273).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46183)

  **Call shape [`ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46183):**

  ```lm2
  audio\miniaudio\ma_noise_init_preallocated(input_pConfig input_pHeap input_pNoise)
  ```

  **Implementation in header:** [miniaudio.h:69080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69080) · [LMX adapter: audio.lm2:46171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46171)

  Source: [miniaudio.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10300) · [LMX adapter: audio.lm2:46171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46171) · [miniaudio.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10271) · [LMX adapter: audio.lm2:46171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46171)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d75ae6c6e28e6147).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49750)

  **Call shape [`ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49750):**

  ```lm2
  audio\miniaudio\ma_noise_read_pcm_frames(input_pNoise input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69490) · [LMX adapter: audio.lm2:49736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49736)

  Source: [miniaudio.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10303) · [LMX adapter: audio.lm2:49736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49736) · [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69490) · [LMX adapter: audio.lm2:49736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49736)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2043e1b98b3b57b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49705)

  **Call shape [`ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49705):**

  ```lm2
  audio\miniaudio\ma_noise_set_amplitude(input_pNoise input_amplitude)
  ```

  **Implementation in header:** [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69178) · [LMX adapter: audio.lm2:49697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49697)

  Source: [miniaudio.h:10304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10304) · [LMX adapter: audio.lm2:49697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49697) · [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69178) · [LMX adapter: audio.lm2:49697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5061d543b941e1bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L49718)

  **Call shape [`ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L49718):**

  ```lm2
  audio\miniaudio\ma_noise_set_seed(input_pNoise input_seed)
  ```

  **Implementation in header:** [miniaudio.h:69188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69188) · [LMX adapter: audio.lm2:49710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49710)

  Source: [miniaudio.h:10305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10305) · [LMX adapter: audio.lm2:49710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49710) · [miniaudio.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10297) · [LMX adapter: audio.lm2:49710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49710)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f24c13d834a3ae71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49731)

  **Call shape [`ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49731):**

  ```lm2
  audio\miniaudio\ma_noise_set_type(input_pNoise input_type)
  ```

  **Implementation in header:** [miniaudio.h:69199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69199) · [LMX adapter: audio.lm2:49723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49723)

  Source: [miniaudio.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10306) · [LMX adapter: audio.lm2:49723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49723) · [miniaudio.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10297) · [LMX adapter: audio.lm2:49723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49723)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f914d289859ad340).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49763)

  **Call shape [`ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49763):**

  ```lm2
  audio\miniaudio\ma_noise_uninit(input_pNoise input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:69165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69165) · [LMX adapter: audio.lm2:49755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49755)

  Source: [miniaudio.h:10302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10302) · [LMX adapter: audio.lm2:49755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49755) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49755)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bc5fc8bb98bba6dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43442)

  **Call shape [`ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43442):**

  ```lm2
  audio\miniaudio\ma_pulsewave_config_init(input_format input_channels input_sampleRate input_dutyCycle input_amplitude input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68802) · [LMX adapter: audio.lm2:43430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43430)

  Source: [miniaudio.h:10238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10238) · [LMX adapter: audio.lm2:43430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43430) · [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68802) · [LMX adapter: audio.lm2:43430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43430)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e3dd68d78d68e24).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L46407)

  **Call shape [`ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L46407):**

  ```lm2
  audio\miniaudio\ma_pulsewave_init(input_pConfig input_pWaveform)
  ```

  **Implementation in header:** [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68817) · [LMX adapter: audio.lm2:46398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46398)

  Source: [miniaudio.h:10246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10246) · [LMX adapter: audio.lm2:46398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46398) · [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68817) · [LMX adapter: audio.lm2:46398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c88d38cc4dd9d0e9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50235)

  **Call shape [`ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50235):**

  ```lm2
  audio\miniaudio\ma_pulsewave_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68852) · [LMX adapter: audio.lm2:50221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50221)

  Source: [miniaudio.h:10248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10248) · [LMX adapter: audio.lm2:50221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50221) · [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68852) · [LMX adapter: audio.lm2:50221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50221)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d95b41a6c83e81c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50216)

  **Call shape [`ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50216):**

  ```lm2
  audio\miniaudio\ma_pulsewave_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68879) · [LMX adapter: audio.lm2:50208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50208)

  Source: [miniaudio.h:10249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10249) · [LMX adapter: audio.lm2:50208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50208) · [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68879) · [LMX adapter: audio.lm2:50208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50208)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f490689842db5ed9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L50166)

  **Call shape [`ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L50166):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_amplitude(input_pWaveform input_amplitude)
  ```

  **Implementation in header:** [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68890) · [LMX adapter: audio.lm2:50158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50158)

  Source: [miniaudio.h:10250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10250) · [LMX adapter: audio.lm2:50158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50158) · [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68890) · [LMX adapter: audio.lm2:50158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50158)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bea1be8423bd48ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L50178)

  **Call shape [`ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L50178):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_duty_cycle(input_pWaveform input_dutyCycle)
  ```

  **Implementation in header:** [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68926) · [LMX adapter: audio.lm2:50170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50170)

  Source: [miniaudio.h:10253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10253) · [LMX adapter: audio.lm2:50170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50170) · [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68926) · [LMX adapter: audio.lm2:50170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fea31f121856cbb0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L50190)

  **Call shape [`ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L50190):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_frequency(input_pWaveform input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68902) · [LMX adapter: audio.lm2:50182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50182)

  Source: [miniaudio.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10251) · [LMX adapter: audio.lm2:50182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50182) · [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68902) · [LMX adapter: audio.lm2:50182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a96626e101492f65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L50203)

  **Call shape [`ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L50203):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68914) · [LMX adapter: audio.lm2:50195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50195)

  Source: [miniaudio.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10252) · [LMX adapter: audio.lm2:50195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50195) · [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68914) · [LMX adapter: audio.lm2:50195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50195)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8201a5286eb08bfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54676)

  **Call shape [`ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54676):**

  ```lm2
  audio\miniaudio\ma_pulsewave_uninit(input_pWaveform)
  ```

  **Implementation in header:** [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68843) · [LMX adapter: audio.lm2:54671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54671)

  Source: [miniaudio.h:10247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10247) · [LMX adapter: audio.lm2:54671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54671) · [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68843) · [LMX adapter: audio.lm2:54671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54671)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d2f944f150cf1b45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43632)

  **Upstream usage excerpt:**

  ```c
      return -4;
  }

  printf("Device Name: %s\n", device.playback.name);

  sineWaveConfig = ma_waveform_config_init(device.playback.format, device.playback.channels, device.sampleRate, ma_waveform_type_sine, 0.2, 220);
  ma_waveform_init(&sineWaveConfig, &sineWave);

  if (ma_device_start(&device) != MA_SUCCESS) {
      printf("Failed to start playback device.\n");
      ma_device_uninit(&device);
      return -5;
  }
  ```

  Playback requires an audio device. The program generates its own signal. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43632):**

  ```lm2
  audio\miniaudio\ma_waveform_config_init(input_format input_channels input_sampleRate input_type input_amplitude input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:68368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68368) · [LMX adapter: audio.lm2:43619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43619)

  Source: [miniaudio.h:10209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10209) · [LMX adapter: audio.lm2:43619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43619) · [simple_playback_sine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_30a2834eef0f36b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L46822)

  **Upstream usage excerpt:**

  ```c
  }

  printf("Device Name: %s\n", device.playback.name);

  sineWaveConfig = ma_waveform_config_init(device.playback.format, device.playback.channels, device.sampleRate, ma_waveform_type_sine, 0.2, 220);
  ma_waveform_init(&sineWaveConfig, &sineWave);

  if (ma_device_start(&device) != MA_SUCCESS) {
      printf("Failed to start playback device.\n");
      ma_device_uninit(&device);
      return -5;
  }

  ```

  Playback requires an audio device. The program generates its own signal. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L46822):**

  ```lm2
  audio\miniaudio\ma_waveform_init(input_pConfig input_pWaveform)
  ```

  **Implementation in header:** [miniaudio.h:68435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68435) · [LMX adapter: audio.lm2:46813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46813)

  Source: [miniaudio.h:10219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10219) · [LMX adapter: audio.lm2:46813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46813) · [simple_playback_sine.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bfdcb24fd0614b79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52681)

  **Upstream usage excerpt:**

  ```c
  #define DEVICE_CHANNELS     2
  #define DEVICE_SAMPLE_RATE  48000

  void data_callback(ma_device* pDevice, void* pOutput, const void* pInput, ma_uint32 frameCount)
  {
      ma_waveform_read_pcm_frames((ma_waveform*)pDevice->pUserData, pOutput, frameCount, NULL);

      (void)pInput;   /* Unused. */
  }

  int main(int argc, char** argv)
  {
      ma_waveform sineWave;
  ```

  Playback requires an audio device. The program generates its own signal. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52681):**

  ```lm2
  audio\miniaudio\ma_waveform_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:68741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68741) · [LMX adapter: audio.lm2:52667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52667)

  Source: [miniaudio.h:10221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10221) · [LMX adapter: audio.lm2:52667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52667) · [simple_playback_sine.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=en#line-35)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84ccfad02287a219).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L52649)

  **Call shape [`ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L52649):**

  ```lm2
  audio\miniaudio\ma_waveform_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68791) · [LMX adapter: audio.lm2:52641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52641)

  Source: [miniaudio.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10222) · [LMX adapter: audio.lm2:52641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52641) · [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68791) · [LMX adapter: audio.lm2:52641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52641)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_72fdfbde4ca0887d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L52611)

  **Call shape [`ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L52611):**

  ```lm2
  audio\miniaudio\ma_waveform_set_amplitude(input_pWaveform input_amplitude)
  ```

  **Implementation in header:** [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68470) · [LMX adapter: audio.lm2:52603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52603)

  Source: [miniaudio.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10223) · [LMX adapter: audio.lm2:52603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52603) · [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68470) · [LMX adapter: audio.lm2:52603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52603)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ad84aa0fa174d073).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L52623)

  **Call shape [`ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L52623):**

  ```lm2
  audio\miniaudio\ma_waveform_set_frequency(input_pWaveform input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68480) · [LMX adapter: audio.lm2:52615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52615)

  Source: [miniaudio.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10224) · [LMX adapter: audio.lm2:52615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52615) · [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68480) · [LMX adapter: audio.lm2:52615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b21cdb4b57877e97).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L52636)

  **Call shape [`ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L52636):**

  ```lm2
  audio\miniaudio\ma_waveform_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:68502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68502) · [LMX adapter: audio.lm2:52628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52628)

  Source: [miniaudio.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10226) · [LMX adapter: audio.lm2:52628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52628) · [miniaudio.h:10217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10217) · [LMX adapter: audio.lm2:52628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52628)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9e94555a637e9a31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L52662)

  **Call shape [`ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L52662):**

  ```lm2
  audio\miniaudio\ma_waveform_set_type(input_pWaveform input_type)
  ```

  **Implementation in header:** [miniaudio.h:68492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68492) · [LMX adapter: audio.lm2:52654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52654)

  Source: [miniaudio.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10225) · [LMX adapter: audio.lm2:52654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52654) · [miniaudio.h:10217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10217) · [LMX adapter: audio.lm2:52654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52654)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c351ae7be280c68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54967)

  **Upstream usage excerpt:**

  ```c
      printf("Press Enter to quit...\n");
      getchar();
  #endif

      ma_device_uninit(&device);
      ma_waveform_uninit(&sineWave);  /* Uninitialize the waveform after the device so we don't pull it from under the device while it's being reference in the data callback. */

      (void)argc;
      (void)argv;
      return 0;
  }
  ```

  Playback requires an audio device. The program generates its own signal. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54967):**

  ```lm2
  audio\miniaudio\ma_waveform_uninit(input_pWaveform)
  ```

  **Implementation in header:** [miniaudio.h:68461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68461) · [LMX adapter: audio.lm2:54962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54962)

  Source: [miniaudio.h:10220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10220) · [LMX adapter: audio.lm2:54962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54962) · [simple_playback_sine.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=en#line-78)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de1dac66376a8279).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-midi"></a>
### MIDI messages

| Arguments | Meaning and use |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI file, a `size`-byte buffer or a read stream. |
| `first_message`, `f` | Head of the parsed MIDI message list. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Output statistics: channels, programs and notes; times are in milliseconds. |
| `set_tempo_message` | MIDI tempo message; the result is microseconds per quarter note. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L715)

  Free all the memory of the linked message list (can also call free() manually)

  **Call shape [`tml_free`](../../docs/core_catalog/bindings/audio.lm2#L715):**

  ```lm2
  audio\TinySoundFont\tml_free(input_f)
  ```

  **Implementation in header:** [tml.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-522) · [LMX adapter: audio.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-709)

  Source: [tml.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-140) · [LMX adapter: audio.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-709) · [tml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-141) · [LMX adapter: audio.lm2:709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-709)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_5afbbd2e0744d75a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L262)

  Get infos about this loaded MIDI file, returns the note count NULL can be passed for any output value pointer if not needed. (i.e. 1 if channel 15 is used but no other)

  **Call shape [`tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L262):**

  ```lm2
  audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
  ```

  **Implementation in header:** [tml.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-491) · [LMX adapter: audio.lm2:247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-247)

  Source: [tml.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-127) · [LMX adapter: audio.lm2:247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-247) · [tml.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-135) · [LMX adapter: audio.lm2:247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4ad8a8d6d2152512).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L726)

  Read the tempo (microseconds per quarter note) value from a message with the type TML_SET_TEMPO

  **Call shape [`tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L726):**

  ```lm2
  audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
  ```

  **Implementation in header:** [tml.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-514) · [LMX adapter: audio.lm2:719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-719)

  Source: [tml.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-137) · [LMX adapter: audio.lm2:719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-719) · [tml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-138) · [LMX adapter: audio.lm2:719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-719)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7a84557756d9192b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L682)

  Generic Midi loading method using the stream structure above

  **Call shape [`tml_load`](../../docs/core_catalog/bindings/audio.lm2#L682):**

  ```lm2
  audio\TinySoundFont\tml_load(input_stream)
  ```

  **Implementation in header:** [tml.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-384) · [LMX adapter: audio.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-676)

  Source: [tml.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-153) · [LMX adapter: audio.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-676) · [tml.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-154) · [LMX adapter: audio.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-676)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ddc63b9a40b06947).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L119)

  Directly load a MIDI file from a .mid file path

  **Call shape [`tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L119):**

  ```lm2
  audio\TinySoundFont\tml_load_filename(input_filename)
  ```

  <a id="worked-capi_c493c7a42dd2b68f"></a>
  **LMX example · `tml_load_filename`**

  Save the address returned by `tml_load_filename` and check it before accessing the data.

  ```lm2
  @audio\TinySoundFont\TMLDEF_tml_message: address := audio\TinySoundFont\tml_load_filename(filename)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [tml.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-210) · [LMX adapter: audio.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-113)

  Source: [tml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-120) · [LMX adapter: audio.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-113) · [tml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-121) · [LMX adapter: audio.lm2:113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c493c7a42dd2b68f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L190)

  Load a MIDI file from a block of memory

  **Call shape [`tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L190):**

  ```lm2
  audio\TinySoundFont\tml_load_memory(input_buffer input_size)
  ```

  **Implementation in header:** [tml.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-229) · [LMX adapter: audio.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-182)

  Source: [tml.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-124) · [LMX adapter: audio.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-182) · [tml.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-125) · [LMX adapter: audio.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8f224458342e90f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

  <a id="scenario-more_systems_midi_note_duration"></a>
  **Read a note’s duration from MIDI**

  MIDI stores note events rather than a waveform. Load one C4 note: on at time zero, then off after 96 ticks at 96 ticks per quarter note.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_TinySoundFont.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsMidiNoteDuration:
      return: int
      run:
          @audio\TinySoundFont\tml_message: first := audio\TinySoundFont\tml_load_memory(@SystemsFixtures\midi[0] length(SystemsFixtures\midi))
          Standard\assert(first != 0 && first\type = TinySoundFontNative\TML_NOTE_ON() && first\time = 0)
          Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
          Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative\TML_NOTE_OFF() && first\next\time = 500)
          Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
          int:
              channels := 0
              programs := 0
              notes := 0
          uint:
              start := 99
              duration := 0
          Standard\assert(audio\TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
          Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
          audio\TinySoundFont\tml_free(first)
          Standard\puts("MIDI: note 60 lasts 500 ms")
          return: 0
  ```

  At the default tempo its duration is 500 ms. The list contains note-on and note-off events for note 60; release the original list as a whole.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=en&ref=main#line-1)

- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L693)

  **Call shape [`tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L693):**

  ```lm2
  audio\TinySoundFont\tml_load_tsf_stream(input_stream)
  ```

  **Implementation in header:** [tml.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-486) · [LMX adapter: audio.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-687)

  Source: [tml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-158) · [LMX adapter: audio.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-687)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_89daeabab65789da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

<a id="example-capi_8f224458342e90f4"></a>
#### LMX example · `tml_load_memory`

Playback needs a list of MIDI events. Ask TinyMidiLoader to read one from a buffer of 14 zero bytes.

```lm2
ReadMidiHeader:
    const: @: data
    return: @audio\TinySoundFont\TMLDEF_tml_message
    run:
        int: length := 14
        return: audio\TinySoundFont\tml_load_memory(data length)
```

The initial `MThd` marker is missing, so the loader returns a null pointer. There are no events to play.

[`tml_load_memory`](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8f224458342e90f4) · [Reference inputs](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L59) · [Call check](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L74)

**Practical examples**

- [Read a note’s duration from MIDI](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#scenario-more_systems_midi_note_duration)

<a id="family-audio-soundfont"></a>
### SoundFont instruments

| Arguments | Meaning and use |
| --- | --- |
| `f` | Loaded SoundFont and its voice/channel state. |
| `channel`, `bank`, `preset_number`, `preset_index` | Synthesizer channel, bank/program number or preset index in the file. |
| `key`, `vel`, `controller`, `control_value` | MIDI note, normalized note velocity `vel` (0–1), controller number and value. |
| `buffer`, `samples` | Output PCM buffer and frame count; buffer size must account for mono/stereo mode. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Pan (0–1), pitch-bend range in semitones, pitch-wheel value, tuning and linear channel volume. |

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L737)

  Returns the number of active voices

  **Call shape [`tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L737):**

  ```lm2
  audio\TinySoundFont\tsf_active_voice_count(input_f)
  ```

  **Implementation in header:** [tsf.h:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1702) · [LMX adapter: audio.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-731)

  Source: [tsf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-186) · [LMX adapter: audio.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-731) · [tsf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-187) · [LMX adapter: audio.lm2:731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_f2e9ece13cafbdf3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L242)

  Returns the name of a preset by bank and preset number

  **Call shape [`tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L242):**

  ```lm2
  audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
  ```

  **Implementation in header:** [tsf.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1523) · [LMX adapter: audio.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-233)

  Source: [tsf.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-113) · [LMX adapter: audio.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-233) · [tsf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-114) · [LMX adapter: audio.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_85175a4c92ab2315).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L563)

  **Call shape [`tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L563):**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
  ```

  **Implementation in header:** [tsf.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1687) · [LMX adapter: audio.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-554)

  Source: [tsf.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-181) · [LMX adapter: audio.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-554)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ffac70403c7a305e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L621)

  **Call shape [`tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L621):**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
  ```

  **Implementation in header:** [tsf.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1660) · [LMX adapter: audio.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-610)

  Source: [tsf.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-176) · [LMX adapter: audio.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-610)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ca5d802ff3da1cf9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L305)

  **Call shape [`tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L305):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2050) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  Source: [tsf.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-241) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_b8797dd94873af92).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L311)

  **Call shape [`tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L311):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2065) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  Source: [tsf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-244) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_0b936e162d73bae2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L334)

  **Call shape [`tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L334):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2060) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  Source: [tsf.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-243) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7177723fd49006ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L340)

  **Call shape [`tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L340):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2040) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  Source: [tsf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-239) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c05fcbbcaabccced).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L347)

  Get current values set on the channels

  **Call shape [`tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L347):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2035) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  Source: [tsf.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-237) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327) · [tsf.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-238) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e497da609bd35e47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L353)

  **Call shape [`tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L353):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2045) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  Source: [tsf.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-240) · [LMX adapter: audio.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_054e2cf4591ee664).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L317)

  **Call shape [`tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L317):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2070) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  Source: [tsf.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-245) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_a22cdae3eeaf4418).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L323)

  **Call shape [`tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L323):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2055) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  Source: [tsf.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-242) · [LMX adapter: audio.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4be8b14810c9ad54).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L589)

  **Call shape [`tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L589):**

  ```lm2
  audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
  ```

  **Implementation in header:** [tsf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1985) · [LMX adapter: audio.lm2:580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-580)

  Source: [tsf.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-235) · [LMX adapter: audio.lm2:580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-580)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c6546233be2c9254).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L474)

  **Call shape [`tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L474):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
  ```

  **Implementation in header:** [tsf.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1943) · [LMX adapter: audio.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-466)

  Source: [tsf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-229) · [LMX adapter: audio.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_194ec59560ebb39f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L364)

  **Call shape [`tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L364):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1968) · [LMX adapter: audio.lm2:357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

  Source: [tsf.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-230) · [LMX adapter: audio.lm2:357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_3c0f79d2ff75cf11).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L532)

  Start or stop playing notes on a channel (needs channel preset to be set) (tsf_channel_note_on returns 0 on allocation failure of new voice, otherwise 1)

  **Call shape [`tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L532):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
  ```

  **Implementation in header:** [tsf.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1931) · [LMX adapter: audio.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-520)

  Source: [tsf.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-223) · [LMX adapter: audio.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-520) · [tsf.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-228) · [LMX adapter: audio.lm2:520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-520)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_b32accd926dcfba4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L450)

  **Call shape [`tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L450):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
  ```

  **Implementation in header:** [tsf.h:1834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1834) · [LMX adapter: audio.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-442)

  Source: [tsf.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-214) · [LMX adapter: audio.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-442)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4e5ebb1de501f411).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L576)

  **Call shape [`tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L576):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
  ```

  **Implementation in header:** [tsf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1842) · [LMX adapter: audio.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-567)

  Source: [tsf.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-215) · [LMX adapter: audio.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-567)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_a524fcfe5fcab86e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L398)

  **Call shape [`tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L398):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
  ```

  **Implementation in header:** [tsf.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1854) · [LMX adapter: audio.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-389)

  Source: [tsf.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-216) · [LMX adapter: audio.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_04728fc46dade23e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L411)

  **Call shape [`tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L411):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
  ```

  **Implementation in header:** [tsf.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1895) · [LMX adapter: audio.lm2:402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-402)

  Source: [tsf.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-219) · [LMX adapter: audio.lm2:402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-402)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_85d6991570e2b95d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L486)

  **Call shape [`tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L486):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
  ```

  **Implementation in header:** [tsf.h:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1885) · [LMX adapter: audio.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-478)

  Source: [tsf.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-218) · [LMX adapter: audio.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_146b47c5e1f98ed6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L502)

  Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

  **Call shape [`tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L502):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

  </details>

  **Implementation in header:** [tsf.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1804) · [LMX adapter: audio.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-490)

  Source: [tsf.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-198) · [LMX adapter: audio.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-490) · [tsf.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-212) · [LMX adapter: audio.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_3516db733864dbaa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L605)

  **Call shape [`tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L605):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
  ```

  **Implementation in header:** [tsf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1812) · [LMX adapter: audio.lm2:594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-594)

  Source: [tsf.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-213) · [LMX adapter: audio.lm2:594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-594)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_d6e4eae2c1006f2f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L462)

  **Call shape [`tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L462):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
  ```

  **Implementation in header:** [tsf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1915) · [LMX adapter: audio.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-454)

  Source: [tsf.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-221) · [LMX adapter: audio.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-454)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_1bde72d49baceb0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L424)

  **Call shape [`tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L424):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
  ```

  **Implementation in header:** [tsf.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1905) · [LMX adapter: audio.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-415)

  Source: [tsf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-220) · [LMX adapter: audio.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-415)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_881b6b9fbdd9bf25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L437)

  **Call shape [`tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L437):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
  ```

  **Implementation in header:** [tsf.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1871) · [LMX adapter: audio.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-428)

  Source: [tsf.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-217) · [LMX adapter: audio.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-428)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e0247e4e8de2c29a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L370)

  **Call shape [`tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L370):**

  ```lm2
  audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
  ```

  **Implementation in header:** [tsf.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1977) · [LMX adapter: audio.lm2:357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

  Source: [tsf.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-231) · [LMX adapter: audio.lm2:357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_de912829bc4d2845).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L747)

  Free the memory related to this tsf instance

  **Call shape [`tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L747):**

  ```lm2
  audio\TinySoundFont\tsf_close(input_f)
  ```

  **Implementation in header:** [tsf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1478) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

  Source: [tsf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-98) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741) · [tsf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-99) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_25392c31f14654c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L771)

  Copy a tsf instance from an existing one, use tsf_close to close it as well. All copied tsf instances and their original instance are linked, and share the underlying soundfont. This allows loading a soundfont only once, but using it for multiple independent playbacks. (This function isn't thread-safe without locking.)

  **Call shape [`tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L771):**

  ```lm2
  audio\TinySoundFont\tsf_copy(input_f)
  ```

  **Implementation in header:** [tsf.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1458) · [LMX adapter: audio.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-763)

  Source: [tsf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-92) · [LMX adapter: audio.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-763) · [tsf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-96) · [LMX adapter: audio.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-763)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_df9a966c4510b295).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L671)

  Returns the number of presets in the loaded SoundFont

  **Call shape [`tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L671):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetcount(input_f)
  ```

  <a id="worked-capi_1c8aa7870cef8a56"></a>
  **LMX example · `tsf_get_presetcount`**

  Collect the inputs of `tsf_get_presetcount` in one method description.

  ```lm2
  ReadTsfGetPresetcount:
      const: @audio\TinySoundFont\tsf: f
      return: audio\TinySoundFont\TSFDEF_int
      run:
          return: audio\TinySoundFont\tsf_get_presetcount(f)
  ```

  Calling `run` yields a `TSFDEF_int` value that another method of the same input type can receive.

  **Implementation in header:** [tsf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1513) · [LMX adapter: audio.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-665)

  Source: [tsf.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-107) · [LMX adapter: audio.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-665) · [tsf.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-108) · [LMX adapter: audio.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-665)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_1c8aa7870cef8a56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L229)

  Returns the preset index from a bank and preset number, or -1 if it does not exist in the loaded SoundFont

  **Call shape [`tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L229):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
  ```

  **Implementation in header:** [tsf.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1503) · [LMX adapter: audio.lm2:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-220)

  Source: [tsf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-104) · [LMX adapter: audio.lm2:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-220) · [tsf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-105) · [LMX adapter: audio.lm2:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_486b056f147d2cf9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L215)

  Returns the name of a preset index >= 0 and < tsf_get_presetcount()

  **Call shape [`tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L215):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
  ```

  **Implementation in header:** [tsf.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1518) · [LMX adapter: audio.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-207)

  Source: [tsf.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-110) · [LMX adapter: audio.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-207) · [tsf.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-111) · [LMX adapter: audio.lm2:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-207)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8a4eb5f102dd917f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L704)

  Generic SoundFont loading method using the stream structure above

  **Call shape [`tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L704):**

  ```lm2
  audio\TinySoundFont\tsf_load(input_stream)
  ```

  **Implementation in header:** [tsf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1361) · [LMX adapter: audio.lm2:697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-697)

  Source: [tsf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-89) · [LMX adapter: audio.lm2:697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-697) · [tsf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-90) · [LMX adapter: audio.lm2:697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_2d1cec361388f64c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L129)

  Directly load a SoundFont from a .sf2 file path

  **Call shape [`tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L129):**

  ```lm2
  audio\TinySoundFont\tsf_load_filename(input_filename)
  ```

  **Implementation in header:** [tsf.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-351) · [LMX adapter: audio.lm2:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-123)

  Source: [tsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-69) · [LMX adapter: audio.lm2:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-123) · [tsf.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-70) · [LMX adapter: audio.lm2:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-123)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_eff01f1da4cf7ae6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L202)

  Load a SoundFont from a block of memory

  **Call shape [`tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L202):**

  ```lm2
  audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
  ```

  **Implementation in header:** [tsf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-375) · [LMX adapter: audio.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-194)

  Source: [tsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-73) · [LMX adapter: audio.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-194) · [tsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-74) · [LMX adapter: audio.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_bc1551804c844b00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L515)

  Stop playing a note (bank_note_off returns 0 if preset does not exist, otherwise 1)

  **Call shape [`tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L515):**

  ```lm2
  audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
  ```

  **Implementation in header:** [tsf.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1667) · [LMX adapter: audio.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-506)

  Source: [tsf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-178) · [LMX adapter: audio.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-506) · [tsf.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-180) · [LMX adapter: audio.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-506)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e7488aa46dd5910f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L753)

  Stop playing all notes (end with sustain and release)

  **Call shape [`tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L753):**

  ```lm2
  audio\TinySoundFont\tsf_note_off_all(input_f)
  ```

  **Implementation in header:** [tsf.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1695) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

  Source: [tsf.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-183) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741) · [tsf.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-184) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7b29f6374cd9f265).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L549)

  Start playing a note bank: instrument bank number (alternative to preset_index) preset_number: preset number (alternative to preset_index) (tsf_note_on returns 0 if the allocation of a new voice failed, otherwise 1) (tsf_bank_note_on returns 0 if preset does not exist or allocation failed, otherwise 1)

  **Call shape [`tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L549):**

  ```lm2
  audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
  ```

  **Implementation in header:** [tsf.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1553) · [LMX adapter: audio.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-536)

  Source: [tsf.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-167) · [LMX adapter: audio.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-536) · [tsf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-175) · [LMX adapter: audio.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-536)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ed4d04c2447d0540).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L640)

  **Call shape [`tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L640):**

  ```lm2
  audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  **Implementation in header:** [tsf.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1738) · [LMX adapter: audio.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-626)

  Source: [tsf.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-196) · [LMX adapter: audio.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-626)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_eb73428d6a125c45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L660)

  Render output samples into a buffer You can either render as signed 16-bit values (tsf_render_short) or as 32-bit float values (tsf_render_float) flag_mixing: if 0 clear the buffer first, otherwise mix into existing data

  **Call shape [`tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L660):**

  ```lm2
  audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  **Implementation in header:** [tsf.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1710) · [LMX adapter: audio.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-645)

  Source: [tsf.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-189) · [LMX adapter: audio.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-645) · [tsf.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-195) · [LMX adapter: audio.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-645)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_35a64b7fc0b0dff8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L759)

  Stop all playing notes immediately and reset all channel parameters

  **Call shape [`tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L759):**

  ```lm2
  audio\TinySoundFont\tsf_reset(input_f)
  ```

  **Implementation in header:** [tsf.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1494) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

  Source: [tsf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-101) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741) · [tsf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-102) · [LMX adapter: audio.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_67ce18d22980401c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L384)

  Set the maximum number of voices to play simultaneously Depending on the soundfond, one note can cause many new voices to be started, so don't keep this number too low or otherwise sounds may not play. (tsf_set_max_voices returns 0 if allocation failed, otherwise 1)

  **Call shape [`tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L384):**

  ```lm2
  audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
  ```

  **Implementation in header:** [tsf.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1540) · [LMX adapter: audio.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-374)

  Source: [tsf.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-160) · [LMX adapter: audio.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-374) · [tsf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-165) · [LMX adapter: audio.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-374)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_bcd2e06d1ba68838).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L280)

  Thread safety:

  **Call shape [`tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L280):**

  ```lm2
  audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1. Rendering / voices:

  Your audio output which calls the tsf_render* functions will most likely
  run on a different thread than where the playback tsf_note* functions
  are called. In which case some sort of concurrency control like a
  mutex needs to be used so they are not called at the same time.
  Alternatively, you can pre-allocate a maximum number of voices that can
  play simultaneously by calling tsf_set_max_voices after loading.
  That way memory re-allocation will not happen during tsf_note_on and
  TSF should become mostly thread safe.
  There is a theoretical chance that ending notes would negatively influence
  a voice that is rendering at the time but it is hard to say.
  Also be aware, this has not been tested much.

  2. Channels:

  Calls to tsf_channel_set_... functions may allocate new channels
  if no channel with that number was previously used. Make sure to
  create all channels at the beginning as required if you call tsf_render*
  from a different thread.

  Setup the parameters for the voice render methods
  global_gain_db: volume gain in decibels (>0 means higher, <0 means lower)

  </details>

  **Implementation in header:** [tsf.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1528) · [LMX adapter: audio.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-267)

  Source: [tsf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-127) · [LMX adapter: audio.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-267) · [tsf.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-154) · [LMX adapter: audio.lm2:267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7119b990a0e5d12c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L293)

  Set the global gain as a volume factor

  **Call shape [`tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L293):**

  ```lm2
  audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
  ```

  **Implementation in header:** [tsf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1535) · [LMX adapter: audio.lm2:285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-285)

  Source: [tsf.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-156) · [LMX adapter: audio.lm2:285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-285) · [tsf.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-158) · [LMX adapter: audio.lm2:285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-285)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_0427211921e9adb4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
