# Synthesis and instruments

Synthesis and instruments — the miniaudio and TinySoundFont libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Waveform and noise generators produce PCM from signal parameters. A SoundFont synthesizer also uses an instrument bank and note events: program selection, note start, parameter changes and note end precede rendering an audio block.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySoundFont | [Help](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L14) | TinySoundFont synthesizes SoundFont audio and its companion TinyMidiLoader parses MIDI messages from memory or streams. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43478)

  **Call shape [`ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43478):**

  ```lm2
  audio\miniaudio\ma_noise_config_init(input_format input_channels input_type input_seed input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68939)

  Source: [miniaudio.h:10273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10273) · [miniaudio.h:68939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68939)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39f3a812761e4cfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46252)

  **Call shape [`ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46252):**

  ```lm2
  audio\miniaudio\ma_noise_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69059)

  Source: [miniaudio.h:10299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10299) · [miniaudio.h:10271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10271)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d1b4a52fac46de4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L46239)

  **Call shape [`ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L46239):**

  ```lm2
  audio\miniaudio\ma_noise_init(input_pConfig input_pAllocationCallbacks input_pNoise)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69135)

  Source: [miniaudio.h:10301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10301) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b63af06c97c87273).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46222)

  **Call shape [`ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46222):**

  ```lm2
  audio\miniaudio\ma_noise_init_preallocated(input_pConfig input_pHeap input_pNoise)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69080)

  Source: [miniaudio.h:10300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10300) · [miniaudio.h:10271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10271)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d75ae6c6e28e6147).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49571)

  **Call shape [`ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49571):**

  ```lm2
  audio\miniaudio\ma_noise_read_pcm_frames(input_pNoise input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69490)

  Source: [miniaudio.h:10303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10303) · [miniaudio.h:69490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L69490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2043e1b98b3b57b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49528)

  **Call shape [`ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49528):**

  ```lm2
  audio\miniaudio\ma_noise_set_amplitude(input_pNoise input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69178)

  Source: [miniaudio.h:10304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10304) · [miniaudio.h:69178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L69178)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5061d543b941e1bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L49541)

  **Call shape [`ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L49541):**

  ```lm2
  audio\miniaudio\ma_noise_set_seed(input_pNoise input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69188)

  Source: [miniaudio.h:10305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10305) · [miniaudio.h:10297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10297)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f24c13d834a3ae71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49554)

  **Call shape [`ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49554):**

  ```lm2
  audio\miniaudio\ma_noise_set_type(input_pNoise input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69199)

  Source: [miniaudio.h:10306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10306) · [miniaudio.h:10297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10297)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f914d289859ad340).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49584)

  **Call shape [`ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49584):**

  ```lm2
  audio\miniaudio\ma_noise_uninit(input_pNoise input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:69165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-69165)

  Source: [miniaudio.h:10302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10302) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bc5fc8bb98bba6dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43625)

  **Call shape [`ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43625):**

  ```lm2
  audio\miniaudio\ma_pulsewave_config_init(input_format input_channels input_sampleRate input_dutyCycle input_amplitude input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68802)

  Source: [miniaudio.h:10238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10238) · [miniaudio.h:68802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68802)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e3dd68d78d68e24).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L46420)

  **Call shape [`ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L46420):**

  ```lm2
  audio\miniaudio\ma_pulsewave_init(input_pConfig input_pWaveform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68817)

  Source: [miniaudio.h:10246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10246) · [miniaudio.h:68817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68817)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c88d38cc4dd9d0e9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50018)

  **Call shape [`ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50018):**

  ```lm2
  audio\miniaudio\ma_pulsewave_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68852)

  Source: [miniaudio.h:10248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10248) · [miniaudio.h:68852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68852)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d95b41a6c83e81c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50002)

  **Call shape [`ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50002):**

  ```lm2
  audio\miniaudio\ma_pulsewave_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68879)

  Source: [miniaudio.h:10249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10249) · [miniaudio.h:68879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68879)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f490689842db5ed9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49956)

  **Call shape [`ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49956):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_amplitude(input_pWaveform input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68890)

  Source: [miniaudio.h:10250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10250) · [miniaudio.h:68890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68890)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bea1be8423bd48ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L49967)

  **Call shape [`ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L49967):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_duty_cycle(input_pWaveform input_dutyCycle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68926)

  Source: [miniaudio.h:10253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10253) · [miniaudio.h:68926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68926)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fea31f121856cbb0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L49978)

  **Call shape [`ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L49978):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_frequency(input_pWaveform input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68902)

  Source: [miniaudio.h:10251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10251) · [miniaudio.h:68902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68902)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a96626e101492f65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49990)

  **Call shape [`ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49990):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68914)

  Source: [miniaudio.h:10252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10252) · [miniaudio.h:68914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68914)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8201a5286eb08bfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54345)

  **Call shape [`ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54345):**

  ```lm2
  audio\miniaudio\ma_pulsewave_uninit(input_pWaveform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68843)

  Source: [miniaudio.h:10247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10247) · [miniaudio.h:68843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d2f944f150cf1b45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43837)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43837):**

  ```lm2
  audio\miniaudio\ma_waveform_config_init(input_format input_channels input_sampleRate input_type input_amplitude input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68368)

  Source: [miniaudio.h:10209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10209) · [simple_playback_sine.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_30a2834eef0f36b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L46829)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L46829):**

  ```lm2
  audio\miniaudio\ma_waveform_init(input_pConfig input_pWaveform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68435)

  Source: [miniaudio.h:10219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10219) · [simple_playback_sine.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bfdcb24fd0614b79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52389)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52389):**

  ```lm2
  audio\miniaudio\ma_waveform_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68741)

  Source: [miniaudio.h:10221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10221) · [simple_playback_sine.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84ccfad02287a219).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L52359)

  **Call shape [`ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L52359):**

  ```lm2
  audio\miniaudio\ma_waveform_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68791)

  Source: [miniaudio.h:10222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10222) · [miniaudio.h:68791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68791)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_72fdfbde4ca0887d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L52321)

  **Call shape [`ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L52321):**

  ```lm2
  audio\miniaudio\ma_waveform_set_amplitude(input_pWaveform input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68470)

  Source: [miniaudio.h:10223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10223) · [miniaudio.h:68470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68470)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ad84aa0fa174d073).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L52333)

  **Call shape [`ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L52333):**

  ```lm2
  audio\miniaudio\ma_waveform_set_frequency(input_pWaveform input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68480)

  Source: [miniaudio.h:10224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10224) · [miniaudio.h:68480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L68480)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b21cdb4b57877e97).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L52346)

  **Call shape [`ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L52346):**

  ```lm2
  audio\miniaudio\ma_waveform_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68502)

  Source: [miniaudio.h:10226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10226) · [miniaudio.h:10217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9e94555a637e9a31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L52372)

  **Call shape [`ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L52372):**

  ```lm2
  audio\miniaudio\ma_waveform_set_type(input_pWaveform input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68492)

  Source: [miniaudio.h:10225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10225) · [miniaudio.h:10217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c351ae7be280c68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54638)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54638):**

  ```lm2
  audio\miniaudio\ma_waveform_uninit(input_pWaveform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:68461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-68461)

  Source: [miniaudio.h:10220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10220) · [simple_playback_sine.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L78)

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

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L714)

  Free all the memory of the linked message list (can also call free() manually)

  **Call shape [`tml_free`](../../docs/core_catalog/bindings/audio.lm2#L714):**

  ```lm2
  audio\TinySoundFont\tml_free(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-522)

  Source: [tml.h:140](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L140) · [tml.h:141](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_5afbbd2e0744d75a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L252)

  Get infos about this loaded MIDI file, returns the note count NULL can be passed for any output value pointer if not needed. (i.e. 1 if channel 15 is used but no other)

  **Call shape [`tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L252):**

  ```lm2
  audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-491)

  Source: [tml.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L127) · [tml.h:135](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4ad8a8d6d2152512).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L724)

  Read the tempo (microseconds per quarter note) value from a message with the type TML_SET_TEMPO

  **Call shape [`tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L724):**

  ```lm2
  audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-514)

  Source: [tml.h:137](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L137) · [tml.h:138](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7a84557756d9192b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L683)

  Generic Midi loading method using the stream structure above

  **Call shape [`tml_load`](../../docs/core_catalog/bindings/audio.lm2#L683):**

  ```lm2
  audio\TinySoundFont\tml_load(input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-384)

  Source: [tml.h:153](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L153) · [tml.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ddc63b9a40b06947).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L103)

  Directly load a MIDI file from a .mid file path

  **Call shape [`tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L103):**

  ```lm2
  audio\TinySoundFont\tml_load_filename(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-210)

  Source: [tml.h:120](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L120) · [tml.h:121](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c493c7a42dd2b68f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L176)

  Load a MIDI file from a block of memory

  **Call shape [`tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L176):**

  ```lm2
  audio\TinySoundFont\tml_load_memory(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-229)

  Source: [tml.h:124](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L124) · [tml.h:125](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8f224458342e90f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L693)

  **Call shape [`tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L693):**

  ```lm2
  audio\TinySoundFont\tml_load_tsf_stream(input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tml.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-486)

  Source: [tml.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_89daeabab65789da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

<a id="example-capi_8f224458342e90f4"></a>
#### Call template: `audio\tml_load_memory`

Reject fourteen zero bytes as an invalid MThd header.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_void_ptr: buffer
        int: size
        return: @audio\TinySoundFont\TMLDEF_tml_message
        run:
            return: audio\tml_load_memory(buffer size)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `buffer` | Exactly 14 readable bytes, all zero. |
| `size` | `14` — Actual input byte count. |

Conditions of this example:

- This call requires the companion TML implementation to be compiled and admitted, not only the TSF synthesizer.

The check expects the native result: `NULL`.

[LMX example](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L66)

Test execution status: `NOT_RUN`.

<a id="family-audio-soundfont"></a>
### SoundFont instruments

| Arguments | Meaning and use |
| --- | --- |
| `f` | Loaded SoundFont and its voice/channel state. |
| `channel`, `bank`, `preset_number`, `preset_index` | Synthesizer channel, bank/program number or preset index in the file. |
| `key`, `vel`, `controller`, `control_value` | MIDI note, normalized note velocity `vel` (0–1), controller number and value. |
| `buffer`, `samples` | Output PCM buffer and frame count; buffer size must account for mono/stereo mode. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Pan (0–1), pitch-bend range in semitones, pitch-wheel value, tuning and linear channel volume. |

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L735)

  Returns the number of active voices

  **Call shape [`tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L735):**

  ```lm2
  audio\TinySoundFont\tsf_active_voice_count(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1702)

  Source: [tsf.h:186](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L186) · [tsf.h:187](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_f2e9ece13cafbdf3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L230)

  Returns the name of a preset by bank and preset number

  **Call shape [`tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L230):**

  ```lm2
  audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1523)

  Source: [tsf.h:113](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L113) · [tsf.h:114](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_85175a4c92ab2315).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L562)

  **Call shape [`tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L562):**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1687)

  Source: [tsf.h:181](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ffac70403c7a305e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L626)

  **Call shape [`tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L626):**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1660)

  Source: [tsf.h:176](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ca5d802ff3da1cf9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L294)

  **Call shape [`tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L294):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2050)

  Source: [tsf.h:241](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_b8797dd94873af92).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L300)

  **Call shape [`tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L300):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2065)

  Source: [tsf.h:244](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_0b936e162d73bae2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L323)

  **Call shape [`tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L323):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2060)

  Source: [tsf.h:243](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7177723fd49006ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L329)

  **Call shape [`tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L329):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2040)

  Source: [tsf.h:239](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c05fcbbcaabccced).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L336)

  Get current values set on the channels

  **Call shape [`tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L336):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2035)

  Source: [tsf.h:237](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L237) · [tsf.h:238](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e497da609bd35e47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L342)

  **Call shape [`tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L342):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2045)

  Source: [tsf.h:240](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_054e2cf4591ee664).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L306)

  **Call shape [`tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L306):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2070)

  Source: [tsf.h:245](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_a22cdae3eeaf4418).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L312)

  **Call shape [`tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L312):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2055)

  Source: [tsf.h:242](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4be8b14810c9ad54).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L592)

  **Call shape [`tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L592):**

  ```lm2
  audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1985)

  Source: [tsf.h:235](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c6546233be2c9254).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L466)

  **Call shape [`tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L466):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1943)

  Source: [tsf.h:229](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_194ec59560ebb39f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L353)

  **Call shape [`tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L353):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1968)

  Source: [tsf.h:230](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_3c0f79d2ff75cf11).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L528)

  Start or stop playing notes on a channel (needs channel preset to be set) (tsf_channel_note_on returns 0 on allocation failure of new voice, otherwise 1)

  **Call shape [`tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L528):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1931)

  Source: [tsf.h:223](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L223) · [tsf.h:228](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_b32accd926dcfba4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L440)

  **Call shape [`tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L440):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1834)

  Source: [tsf.h:214](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4e5ebb1de501f411).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L577)

  **Call shape [`tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L577):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1842)

  Source: [tsf.h:215](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_a524fcfe5fcab86e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L387)

  **Call shape [`tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L387):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1854)

  Source: [tsf.h:216](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_04728fc46dade23e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L400)

  **Call shape [`tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L400):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1895)

  Source: [tsf.h:219](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_85d6991570e2b95d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L479)

  **Call shape [`tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L479):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1885)

  Source: [tsf.h:218](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_146b47c5e1f98ed6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L496)

  Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

  **Call shape [`tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L496):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1804)

  Source: [tsf.h:198](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L198) · [tsf.h:212](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_3516db733864dbaa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L608)

  **Call shape [`tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L608):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1812)

  Source: [tsf.h:213](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_d6e4eae2c1006f2f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L453)

  **Call shape [`tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L453):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1915)

  Source: [tsf.h:221](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_1bde72d49baceb0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L413)

  **Call shape [`tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L413):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1905)

  Source: [tsf.h:220](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_881b6b9fbdd9bf25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L426)

  **Call shape [`tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L426):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1871)

  Source: [tsf.h:217](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e0247e4e8de2c29a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L359)

  **Call shape [`tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L359):**

  ```lm2
  audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1977)

  Source: [tsf.h:231](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_de912829bc4d2845).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L745)

  Free the memory related to this tsf instance

  **Call shape [`tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L745):**

  ```lm2
  audio\TinySoundFont\tsf_close(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1478)

  Source: [tsf.h:98](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L98) · [tsf.h:99](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_25392c31f14654c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L769)

  Copy a tsf instance from an existing one, use tsf_close to close it as well. All copied tsf instances and their original instance are linked, and share the underlying soundfont. This allows loading a soundfont only once, but using it for multiple independent playbacks. (This function isn't thread-safe without locking.)

  **Call shape [`tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L769):**

  ```lm2
  audio\TinySoundFont\tsf_copy(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1458)

  Source: [tsf.h:92](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L92) · [tsf.h:96](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_df9a966c4510b295).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L672)

  Returns the number of presets in the loaded SoundFont

  **Call shape [`tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L672):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetcount(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1513)

  Source: [tsf.h:107](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L107) · [tsf.h:108](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_1c8aa7870cef8a56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L216)

  Returns the preset index from a bank and preset number, or -1 if it does not exist in the loaded SoundFont

  **Call shape [`tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L216):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1503)

  Source: [tsf.h:104](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L104) · [tsf.h:105](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_486b056f147d2cf9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L201)

  Returns the name of a preset index >= 0 and < tsf_get_presetcount()

  **Call shape [`tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L201):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1518)

  Source: [tsf.h:110](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L110) · [tsf.h:111](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8a4eb5f102dd917f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L703)

  Generic SoundFont loading method using the stream structure above

  **Call shape [`tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L703):**

  ```lm2
  audio\TinySoundFont\tsf_load(input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1361)

  Source: [tsf.h:89](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L89) · [tsf.h:90](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_2d1cec361388f64c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L113)

  Directly load a SoundFont from a .sf2 file path

  **Call shape [`tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L113):**

  ```lm2
  audio\TinySoundFont\tsf_load_filename(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-351)

  Source: [tsf.h:69](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L69) · [tsf.h:70](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_eff01f1da4cf7ae6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L188)

  Load a SoundFont from a block of memory

  **Call shape [`tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L188):**

  ```lm2
  audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-375)

  Source: [tsf.h:73](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L73) · [tsf.h:74](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_bc1551804c844b00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L510)

  Stop playing a note (bank_note_off returns 0 if preset does not exist, otherwise 1)

  **Call shape [`tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L510):**

  ```lm2
  audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1667)

  Source: [tsf.h:178](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L178) · [tsf.h:180](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e7488aa46dd5910f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L751)

  Stop playing all notes (end with sustain and release)

  **Call shape [`tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L751):**

  ```lm2
  audio\TinySoundFont\tsf_note_off_all(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1695)

  Source: [tsf.h:183](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L183) · [tsf.h:184](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7b29f6374cd9f265).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L546)

  Start playing a note bank: instrument bank number (alternative to preset_index) preset_number: preset number (alternative to preset_index) (tsf_note_on returns 0 if the allocation of a new voice failed, otherwise 1) (tsf_bank_note_on returns 0 if preset does not exist or allocation failed, otherwise 1)

  **Call shape [`tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L546):**

  ```lm2
  audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1553)

  Source: [tsf.h:167](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L167) · [tsf.h:175](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ed4d04c2447d0540).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L642)

  **Call shape [`tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L642):**

  ```lm2
  audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1738)

  Source: [tsf.h:196](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_eb73428d6a125c45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L661)

  Render output samples into a buffer You can either render as signed 16-bit values (tsf_render_short) or as 32-bit float values (tsf_render_float) flag_mixing: if 0 clear the buffer first, otherwise mix into existing data

  **Call shape [`tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L661):**

  ```lm2
  audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1710)

  Source: [tsf.h:189](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L189) · [tsf.h:195](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_35a64b7fc0b0dff8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L757)

  Stop all playing notes immediately and reset all channel parameters

  **Call shape [`tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L757):**

  ```lm2
  audio\TinySoundFont\tsf_reset(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1494)

  Source: [tsf.h:101](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L101) · [tsf.h:102](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_67ce18d22980401c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L373)

  Set the maximum number of voices to play simultaneously Depending on the soundfond, one note can cause many new voices to be started, so don't keep this number too low or otherwise sounds may not play. (tsf_set_max_voices returns 0 if allocation failed, otherwise 1)

  **Call shape [`tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L373):**

  ```lm2
  audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1540)

  Source: [tsf.h:160](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L160) · [tsf.h:165](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_bcd2e06d1ba68838).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L269)

  Thread safety:

  **Call shape [`tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L269):**

  ```lm2
  audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1528)

  Source: [tsf.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L127) · [tsf.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7119b990a0e5d12c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L282)

  Set the global gain as a volume factor

  **Call shape [`tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L282):**

  ```lm2
  audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [tsf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1535)

  Source: [tsf.h:156](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L156) · [tsf.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_0427211921e9adb4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
